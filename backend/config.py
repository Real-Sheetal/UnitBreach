import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


class Config:
    # Flask / App
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-change-me")
    DEBUG = os.getenv("FLASK_DEBUG", "true").lower() == "true"

    # Game Rules
    TOTAL_DOORS = 100
    UNITS_PER_SUBJECT = 5
    DOORS_PER_UNIT = 20
    DOOR_TIMER_SECONDS = 480  # 8 minutes per door
    VALID_SUBJECTS = ("eee", "ep", "mfc")

    # Paths
    SYLLABUS_DIR = Path(os.getenv("SYLLABUS_DIR", BASE_DIR / "syllabus"))

    # MySQL Database
    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_PORT = int(os.getenv("DB_PORT", "3306"))
    DB_USER = os.getenv("DB_USER", "root")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "")
    DB_NAME = os.getenv("DB_NAME", "unitbreach")

    # AI Answer Evaluator
    LLM_API_KEY = os.getenv("LLM_API_KEY", "")
    LLM_MODEL = os.getenv("LLM_MODEL", "gpt-4o-mini")
    LLM_TIMEOUT_SECONDS = int(os.getenv("LLM_TIMEOUT_SECONDS", "20"))
    RELEVANCE_THRESHOLD = float(os.getenv("RELEVANCE_THRESHOLD", "0.65"))