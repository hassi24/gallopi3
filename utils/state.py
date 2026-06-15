"""Session state initialization and helpers."""

from __future__ import annotations

from datetime import date
from typing import Any

import streamlit as st

from utils.storage import load_user_data, save_user_data


DEFAULT_STATE: dict[str, Any] = {
    "initialized": False,
    "onboarding_step": 0,
    "onboarding_complete": False,
    "user_id": None,
    "name": "",
    "avatar": "🦊",
    "daily_goal_minutes": 10,
    "skill_level": 1,
    "skill_test_done": False,
    "skill_test_score": 0,
    "xp": 0,
    "streak": 0,
    "last_practice_date": None,
    "hearts": 5,
    "theme": "dark",
    "current_category": "communication",
    "used_question_ids": [],
    "practice_feedback": None,
    "practice_transcript": "",
    "practice_question": None,
    "lesson_complete": False,
    "last_xp_earned": 0,
    "friends": [],
    "pending_friend_requests": [],
    "settings": {
        "notifications": True,
        "sound_effects": True,
        "daily_reminder": True,
    },
    "completed_levels": {},
    "badges": [],
    "level_scores": {},
    "selected_level": 1,
}


def init_session_state() -> None:
    for key, value in DEFAULT_STATE.items():
        if key not in st.session_state:
            st.session_state[key] = value.copy() if isinstance(value, (dict, list)) else value

    if st.session_state.get("user_id") and not st.session_state.get("initialized"):
        hydrate_from_storage(st.session_state["user_id"])
        st.session_state["initialized"] = True


def hydrate_from_storage(user_id: str) -> None:
    data = load_user_data(user_id)
    if not data:
        return
    for key in (
        "name", "avatar", "daily_goal_minutes", "skill_level", "skill_test_done",
        "skill_test_score", "xp", "streak", "last_practice_date", "hearts", "theme",
        "current_category", "used_question_ids", "friends", "pending_friend_requests",
        "settings", "onboarding_complete", "completed_levels", "badges", "level_scores",
    ):
        if key in data:
            st.session_state[key] = data[key]
    st.session_state["onboarding_complete"] = data.get("onboarding_complete", False)
    st.session_state["onboarding_step"] = 5 if st.session_state["onboarding_complete"] else 0


def persist_user() -> None:
    user_id = st.session_state.get("user_id")
    if not user_id:
        return
    payload = {
        "user_id": user_id,
        "name": st.session_state.get("name", ""),
        "avatar": st.session_state.get("avatar", "🦊"),
        "daily_goal_minutes": st.session_state.get("daily_goal_minutes", 10),
        "skill_level": st.session_state.get("skill_level", 1),
        "skill_test_done": st.session_state.get("skill_test_done", False),
        "skill_test_score": st.session_state.get("skill_test_score", 0),
        "xp": st.session_state.get("xp", 0),
        "streak": st.session_state.get("streak", 0),
        "last_practice_date": st.session_state.get("last_practice_date"),
        "hearts": st.session_state.get("hearts", 5),
        "theme": st.session_state.get("theme", "dark"),
        "current_category": st.session_state.get("current_category", "communication"),
        "used_question_ids": st.session_state.get("used_question_ids", []),
        "friends": st.session_state.get("friends", []),
        "pending_friend_requests": st.session_state.get("pending_friend_requests", []),
        "settings": st.session_state.get("settings", DEFAULT_STATE["settings"].copy()),
        "onboarding_complete": st.session_state.get("onboarding_complete", False),
        "completed_levels": st.session_state.get("completed_levels", {}),
        "badges": st.session_state.get("badges", []),
        "level_scores": st.session_state.get("level_scores", {}),
    }
    save_user_data(user_id, payload)


def require_onboarding() -> bool:
    """Return True if user can proceed; False triggers redirect hint."""
    init_session_state()
    return bool(st.session_state.get("onboarding_complete"))


def update_streak() -> None:
    today = date.today().isoformat()
    last = st.session_state.get("last_practice_date")
    if last == today:
        return
    if last:
        from datetime import datetime, timedelta

        last_dt = datetime.fromisoformat(last).date()
        if last_dt == date.today() - timedelta(days=1):
            st.session_state["streak"] = st.session_state.get("streak", 0) + 1
        elif last_dt != date.today():
            st.session_state["streak"] = 1
    else:
        st.session_state["streak"] = 1
    st.session_state["last_practice_date"] = today


def add_xp(amount: int) -> int:
    st.session_state["xp"] = st.session_state.get("xp", 0) + amount
    st.session_state["last_xp_earned"] = amount
    from utils.progression import check_badges

    check_badges()
    persist_user()
    return amount