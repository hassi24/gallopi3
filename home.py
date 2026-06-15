"""Gallopi — soft-skills learning app."""

import streamlit as st

from utils.app_shell import gate_onboarding, setup_page
from utils.components import render_header_stats, render_learning_path
from utils.progression import CATEGORIES
from utils.state import init_session_state, persist_user

setup_page("Learning Path", "Build workplace skills, one level at a time.", wide=True)
init_session_state()

if not st.session_state.get("onboarding_complete"):
    st.markdown(
        """
        <div class="g-card g-card-blue" style="text-align:center;padding:2rem;">
            <div style="font-size:3rem;">🦊</div>
            <h2 style="margin:0;">Welcome to Gallopi</h2>
            <p>Your playful coach for communication, leadership, and teamwork.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if st.button("GET STARTED", type="primary", use_container_width=True):
        st.switch_page("pages/1_Onboarding.py")
    st.stop()

gate_onboarding()
render_header_stats()

st.markdown("### Choose your skill path")
category = st.selectbox(
    "Category",
    options=list(CATEGORIES.keys()),
    format_func=lambda k: f"{CATEGORIES[k]['icon']} {CATEGORIES[k]['label']}",
    index=list(CATEGORIES.keys()).index(st.session_state.get("current_category", "communication")),
)
st.session_state["current_category"] = category
persist_user()

col1, col2 = st.columns([2, 1])
with col1:
    render_learning_path(category)

with col2:
    st.markdown(
        """
        <div class="g-card">
            <div style="font-weight:900;font-size:1.1rem;">Daily Quest</div>
            <p style="color:#9CA3AF;">Complete 1 speaking practice today</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    from utils.theme import render_progress_bar

    from datetime import date

    daily_done = 1 if st.session_state.get("last_practice_date") == date.today().isoformat() else 0
    render_progress_bar(min(100, daily_done * 100), "Today's goal")

    if st.button("QUICK PRACTICE", type="primary", use_container_width=True):
        st.session_state["selected_level"] = st.session_state.get("selected_level", 1)
        st.switch_page("pages/2_Practice_Arena.py")

    st.markdown("---")
    st.markdown("**Categories**")
    for key, meta in CATEGORIES.items():
        from utils.progression import category_progress

        pct = int(category_progress(key))
        st.caption(f"{meta['icon']} {meta['label']} — {pct}%")
