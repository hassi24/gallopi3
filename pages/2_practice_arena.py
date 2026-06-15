"""Practice Arena — Duolingo-style speaking & response checks."""

import pip as st

from utils.app_shell import gate_onboarding, setup_page
from utils.components import (
    render_coach_message,
    render_duolingo_result, v       
    render_header_stats,
    render_lesson_complete,
)
from utils.lesson_feedback import check_answer, parse_key_points
from utils.progression import CATEGORIES, complete_level, is_level_unlocked, xp_for_score
from utils.questions import pick_question
from utils.state import add_xp, persist_user, update_streak
from utils.theme import COLORS, render_pill

setup_page("Practice Arena", "Practice scenarios and check your answer")
gate_onboarding()
render_header_stats()

category = st.session_state.get("current_category", "communication")
level = st.session_state.get("selected_level", 1)
meta = CATEGORIES[category]
hearts = st.session_state.get("hearts", 5)

if hearts <= 0:
    st.error("You're out of hearts! Come back tomorrow or review past lessons.")
    if st.button("BACK TO PATH"):
        st.session_state["hearts"] = 5
        persist_user()
        st.switch_page("Home.py")
    st.stop()

if not is_level_unlocked(category, level):
    st.error("This level is locked. Complete the previous level first.")
    if st.button("BACK TO PATH"):
        st.switch_page("Home.py")
    st.stop()

if st.session_state.get("lesson_complete") and st.session_state.get("practice_feedback"):
    fb = st.session_state["practice_feedback"]
    if fb.get("passed"):
        render_lesson_complete(fb.get("accuracy", 0), st.session_state.get("last_xp_earned", 0))
    render_duolingo_result(fb, st.session_state.get("avatar", "🦊"))
    c1, c2 = st.columns(2)
    with c1:
        if not fb.get("passed") and st.button("TRY AGAIN", use_container_width=True):
            st.session_state["lesson_complete"] = False
            st.session_state["practice_feedback"] = None
            st.rerun()
    with c2:
        if st.button("CONTINUE", type="primary", use_container_width=True, disabled=not fb.get("passed")):
            st.session_state["lesson_complete"] = False
            st.session_state["practice_feedback"] = None
            st.session_state["practice_question"] = None
            st.session_state["practice_transcript"] = ""
            st.switch_page("Home.py")
    if not fb.get("passed"):
        st.caption("Score 70%+ to unlock the next level and continue.")
    st.stop()

if not st.session_state.get("practice_question"):
    question = pick_question(category, level)
    if not question:
        st.error("No questions available for this level.")
        st.stop()
    st.session_state["practice_question"] = question

question = st.session_state["practice_question"]
key_points = parse_key_points(question.tips)

st.markdown(
    f"""
    <span class="g-pill g-pill-purple">SPEAKING PRACTICE</span>
    <h2 style="margin-top:0.75rem;">{meta['icon']} {meta['label']} · Level {level}</h2>
    """,
    unsafe_allow_html=True,
)

render_coach_message(question.prompt, st.session_state.get("avatar", "🦊"))

st.markdown(
    f"""
    <div class="g-card">
        <div style="color:{COLORS['text_muted']};">{question.context}</div>
    </div>
    """,
    unsafe_allow_html=True,
)

render_pill(f"Difficulty: {question.difficulty.title()}", "orange")

st.markdown("#### 🎤 Practice out loud, then write your answer")
st.caption("Say your response aloud first — then type it below and tap CHECK.")

try:
    audio = st.audio_input("Record your practice (optional)")
    if audio:
        st.audio(audio.getvalue(), format=audio.type or "audio/webm")
        st.success("Recording saved for practice — now type your answer below.")
except Exception:
    pass

if "practice_transcript" not in st.session_state:
    st.session_state["practice_transcript"] = ""

st.markdown("**Word bank** — tap chips to add key ideas to your answer")
chip_cols = st.columns(min(len(key_points), 4) or 1)
for i, point in enumerate(key_points):
    with chip_cols[i % len(chip_cols)]:
        if st.button(point[:28], key=f"chip_{question.id}_{i}", use_container_width=True):
            current = st.session_state.get("practice_transcript", "")
            addition = point if not current else f" {point}"
            st.session_state["practice_transcript"] = (current + addition).strip()
            st.rerun()

answer = st.text_area(
    "Your answer",
    value=st.session_state.get("practice_transcript", ""),
    height=140,
    placeholder="Hi team — thanks for having me. I'm Alex, joining as...",
    label_visibility="collapsed",
)
st.session_state["practice_transcript"] = answer

st.markdown("---")
col_a, col_b = st.columns([1, 2])
with col_a:
    skip = st.button("SKIP")
with col_b:
    submit = st.button("CHECK", type="primary", use_container_width=True)

if skip:
    st.session_state["practice_question"] = None
    st.session_state["practice_transcript"] = ""
    st.switch_page("Home.py")

if submit:
    if not answer.strip():
        st.error("Type your answer before checking.")
    else:
        feedback = check_answer(answer, question, level)

        if feedback["hearts_lost"]:
            st.session_state["hearts"] = max(0, hearts - feedback["hearts_lost"])

        if feedback["passed"]:
            update_streak()
            add_xp(xp_for_score(feedback["accuracy"], level))
            complete_level(category, level, feedback["accuracy"])

        persist_user()
        st.session_state["practice_feedback"] = feedback
        st.session_state["lesson_complete"] = True
        st.rerun()
