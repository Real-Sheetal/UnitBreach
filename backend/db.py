from contextlib import contextmanager
import threading
import pymysql
from pymysql.cursors import DictCursor

from config import Config

_pool_lock = threading.Lock()
_connection_pool: list[pymysql.connections.Connection] = []
_MAX_POOL_SIZE = 10


def _create_connection() -> pymysql.connections.Connection:
    return pymysql.connect(
        host=Config.DB_HOST,
        port=Config.DB_PORT,
        user=Config.DB_USER,
        password=Config.DB_PASSWORD,
        database=Config.DB_NAME,
        charset="utf8mb4",
        cursorclass=DictCursor,
        autocommit=False,
        connect_timeout=5,
    )


def get_db_connection() -> pymysql.connections.Connection | None:
    """Return a healthy MySQL connection (reused from pool when available), or None on failure."""
    conn = None

    with _pool_lock:
        while _connection_pool:
            candidate = _connection_pool.pop()
            try:
                candidate.ping(reconnect=True)
                conn = candidate
                break
            except pymysql.MySQLError:
                try:
                    candidate.close()
                except pymysql.MySQLError:
                    pass

    if conn is None:
        try:
            conn = _create_connection()
        except pymysql.MySQLError:
            return None

    # Wrap close() so callers in app.py return connections to the pool instead of dropping them
    original_close = conn.close
    returned = False

    def pooled_close():
        nonlocal returned
        if returned:
            return
        returned = True
        try:
            if conn.open:
                conn.rollback()
                with _pool_lock:
                    if len(_connection_pool) < _MAX_POOL_SIZE:
                        _connection_pool.append(conn)
                        return
        except pymysql.MySQLError:
            pass
        try:
            original_close()
        except pymysql.MySQLError:
            pass

    conn.close = pooled_close  # type: ignore[method-assign]
    return conn


@contextmanager
def db_cursor(commit: bool = False):
    """Yield a DictCursor for safe queries and automatic cleanup."""
    conn = get_db_connection()
    if conn is None:
        raise RuntimeError("Database connection unavailable. Check MySQL config and .env.")

    cursor = conn.cursor()
    try:
        yield cursor
        if commit:
            conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()