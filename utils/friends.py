"""Friend system helpers."""

from __future__ import annotations

import streamlit as st

from utils.storage import find_user_by_name, get_all_users, load_user_data, save_user_data


def get_friends_profiles() -> list[dict]:
    friends = st.session_state.get("friends", [])
    profiles = []
    for fid in friends:
        data = load_user_data(fid)
        if data:
            profiles.append(data)
    return profiles


def add_friend_by_name(name: str) -> tuple[bool, str]:
    name = name.strip()
    if not name:
        return False, "Enter a name to add."
    if name.lower() == st.session_state.get("name", "").lower():
        return False, "You can't add yourself!"

    target = find_user_by_name(name)
    if not target:
        return False, f"No user named '{name}' found. Try Alex Rivera, Sam Chen, or Jordan Lee."

    fid = target["user_id"]
    friends = st.session_state.setdefault("friends", [])
    if fid in friends:
        return False, f"{name} is already your friend."

    friends.append(fid)
    from utils.progression import check_badges
    from utils.state import persist_user

    check_badges()
    persist_user()
    return True, f"🎉 {target.get('avatar', '🦊')} {name} added as a friend!"


def remove_friend(user_id: str) -> None:
    friends = st.session_state.get("friends", [])
    if user_id in friends:
        friends.remove(user_id)
        from utils.state import persist_user

        persist_user()


def get_friends_leaderboard() -> list[dict]:
    me = {
        "name": st.session_state.get("name", "You"),
        "avatar": st.session_state.get("avatar", "🦊"),
        "xp": st.session_state.get("xp", 0),
        "streak": st.session_state.get("streak", 0),
        "is_me": True,
    }
    rows = [me]
    for f in get_friends_profiles():
        rows.append({
            "name": f.get("name", "?"),
            "avatar": f.get("avatar", "🦊"),
            "xp": f.get("xp", 0),
            "streak": f.get("streak", 0),
            "is_me": False,
        })
    return sorted(rows, key=lambda r: (r["xp"], r["streak"]), reverse=True)
