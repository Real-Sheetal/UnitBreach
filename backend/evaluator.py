import json
import re
import urllib.error
import urllib.request

from config import Config

try:
    from syllabus_loader import get_syllabus_context
except ImportError:
    def get_syllabus_context(subject: str, unit: int) -> str:
        return ""

_STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from", "has",
    "in", "is", "it", "of", "on", "or", "that", "the", "to", "was", "were",
    "with", "what", "which", "when", "where", "why", "how", "into", "this",
}


def _tokenize(text: str) -> set[str]:
    tokens = re.findall(r"[a-z0-9]+", (text or "").lower())
    return {t for t in tokens if len(t) > 1 and t not in _STOPWORDS}


def _heuristic_evaluate(reference_answer: str, user_answer: str) -> dict:
    """Fallback evaluator when no LLM API key is configured or the request fails."""
    ref_tokens = _tokenize(reference_answer)
    user_tokens = _tokenize(user_answer)

    if not user_tokens or len(user_answer.strip()) < 4:
        return {
            "relevant": False,
            "score": 0.0,
            "feedback": "Answer is too short or empty. Type a concrete syllabus explanation to unlock the door.",
            "mode": "heuristic",
        }

    if not ref_tokens:
        overlap = 0.7 if len(user_tokens) >= 3 else 0.3
    else:
        overlap = len(ref_tokens & user_tokens) / len(ref_tokens)

    # Boost slightly if the student gives a clear, multi-term explanation
    score = round(min(1.0, overlap * 1.15), 2)
    relevant = score >= Config.RELEVANCE_THRESHOLD

    feedback = (
        "Key syllabus concepts match. Door unlocked!"
        if relevant
        else "Not quite aligned with the lock's reference concept yet. Try mentioning the core law, formula, or definition."
    )
    return {
        "relevant": relevant,
        "score": score,
        "feedback": feedback,
        "mode": "heuristic",
    }


def _call_llm_evaluator(
    subject: str,
    unit: int,
    question: str,
    reference_answer: str,
    user_answer: str,
    syllabus_context: str,
) -> dict | None:
    """Call an OpenAI-compatible chat completions endpoint for JSON relevance grading."""
    if not Config.LLM_API_KEY:
        return None

    system_prompt = (
        "You are the grading engine for UnitBreach, an academic escape room game. "
        "Decide whether the player's typed answer is conceptually relevant and accurate "
        "with respect to the question, reference answer, and syllabus notes. "
        "Allow paraphrasing and minor notation differences. "
        "Respond ONLY with valid JSON: "
        '{"score": <float 0.0 to 1.0>, "relevant": <bool>, "feedback": "<short 1-2 sentence tip>"}'
    )

    user_prompt = (
        f"Subject: {subject.upper()} | Unit: {unit}/5\n"
        f"Question: {question}\n"
        f"Reference Answer: {reference_answer}\n"
        f"Syllabus Context: {syllabus_context[:1500] or 'N/A'}\n"
        f"Player Answer: {user_answer}"
    )

    payload = {
        "model": Config.LLM_MODEL,
        "temperature": 0.1,
        "response_format": {"type": "json_object"},
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
    }

    req = urllib.request.Request(
        url="https://api.openai.com/v1/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {Config.LLM_API_KEY}",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=Config.LLM_TIMEOUT_SECONDS) as resp:
            body = json.loads(resp.read().decode("utf-8"))
        content = body["choices"][0]["message"]["content"]
        parsed = json.loads(content)

        score = float(parsed.get("score", 0.0))
        score = max(0.0, min(1.0, score))
        relevant = bool(parsed.get("relevant", score >= Config.RELEVANCE_THRESHOLD))
        feedback = str(parsed.get("feedback", "")).strip() or (
            "Door unlocked!" if relevant else "Answer did not satisfy the lock criteria."
        )
        return {
            "relevant": relevant,
            "score": round(score, 2),
            "feedback": feedback,
            "mode": "llm",
        }
    except (urllib.error.URLError, TimeoutError, KeyError, ValueError, json.JSONDecodeError):
        return None


def evaluate_answer(
    subject: str,
    unit: int,
    question: str,
    reference_answer: str,
    user_answer: str,
) -> dict:
    """Evaluate a player's answer against the door's reference and unit syllabus."""
    cleaned_answer = (user_answer or "").strip()
    if not cleaned_answer:
        return {
            "relevant": False,
            "score": 0.0,
            "feedback": "Enter an answer before attempting to breach the door.",
            "mode": "validation",
        }

    syllabus_context = get_syllabus_context(subject, unit)
    llm_result = _call_llm_evaluator(
        subject=subject,
        unit=unit,
        question=question,
        reference_answer=reference_answer,
        user_answer=cleaned_answer,
        syllabus_context=syllabus_context,
    )
    if llm_result is not None:
        return llm_result

    return _heuristic_evaluate(reference_answer, cleaned_answer)