"""Shared page bootstrap for all Gallopi screens."""

from __future__ import annotations

import streamlit as st

from utils.state import init_session_state, require_onboarding
from utils.storage import seed_demo_users
from utils.theme import inject_global_css, render_logo


def setup_page(title: str, subtitle: str = "", *, wide: bool = False) -> None:
    st.set_page_config(
        page_title=f"Gallopi · {title}",
        page_icon="🦊",
        layout="wide" if wide else "centered",
        initial_sidebar_state="expanded",
    )
    init_session_state()
    seed_demo_users()
    inject_global_css()
    _render_sidebar()
    render_logo(subtitle or title)


def _render_sidebar() -> None:
    with st.sidebar:
        st.markdown("### Navigate")
        if st.session_state.get("onboarding_complete"):
            st.page_link("Home.py", label="🏠 Learning Path")
            st.page_link("pages/2_Practice_Arena.py", label="🎤 Practice Arena")
            st.page_link("pages/3_Leaderboard.py", label="🏆 Leaderboard")
            st.page_link("pages/4_Profile.py", label="👤 Profile")
            st.page_link("pages/5_Friends.py", label="🤝 Friends")
            st.page_link("pages/6_Settings.py", label="⚙️ Settings")
        else:
            st.page_link("pages/1_Onboarding.py", label="✨ Get Started")

        st.divider()
        if st.session_state.get("name"):
            st.markdown(
                f"**{st.session_state.get('avatar', '🦊')} {st.session_state.get('name')}**"
            )
            st.caption(f"⚡ {st.session_state.get('xp', 0)} XP · 🔥 {st.session_state.get('streak', 0)} streak")


def gate_onboarding() -> None:
    if not require_onboarding():
        st.warning("Complete onboarding to unlock Gallopi.")
        if st.button("GO TO ONBOARDING"):
            st.switch_page("pages/1_Onboarding.py")
        st.stop()
