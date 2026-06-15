"""JSON persistence for user profiles and leaderboard data."""

from __future__ import annotations

import json
import uuid
from pathlib import Path
from typing import Any

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
USERS_FILE = DATA_DIR / "users.json"


def ensure_data_dir() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if not USERS_FILE.exists():
        USERS_FILE.write_text("{}", encoding="utf-8")


def _load_all() -> dict[str, Any]:
    ensure_data_dir()
    try:
        return json.loads(USERS_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return {}


def _save_all(data: dict[str, Any]) -> None:
    ensure_data_dir()
    USERS_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")


def create_user_id() -> str:
    return str(uuid.uuid4())[:8]


def load_user_data(user_id: str) -> dict[str, Any] | None:
    all_users = _load_all()
    return all_users.get(user_id)


def save_user_data(user_id: str, payload: dict[str, Any]) -> None:
    all_users = _load_all()
    all_users[user_id] = payload
    _save_all(all_users)


def get_all_users() -> list[dict[str, Any]]:
    return list(_load_all().values())


def find_user_by_name(name: str) -> dict[str, Any] | None:
    name_lower = name.strip().lower()
    for user in _load_all().values():
        if user.get("name", "").strip().lower() == name_lower:
            return user
    return None


def seed_demo_users() -> None:
    """Create demo users for leaderboard/social if none exist."""
    all_users = _load_all()
    if len(all_users) >= 3:
        return
    demos = [
        {"name": "Alex Rivera", "avatar": "🦁", "xp": 420, "streak": 12},
        {"name": "Sam Chen", "avatar": "🐼", "xp": 380, "streak": 8},
        {"name": "Jordan Lee", "avatar": "🦉", "xp": 290, "streak": 5},
    ]
    for demo in demos:
        if find_user_by_name(demo["name"]):
            continue
        uid = create_user_id()
        all_users[uid] = {
            "user_id": uid,
            "name": demo["name"],
            "avatar": demo["avatar"],
            "xp": demo["xp"],
            "streak": demo["streak"],
            "onboarding_complete": True,
            "skill_level": 2,
            "badges": ["first_steps", "streak_7"],
            "completed_levels": {},
            "friends": [],
        }
    _save_all(all_users)
