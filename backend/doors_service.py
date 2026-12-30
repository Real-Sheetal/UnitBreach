from config import Config
from db import get_db_connection

try:
    from syllabus_loader import get_syllabus_context
except ImportError:
    def get_syllabus_context(subject: str, unit: int) -> str:
        return ""

_FALLBACK_DOORS: dict[str, dict[int, dict]] = {
    "eee": {
        1: {
            "title": "The First Circuit",
            "clue": "Before current can chase voltage, you must balance the node.",
            "question": "State Kirchhoff's Current Law (KCL) and explain why charge is conserved at a junction.",
            "reference_answer": "The algebraic sum of currents entering a node equals zero (sum in = sum out), reflecting conservation of electric charge.",
        },
        21: {
            "title": "Unit 2 Breach: Core Flux",
            "clue": "Magnetic pressure meets opposition in the iron lock.",
            "question": "Define magnetomotive force (MMF) and reluctance in a magnetic circuit.",
            "reference_answer": "MMF is NI (ampere-turns) driving magnetic flux; reluctance is l / (mu * A), opposing flux establishment.",
        },
    },
    "ep": {
        1: {
            "title": "Standing Echoes",
            "clue": "A hall's memory lingers until absorption reclaims it.",
            "question": "Define reverberation time and state what Sabine's formula relates it to.",
            "reference_answer": "Time for sound energy density to drop by 60 dB; Sabine's formula relates it to room volume and total absorption.",
        },
        21: {
            "title": "Unit 2 Breach: Matter Waves",
            "clue": "Momentum hides a wavelength inside the vault.",
            "question": "Write de Broglie's wavelength relation and explain its physical meaning.",
            "reference_answer": "lambda = h / p, showing moving particles exhibit wave-like behavior inversely proportional to momentum.",
        },
    },
    "mfc": {
        1: {
            "title": "Logic Gate Zero",
            "clue": "Every statement has a shadow that flips its truth.",
            "question": "State De Morgan's laws for propositional logic or set operations.",
            "reference_answer": "Complement of a union equals intersection of complements; complement of an intersection equals union of complements.",
        },
        21: {
            "title": "Unit 2 Breach: Spanning Lock",
            "clue": "Connect every node with zero cycles at minimum cost.",
            "question": "What is a Minimum Spanning Tree (MST) and how does it differ from a general spanning tree?",
            "reference_answer": "A spanning tree connecting all vertices with minimum total edge weight; a general spanning tree has no weight-minimality requirement.",
        },
    },
}


def is_valid_subject(subject: str) -> bool:
    return subject.lower().strip() in Config.VALID_SUBJECTS


def get_unit_for_door(door_number: int) -> int:
    """Map doors 1..100 to units 1..5 (20 doors per unit)."""
    if not (1 <= door_number <= Config.TOTAL_DOORS):
        raise ValueError(f"door_number must be between 1 and {Config.TOTAL_DOORS}")
    return ((door_number - 1) // Config.DOORS_PER_UNIT) + 1


def get_door_in_unit(door_number: int) -> int:
    """Return 1..20 position within the current unit."""
    return ((door_number - 1) % Config.DOORS_PER_UNIT) + 1


def _fetch_door_from_db(subject: str, door_number: int) -> dict | None:
    conn = get_db_connection()
    if not conn:
        return None

    try:
        with conn.cursor() as cursor:
            cursor.execute(
                """
                SELECT subject_code, door_number, unit_number, title, clue, question, reference_answer
                FROM doors
                WHERE subject_code = %s AND door_number = %s
                LIMIT 1
                """,
                (subject, door_number),
            )
            return cursor.fetchone()
    except Exception:
        return None
    finally:
        conn.close()


def get_door_payload(subject: str, door_number: int, include_reference: bool = False) -> dict | None:
    subject = subject.lower().strip()
    if not is_valid_subject(subject) or not (1 <= door_number <= Config.TOTAL_DOORS):
        return None

    unit = get_unit_for_door(door_number)
    door_in_unit = get_door_in_unit(door_number)
    record = _fetch_door_from_db(subject, door_number)

    if record:
        payload = {
            "title": record["title"],
            "unit": record["unit_number"],
            "door_in_unit": door_in_unit,
            "clue": record["clue"],
            "question": record["question"],
        }
        if include_reference:
            payload["reference_answer"] = record["reference_answer"]
        return payload

    fallback = _FALLBACK_DOORS.get(subject, {}).get(door_number)
    if fallback:
        payload = {
            "title": fallback["title"],
            "unit": unit,
            "door_in_unit": door_in_unit,
            "clue": fallback["clue"],
            "question": fallback["question"],
        }
        if include_reference:
            payload["reference_answer"] = fallback["reference_answer"]
        return payload

    # Procedural placeholder so all 100 doors stay playable before seed_doors.sql is complete
    context_excerpt = get_syllabus_context(subject, unit)[:240]
    payload = {
        "title": f"{subject.upper()} Vault — Unit {unit}, Lock #{door_in_unit}",
        "unit": unit,
        "door_in_unit": door_in_unit,
        "clue": f"Review Unit {unit} core definitions and formulas to forge Door {door_number}'s key.",
        "question": (
            f"Explain a key concept, law, or theorem from {subject.upper()} Unit {unit} "
            f"relevant to Door {door_number} (Checkpoint {door_in_unit}/20)."
        ),
    }
    if include_reference:
        payload["reference_answer"] = context_excerpt or f"{subject.upper()} Unit {unit} syllabus concepts."
    return payload