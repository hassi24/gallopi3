"""Settings — theme, notifications, account."""

import streamlit as st

from utils.app_shell import gate_onboarding, setup_page
from utils.state import persist_user

setup_page("Settings", "Customize your experience")
gate_onboarding()

settings = st.session_state.setdefault("settings", {})

st.markdown("### Appearance")
theme = st.radio(
    "Theme",
    options=["dark", "light"],
    index=0 if st.session_state.get("theme", "dark") == "dark" else 1,
    horizontal=True,
    format_func=lambda t: "🌙 Dark" if t == "dark" else "☀️ Light",
)
if theme != st.session_state.get("theme"):
    st.session_state["theme"] = theme
    persist_user()
    st.rerun()

st.markdown("### Notifications")
settings["notifications"] = st.toggle("Push notifications", value=settings.get("notifications", True))
settings["daily_reminder"] = st.toggle("Daily practice reminder", value=settings.get("daily_reminder", True))
settings["sound_effects"] = st.toggle("Sound effects", value=settings.get("sound_effects", True))

st.markdown("### Daily goal")
goal = st.select_slider(
    "Minutes per day",
    options=[5, 10, 15, 20],
    value=st.session_state.get("daily_goal_minutes", 10),
)
st.session_state["daily_goal_minutes"] = goal

st.markdown("### Account")
st.text_input("Display name", value=st.session_state.get("name", ""), disabled=True)
st.caption(f"User ID: `{st.session_state.get('user_id', '—')}`")

if st.button("SAVE SETTINGS", type="primary", use_container_width=True):
    st.session_state["settings"] = settings
    persist_user()
    st.success("Settings saved!")

st.markdown("---")

if st.button("Reset onboarding", type="secondary"):
    st.session_state["onboarding_complete"] = False
    st.session_state["onboarding_step"] = 0
    persist_user()
    st.switch_page("pages/1_Onboarding.py")
