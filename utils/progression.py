"""Levels, XP, badges, and progression logic."""

from __future__ import annotations

import streamlit as st

CATEGORIES = {
    "communication": {"label": "Communication", "icon": "💬", "color": "#1CB0F6"},
    "teamwork": {"label": "Teamwork", "icon": "🤝", "color": "#58CC02"},
    "problem_solving": {"label": "Problem Solving", "icon": "🧩", "color": "#FF9600"},
    "conflict_resolution": {"label": "Conflict Resolution", "icon": "⚖️", "color": "#CE82FF"},
    "leadership": {"label": "Leadership", "icon": "👑", "color": "#FFC800"},
    "stakeholder_communication": {
        "label": "Executive Communication",
        "icon": "🎯",
        "color": "#FF4B4B",
    },
}

LEVELS_PER_CATEGORY = 5

BADGE_DEFINITIONS = {
    "first_steps": {"name": "First Steps", "icon": "👣", "desc": "Complete your first practice"},
    "streak_3": {"name": "On Fire", "icon": "🔥", "desc": "3-day streak"},
    "streak_7": {"name": "Week Warrior", "icon": "🏆", "desc": "7-day streak"},
    "streak_30": {"name": "Unstoppable", "icon": "💎", "desc": "30-day streak"},
    "xp_100": {"name": "Rising Star", "icon": "⭐", "desc": "Earn 100 XP"},
    "xp_500": {"name": "Skill Builder", "icon": "🚀", "desc": "Earn 500 XP"},
    "xp_1000": {"name": "Elite Communicator", "icon": "🌟", "desc": "Earn 1000 XP"},
    "perfect_score": {"name": "Flawless", "icon": "💯", "desc": "Score 95+ on a practice"},
    "category_master": {"name": "Category Master", "icon": "🎖️", "desc": "Complete all levels in a category"},
    "social_butterfly": {"name": "Social Butterfly", "icon": "🦋", "desc": "Add 3 friends"},
    "skill_test_pro": {"name": "Quick Learner", "icon": "🧠", "desc": "Score 80+ on skill placement"},
}


def init_progression_keys() -> None:
    if "completed_levels" not in st.session_state:
        st.session_state["completed_levels"] = {}
    if "badges" not in st.session_state:
        st.session_state["badges"] = []
    if "level_scores" not in st.session_state:
        st.session_state["level_scores"] = {}


def level_key(category: str, level: int) -> str:
    return f"{category}:{level}"


def is_level_unlocked(category: str, level: int) -> bool:
    if level == 1:
        return True
    prev = level_key(category, level - 1)
    return prev in st.session_state.get("completed_levels", {})


def is_level_completed(category: str, level: int) -> bool:
    return level_key(category, level) in st.session_state.get("completed_levels", {})


def complete_level(category: str, level: int, score: int) -> None:
    init_progression_keys()
    key = level_key(category, level)
    st.session_state["completed_levels"][key] = True
    st.session_state["level_scores"][key] = max(
        score, st.session_state["level_scores"].get(key, 0)
    )
    check_badges()


def category_progress(category: str) -> float:
    completed = sum(
        1 for lvl in range(1, LEVELS_PER_CATEGORY + 1) if is_level_completed(category, lvl)
    )
    return (completed / LEVELS_PER_CATEGORY) * 100


def total_levels_completed() -> int:
    return len(st.session_state.get("completed_levels", {}))


def unlock_badge(badge_id: str) -> bool:
    badges = st.session_state.setdefault("badges", [])
    if badge_id not in badges and badge_id in BADGE_DEFINITIONS:
        badges.append(badge_id)
        return True
    return False


def check_badges() -> list[str]:
    newly: list[str] = []
    xp = st.session_state.get("xp", 0)
    streak = st.session_state.get("streak", 0)
    friends = len(st.session_state.get("friends", []))
    skill_score = st.session_state.get("skill_test_score", 0)

    checks = [
        ("first_steps", total_levels_completed() >= 1),
        ("streak_3", streak >= 3),
        ("streak_7", streak >= 7),
        ("streak_30", streak >= 30),
        ("xp_100", xp >= 100),
        ("xp_500", xp >= 500),
        ("xp_1000", xp >= 1000),
        ("social_butterfly", friends >= 3),
        ("skill_test_pro", skill_score >= 80),
    ]
    for badge_id, condition in checks:
        if condition and unlock_badge(badge_id):
            newly.append(badge_id)

    for cat in CATEGORIES:
        if all(is_level_completed(cat, lvl) for lvl in range(1, LEVELS_PER_CATEGORY + 1)):
            if unlock_badge("category_master"):
                newly.append("category_master")
                break

    scores = st.session_state.get("level_scores", {}).values()
    if any(s >= 95 for s in scores):
        if unlock_badge("perfect_score"):
            newly.append("perfect_score")

    return newly


def xp_for_score(score: int, level: int) -> int:
    base = 10 + level * 5
    bonus = int(score / 10)
    return base + bonus


def get_leaderboard(limit: int = 20) -> list[dict]:
    from utils.storage import get_all_users

    users = get_all_users()
    ranked = sorted(users, key=lambda u: (u.get("xp", 0), u.get("streak", 0)), reverse=True)
    result = []
    for i, user in enumerate(ranked[:limit], start=1):
        result.append({
            "rank": i,
            "name": user.get("name", "Anonymous"),
            "avatar": user.get("avatar", "🦊"),
            "xp": user.get("xp", 0),
            "streak": user.get("streak", 0),
            "user_id": user.get("user_id"),
            "badges": user.get("badges", []),
        })
    return result


def node_type(level: int) -> str:
    if level % 5 == 0:
        return "milestone"
    if level % 3 == 0:
        return "chest"
    return "lesson"
