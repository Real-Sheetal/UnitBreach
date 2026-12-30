from functools import lru_cache
from pathlib import Path
import re

from config import Config


def _candidate_unit_paths(subject: str, unit: int) -> list[Path]:
    """Check nested unit files first, then flat fallback names."""
    subj = subject.lower().strip()
    root = Config.SYLLABUS_DIR
    return [
        root / subj / f"unit{unit}.md",
        root / subj / f"unit_{unit}.md",
        root / f"{subj}_unit{unit}.md",
        root / f"{subj}_unit_{unit}.md",
    ]


@lru_cache(maxsize=64)
def load_unit_markdown(subject: str, unit: int) -> str:
    """Load raw Markdown text for a subject (eee, ep, mfc) and unit (1..5)."""
    subj = subject.lower().strip()
    if subj not in Config.VALID_SUBJECTS or not (1 <= unit <= Config.UNITS_PER_SUBJECT):
        return ""

    for path in _candidate_unit_paths(subj, unit):
        if path.is_file():
            return path.read_text(encoding="utf-8").strip()
    return ""


def chunk_syllabus_text(markdown_text: str, max_chars: int = 900, overlap: int = 120) -> list[str]:
    """Split Markdown syllabus notes into overlapping chunks for AI retrieval."""
    cleaned = re.sub(r"\r\n", "\n", (markdown_text or "")).strip()
    if not cleaned:
        return []

    sections = [s.strip() for s in re.split(r"\n(?=#{1,3}\s+)", cleaned) if s.strip()]
    chunks: list[str] = []
    current = ""

    for section in sections:
        if len(section) > max_chars:
            if current:
                chunks.append(current)
                current = ""
            start = 0
            step = max(1, max_chars - overlap)
            while start < len(section):
                piece = section[start : start + max_chars].strip()
                if piece:
                    chunks.append(piece)
                start += step
            continue

        candidate = f"{current}\n\n{section}".strip() if current else section
        if len(candidate) <= max_chars:
            current = candidate
        else:
            if current:
                chunks.append(current)
            tail = current[-overlap:] if overlap and len(current) > overlap else ""
            current = f"{tail}\n\n{section}".strip() if tail else section

    if current:
        chunks.append(current)
    return chunks


def _tokenize(text: str) -> set[str]:
    return {t for t in re.findall(r"[a-z0-9]+", (text or "").lower()) if len(t) > 1}


def get_syllabus_context(
    subject: str,
    unit: int,
    query: str = "",
    max_chars: int = 1500,
) -> str:
    """Return syllabus context for a unit, optionally ranked by query overlap."""
    raw = load_unit_markdown(subject, unit)
    if not raw:
        return ""

    chunks = chunk_syllabus_text(raw)
    if not query.strip():
        return raw[:max_chars]

    query_tokens = _tokenize(query)
    if not query_tokens:
        return chunks[0][:max_chars]

    ranked = sorted(
        chunks,
        key=lambda c: len(query_tokens & _tokenize(c)),
        reverse=True,
    )

    selected: list[str] = []
    total = 0
    for chunk in ranked:
        if total + len(chunk) + 2 > max_chars:
            continue
        selected.append(chunk)
        total += len(chunk) + 2
        if total >= max_chars * 0.8:
            break

    return "\n\n".join(selected) if selected else raw[:max_chars]


def clear_syllabus_cache() -> None:
    """Clear cached Markdown reads after editing syllabus files."""
    load_unit_markdown.cache_clear()