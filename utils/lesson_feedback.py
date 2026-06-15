"""Duolingo-style lesson checking — rubric-based, no AI."""

from __future__ import annotations

import re
from typing import Any

from utils.questions import Question

PASS_THRESHOLD = 70

GRADE_BANDS = [
    (95, "AMAZING", "Perfect!", "You nailed every key part of this scenario."),
    (85, "GREAT", "Great job!", "Strong answer — you're building real workplace fluency."),
    (70, "GOOD", "Nice work!", "You covered the essentials. Keep sharpening the details."),
    (50, "KEEP GOING", "Almost there!", "You got some pieces right — review the model answer and try again."),
    (0, "TRY AGAIN", "Not quite!", "Check the key points below and give it another shot."),
]


def parse_key_points(tips: str) -> list[str]:
    parts = re.split(r"[,;]|(?:\band\b)", tips, flags=re.IGNORECASE)
    return [p.strip().strip(".") for p in parts if len(p.strip()) > 2]


def _point_keywords(point: str) -> list[str]:
    words = re.findall(r"[a-zA-Z]{4,}", point.lower())
    stop = {"with", "your", "that", "this", "from", "into", "about", "their", "them", "have", "will"}
    return [w for w in words if w not in stop][:4] or [point.lower()[:6]]


def _point_hit(answer: str, point: str) -> bool:
    answer_l = answer.lower()
    keywords = _point_keywords(point)
    hits = sum(1 for kw in keywords if kw in answer_l)
    return hits >= max(1, len(keywords) // 2)


def _min_words(level: int) -> int:
    return 20 + (level - 1) * 8


def build_model_answer(question: Question) -> str:
    points = parse_key_points(question.tips)
    joined = "; ".join(points)
    return (
        f"When facing \"{question.prompt}\", a strong response should include: {joined}. "
        f"Keep it clear, professional, and end with a concrete next step."
    )


def check_answer(answer: str, question: Question, level: int) -> dict[str, Any]:
    answer = answer.strip()
    points = parse_key_points(question.tips)
    min_words = _min_words(level)
    word_count = len(answer.split())

    if word_count < 8:
        return {
            "passed": False,
            "accuracy": 0,
            "grade_label": "TRY AGAIN",
            "headline": "Too short!",
            "coach_message": "Give a fuller answer — aim for at least a few complete sentences.",
            "points_hit": [],
            "points_missed": points,
            "model_answer": build_model_answer(question),
            "hearts_lost": 1,
            "word_count": word_count,
            "min_words": min_words,
        }

    points_hit = [p for p in points if _point_hit(answer, p)]
    points_missed = [p for p in points if p not in points_hit]

    point_score = int((len(points_hit) / max(len(points), 1)) * 100)
    length_score = min(100, int((word_count / min_words) * 100))
    prompt_words = set(re.findall(r"[a-zA-Z]{4,}", question.prompt.lower()))
    answer_words = set(re.findall(r"[a-zA-Z]{4,}", answer.lower()))
    relevance_bonus = min(15, len(prompt_words & answer_words) * 5)

    accuracy = min(100, int(point_score * 0.7 + length_score * 0.3 + relevance_bonus))
    passed = accuracy >= PASS_THRESHOLD

    grade_label, headline, coach_message = GRADE_BANDS[-1][1], GRADE_BANDS[-1][2], GRADE_BANDS[-1][3]
    for threshold, label, hl, msg in GRADE_BANDS:
        if accuracy >= threshold:
            grade_label, headline, coach_message = label, hl, msg
            break

    hearts_lost = 0 if passed else (1 if accuracy < 50 else 0)

    return {
        "passed": passed,
        "accuracy": accuracy,
        "grade_label": grade_label,
        "headline": headline,
        "coach_message": coach_message,
        "points_hit": points_hit,
        "points_missed": points_missed,
        "model_answer": build_model_answer(question),
        "hearts_lost": hearts_lost,
        "word_count": word_count,
        "min_words": min_words,
    }
