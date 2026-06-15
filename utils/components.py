"""Reusable Streamlit UI components."""

from __future__ import annotations

import streamlit as st

from utils.progression import (
    CATEGORIES,
    BADGE_DEFINITIONS,
    LEVELS_PER_CATEGORY,
    category_progress,
    is_level_completed,
    is_level_unlocked,
    node_type,
)
from utils.theme import COLORS, render_progress_bar, render_stat_chips


def render_learning_path(category: str) -> None:
    meta = CATEGORIES[category]
    progress = category_progress(category)
    st.markdown(
        f"""
        <div class="g-card g-card-green">
            <div style="font-size:0.8rem;font-weight:800;opacity:0.9;letter-spacing:0.06em;">
                SKILL PATH · LEVELS 1–{LEVELS_PER_CATEGORY}
            </div>
            <div style="font-size:1.5rem;font-weight:900;margin-top:0.25rem;">
                {meta["icon"]} {meta["label"]}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    render_progress_bar(progress, f"Path progress · {int(progress)}%")

    cols = st.columns(LEVELS_PER_CATEGORY)
    for i, col in enumerate(cols, start=1):
        ntype = node_type(i)
        icon = "⭐" if ntype == "lesson" else ("🎁" if ntype == "chest" else "🏆")
        with col:
            if is_level_completed(category, i):
                cls = "g-path-node g-path-node-done"
                label = "Done"
            elif is_level_unlocked(category, i):
                cls = "g-path-node g-path-node-active"
                label = "Start" if i == 1 or not is_level_completed(category, i - 1) else "Continue"
            else:
                cls = "g-path-node g-path-node-locked"
                label = "Locked"
                icon = "🔒"

            if ntype == "milestone" and is_level_unlocked(category, i):
                cls = "g-path-node g-path-node-milestone"

            st.markdown(
                f"""
                <div style="text-align:center;margin:1rem 0;">
                    <div style="font-size:0.7rem;font-weight:800;margin-bottom:0.35rem;">{label}</div>
                    <div class="{cls}">{icon}</div>
                    <div style="font-size:0.75rem;font-weight:700;margin-top:0.35rem;color:{COLORS['text_muted']};">
                        L{i}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if is_level_unlocked(category, i):
                if st.button(f"Level {i}", key=f"path_{category}_{i}", use_container_width=True):
                    st.session_state["selected_level"] = i
                    st.session_state["current_category"] = category
                    st.switch_page("pages/2_Practice_Arena.py")


def render_badges_grid(badge_ids: list[str]) -> None:
    cols = st.columns(4)
    for idx, (bid, meta) in enumerate(BADGE_DEFINITIONS.items()):
        unlocked = bid in badge_ids
        with cols[idx % 4]:
            opacity = "1" if unlocked else "0.35"
            st.markdown(
                f"""
                <div class="g-card" style="text-align:center;opacity:{opacity};padding:0.85rem;">
                    <div style="font-size:2rem;">{meta["icon"]}</div>
                    <div style="font-weight:800;font-size:0.85rem;margin-top:0.25rem;">{meta["name"]}</div>
                    <div style="font-size:0.7rem;color:{COLORS['text_muted']};">{meta["desc"]}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )


def render_lesson_complete(score: int, xp_earned: int) -> None:
    st.markdown(
        f"""
        <div class="g-lesson-complete">
            <div style="font-size:3rem;">🎉</div>
            <h1 style="color:{COLORS['orange']};font-weight:900;">Lesson Complete!</h1>
            <p style="color:{COLORS['text_muted']};">Way to go — keep your streak alive.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    c1, c2 = st.columns(2)
    with c1:
        st.markdown(
            f"""
            <div class="g-card" style="text-align:center;border-color:{COLORS['orange']};">
                <div style="font-size:0.75rem;font-weight:800;color:{COLORS['orange']};">TOTAL XP</div>
                <div style="font-size:2rem;font-weight:900;">⚡ {xp_earned}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            f"""
            <div class="g-card" style="text-align:center;border-color:{COLORS['green']};">
                <div style="font-size:0.75rem;font-weight:800;color:{COLORS['green']};">ACCURACY</div>
                <div style="font-size:2rem;font-weight:900;">🎯 {score}%</div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_coach_message(message: str, avatar: str = "🦊") -> None:
    st.markdown(
        f"""
        <div style="display:flex;align-items:flex-start;gap:0.75rem;margin:1rem 0;">
            <div style="font-size:2.5rem;">{avatar}</div>
            <div class="g-speech-bubble" style="flex:1;">
                <div style="font-weight:700;font-size:1.05rem;">{message}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_duolingo_result(feedback: dict, avatar: str = "🦊") -> None:
    passed = feedback.get("passed", False)
    accuracy = feedback.get("accuracy", 0)
    banner_color = COLORS["green"] if passed else COLORS["orange"] if accuracy >= 50 else COLORS["red"]
    icon = "✅" if passed else "💡"

    st.markdown(
        f"""
        <div class="g-card" style="text-align:center;border-color:{banner_color};background:rgba(88,204,2,0.08);">
            <div style="font-size:2.5rem;">{icon}</div>
            <div style="font-size:1.5rem;font-weight:900;color:{banner_color};">{feedback.get('headline', '')}</div>
            <div style="font-weight:800;margin-top:0.25rem;">{feedback.get('grade_label', '')}</div>
            <div style="color:{COLORS['text_muted']};margin-top:0.35rem;">{feedback.get('coach_message', '')}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if feedback.get("points_hit"):
        st.markdown("#### ✅ You got these right")
        for point in feedback["points_hit"]:
            st.markdown(
                f'<div class="g-feedback-section" style="border-color:{COLORS["green"]};">✓ {point}</div>',
                unsafe_allow_html=True,
            )

    if feedback.get("points_missed"):
        st.markdown("#### 📌 Key points to include")
        for point in feedback["points_missed"]:
            st.markdown(
                f'<div class="g-feedback-section" style="border-color:{COLORS["orange"]};">○ {point}</div>',
                unsafe_allow_html=True,
            )

    render_coach_message("Here's a strong model answer for this scenario:", avatar)
    st.markdown(
        f"""
        <div class="g-card" style="border-color:{COLORS['blue']};">
            {feedback.get('model_answer', '')}
        </div>
        """,
        unsafe_allow_html=True,
    )

    wc = feedback.get("word_count", 0)
    mw = feedback.get("min_words", 20)
    st.caption(f"Your answer: {wc} words · Target: ~{mw}+ words for this level")


def render_feedback_panel(feedback: dict) -> None:
    render_duolingo_result(feedback)


def render_header_stats() -> None:
    render_stat_chips(
        st.session_state.get("streak", 0),
        st.session_state.get("xp", 0),
        st.session_state.get("hearts", 5),
    )
