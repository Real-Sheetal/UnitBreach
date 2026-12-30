import os
from flask import Flask, jsonify, request
from flask_cors import CORS

from config import Config
from db import get_db_connection
from doors_service import get_door_payload, get_unit_for_door, is_valid_subject
from evaluator import evaluate_answer

app = Flask(__name__)
app.config.from_object(Config)
CORS(app)

DOOR_TIMER_SECONDS = 480  # 8 minutes per door
TOTAL_DOORS = 100


@app.get("/api/health")
def health_check():
    return jsonify({"status": "ok", "game": "UnitBreach", "total_doors": TOTAL_DOORS})


@app.get("/api/subjects")
def list_subjects():
    return jsonify({
        "subjects": [
            {"id": "eee", "name": "EEE", "units": 5, "doors_per_unit": 20},
            {"id": "ep", "name": "EP", "units": 5, "doors_per_unit": 20},
            {"id": "mfc", "name": "MFC", "units": 5, "doors_per_unit": 20},
        ]
    })


@app.get("/api/doors/<subject>/<int:door_number>")
def fetch_door(subject: str, door_number: int):
    subject = subject.lower().strip()
    if not is_valid_subject(subject):
        return jsonify({"error": "Invalid subject. Use eee, ep, or mfc."}), 400
    if not (1 <= door_number <= TOTAL_DOORS):
        return jsonify({"error": "Door number must be between 1 and 100."}), 400

    door = get_door_payload(subject, door_number)
    if not door:
        return jsonify({"error": "Door not found."}), 404

    return jsonify({
        "subject": subject,
        "door_number": door_number,
        "unit": get_unit_for_door(door_number),
        "timer_seconds": DOOR_TIMER_SECONDS,
        "door": door,
    })


@app.post("/api/doors/<subject>/<int:door_number>/submit")
def submit_door_answer(subject: str, door_number: int):
    subject = subject.lower().strip()
    if not is_valid_subject(subject):
        return jsonify({"error": "Invalid subject. Use eee, ep, or mfc."}), 400
    if not (1 <= door_number <= TOTAL_DOORS):
        return jsonify({"error": "Door number must be between 1 and 100."}), 400

    data = request.get_json(silent=True) or {}
    user_id = data.get("user_id")
    answer = (data.get("answer") or "").strip()
    time_remaining = int(data.get("time_remaining", DOOR_TIMER_SECONDS))

    if not answer:
        return jsonify({"error": "Please type an answer before unlocking."}), 400

    if time_remaining <= 0:
        return jsonify({
            "unlocked": False,
            "reason": "timeout",
            "feedback": "Time expired! Resetting the 8-minute lock for this door.",
            "timer_seconds": DOOR_TIMER_SECONDS,
        }), 200

    door = get_door_payload(subject, door_number, include_reference=True)
    if not door:
        return jsonify({"error": "Door not found."}), 404

    verdict = evaluate_answer(
        subject=subject,
        unit=get_unit_for_door(door_number),
        question=door["question"],
        reference_answer=door["reference_answer"],
        user_answer=answer,
    )

    unlocked = bool(verdict.get("relevant"))
    next_door = min(door_number + 1, TOTAL_DOORS) if unlocked else door_number

    # Optional MySQL attempt logging (safe fallback if DB isn't wired yet)
    try:
        conn = get_db_connection()
        if conn:
            with conn.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO attempts
                        (user_id, subject_code, door_number, submitted_answer, unlocked, score, time_remaining)
                    VALUES (%s, %s, %s, %s, %s, %s, %s)
                    """,
                    (
                        user_id,
                        subject,
                        door_number,
                        answer,
                        unlocked,
                        verdict.get("score", 0),
                        time_remaining,
                    ),
                )
            conn.commit()
            conn.close()
    except Exception as exc:
        app.logger.warning("DB log skipped: %s", exc)

    return jsonify({
        "unlocked": unlocked,
        "score": verdict.get("score", 0),
        "feedback": verdict.get("feedback", ""),
        "current_door": door_number,
        "next_door": next_door,
        "completed_game": unlocked and door_number == TOTAL_DOORS,
    })


@app.get("/api/progress/<int:user_id>/<subject>")
def get_progress(user_id: int, subject: str):
    subject = subject.lower().strip()
    if not is_valid_subject(subject):
        return jsonify({"error": "Invalid subject."}), 400

    try:
        conn = get_db_connection()
        if not conn:
            return jsonify({"user_id": user_id, "subject": subject, "highest_unlocked_door": 1})

        with conn.cursor() as cursor:
            cursor.execute(
                """
                SELECT COALESCE(MAX(door_number), 0) AS max_door
                FROM attempts
                WHERE user_id = %s AND subject_code = %s AND unlocked = TRUE
                """,
                (user_id, subject),
            )
            row = cursor.fetchone()
            max_door = row["max_door"] if isinstance(row, dict) else row[0]
        conn.close()

        next_door = min(max_door + 1, TOTAL_DOORS)
        return jsonify({
            "user_id": user_id,
            "subject": subject,
            "unlocked_doors": max_door,
            "next_door": next_door,
            "unit": get_unit_for_door(next_door),
        })
    except Exception as exc:
        return jsonify({"error": f"Could not fetch progress: {exc}"}), 500


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)