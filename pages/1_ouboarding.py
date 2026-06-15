"""Onboarding — name, avatar, daily goal, skill placement test."""

import streamlit as st

from utils.app_shell import setup_page
from utils.progression import check_badges
from utils.questions import SKILL_TEST_QUESTIONS
from utils.state import init_session_state, persist_user
from utils.storage import create_user_id
from utils.components import render_coach_message
from utils.theme import COLORS, render_progress_bar

setup_page("Get Started", "Let's build your profile")

AVATARS = ["🦊", "🦁", "🐼", "🦉", "🐸", "🦄", "🐙", "🐯", "🐨", "🐧", "🦋", "🐺"]
GOALS = [
    (5, "Casual", "5 min / day"),
    (10, "Regular", "10 min / day"),
    (15, "Serious", "15 min / day"),
    (20, "Intense", "20 min / day"),
]

init_session_state()
step = st.session_state.get("onboarding_step", 0)
total_steps = 5
render_progress_bar((step / total_steps) * 100, f"Step {step + 1} of {total_steps}")

if step == 0:
    render_coach_message("Hey there! I'm your Gallopi coach. Ready to level up your workplace skills?")
    st.markdown(
        f"""
        <div class="g-card" style="cursor:pointer;">
            <div style="display:flex;align-items:center;gap:1rem;">
                <div style="font-size:2rem;">🧭</div>
                <div>
                    <div style="font-weight:900;font-size:1.15rem;">Find my level</div>
                    <div style="color:{COLORS['text_muted']};">Take a quick placement check so we start at the right difficulty.</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    c1, c2 = st.columns(2)
    with c1:
        if st.button("← BACK", disabled=True):
            pass
    with c2:
        if st.button("CONTINUE", type="primary", use_container_width=True):
            st.session_state["onboarding_step"] = 1
            st.rerun()

elif step == 1:
    render_coach_message("First things first — what should we call you?")
    name = st.text_input("Your name", value=st.session_state.get("name", ""), placeholder="e.g. Alex")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("← BACK"):
            st.session_state["onboarding_step"] = 0
            st.rerun()
    with c2:
        if st.button("CONTINUE", type="primary", use_container_width=True, disabled=not name.strip()):
            st.session_state["name"] = name.strip()
            if not st.session_state.get("user_id"):
                st.session_state["user_id"] = create_user_id()
            st.session_state["onboarding_step"] = 2
            persist_user()
            st.rerun()

elif step == 2:
    render_coach_message(f"Nice to meet you, {st.session_state.get('name', '')}! Pick your avatar.")
    cols = st.columns(4)
    selected = st.session_state.get("avatar", "🦊")
    for i, av in enumerate(AVATARS):
        with cols[i % 4]:
            if st.button(av, key=f"av_{av}", use_container_width=True):
                st.session_state["avatar"] = av
                selected = av
    st.markdown(
        f"<div style='text-align:center;font-size:4rem;margin:1rem 0;'>{selected}</div>",
        unsafe_allow_html=True,
    )
    c1, c2 = st.columns(2)
    with c1:
        if st.button("← BACK"):
            st.session_state["onboarding_step"] = 1
            st.rerun()
    with c2:
        if st.button("CONTINUE", type="primary", use_container_width=True):
            st.session_state["onboarding_step"] = 3
            persist_user()
            st.rerun()

elif step == 3:
    render_coach_message("What's your daily learning goal?")
    choice = st.radio(
        "Daily goal",
        options=[g[0] for g in GOALS],
        format_func=lambda m: next(f"{lbl} — {desc}" for mins, lbl, desc in GOALS if mins == m),
        index=1,
        label_visibility="collapsed",
    )
    for mins, lbl, desc in GOALS:
        active = "border-color:#58CC02;background:rgba(88,204,2,0.1);" if mins == choice else ""
        st.markdown(
            f"""
            <div class="g-card" style="{active}">
                <div style="display:flex;justify-content:space-between;align-items:center;">
                    <strong>{desc}</strong>
                    <span style="color:{COLORS['text_muted']};">{lbl}</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    st.session_state["daily_goal_minutes"] = choice
    c1, c2 = st.columns(2)
    with c1:
        if st.button("← BACK"):
            st.session_state["onboarding_step"] = 2
            st.rerun()
    with c2:
        if st.button("CONTINUE", type="primary", use_container_width=True):
            st.session_state["onboarding_step"] = 4
            persist_user()
            st.rerun()

elif step == 4:
    render_coach_message("Quick placement check — show me what you know!")
    if "skill_test_answers" not in st.session_state:
        st.session_state["skill_test_answers"] = {}

    score = 0
    for q in SKILL_TEST_QUESTIONS:
        st.markdown(f"**{q['prompt']}**")
        ans = st.radio(
            q["prompt"],
            options=list(range(len(q["options"]))),
            format_func=lambda i, opts=q["options"]: opts[i],
            key=f"st_{q['id']}",
            label_visibility="collapsed",
        )
        st.session_state["skill_test_answers"][q["id"]] = ans
        if ans == q["correct"]:
            score += 20

    pct = score
    c1, c2 = st.columns(2)
    with c1:
        if st.button("← BACK"):
            st.session_state["onboarding_step"] = 3
            st.rerun()
    with c2:
        if st.button("SEE RESULTS", type="primary", use_container_width=True):
            st.session_state["skill_test_score"] = pct
            st.session_state["skill_test_done"] = True
            st.session_state["skill_level"] = max(1, min(5, (pct // 20) + 1))
            st.session_state["onboarding_step"] = 5
            check_badges()
            persist_user()
            st.rerun()

elif step == 5:
    pct = st.session_state.get("skill_test_score", 0)
    level = st.session_state.get("skill_level", 1)
    st.markdown(
        f"""
        <div class="g-lesson-complete">
            <div style="font-size:3rem;">🎉</div>
            <h1 style="color:{COLORS['orange']};">You're all set!</h1>
            <p>Placement score: <strong>{pct}%</strong> · Starting level <strong>{level}</strong></p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    render_coach_message(
        f"Welcome aboard, {st.session_state.get('name', '')}! Your learning path is ready.",
        st.session_state.get("avatar", "🦊"),
    )
    if st.button("START LEARNING", type="primary", use_container_width=True):
        st.session_state["onboarding_complete"] = True
        st.session_state["onboarding_step"] = 5
        st.session_state.setdefault("completed_levels", {})
        st.session_state.setdefault("badges", [])
        st.session_state.setdefault("level_scores", {})
        persist_user()
        st.switch_page("Home.py")
