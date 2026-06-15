"""Leaderboard — global rankings."""

import streamlit as st

from utils.app_shell import gate_onboarding, setup_page
from utils.components import render_header_stats
from utils.progression import BADGE_DEFINITIONS, get_leaderboard
from utils.theme import COLORS

setup_page("Leaderboard", "Compete with learners worldwide", wide=True)
gate_onboarding()
render_header_stats()

st.markdown("### 🏆 Global Leaderboard")
rows = get_leaderboard(25)
my_id = st.session_state.get("user_id")
my_name = st.session_state.get("name", "")

for row in rows:
    is_me = row.get("user_id") == my_id or row.get("name") == my_name
    highlight = f"border-color:{COLORS['green']};background:rgba(88,204,2,0.08);" if is_me else ""
    medal = "🥇" if row["rank"] == 1 else "🥈" if row["rank"] == 2 else "🥉" if row["rank"] == 3 else f"#{row['rank']}"
    badge_icons = " ".join(
        BADGE_DEFINITIONS[b]["icon"] for b in row.get("badges", [])[:3] if b in BADGE_DEFINITIONS
    )
    st.markdown(
        f"""
        <div class="g-card" style="display:flex;align-items:center;justify-content:space-between;{highlight}">
            <div style="display:flex;align-items:center;gap:1rem;">
                <div style="font-weight:900;font-size:1.2rem;min-width:3rem;">{medal}</div>
                <div style="font-size:1.75rem;">{row['avatar']}</div>
                <div>
                    <div style="font-weight:800;">{row['name']}{' (You)' if is_me else ''}</div>
                    <div style="font-size:0.8rem;color:{COLORS['text_muted']};">{badge_icons}</div>
                </div>
            </div>
            <div style="text-align:right;">
                <div style="font-weight:900;color:{COLORS['green']};">⚡ {row['xp']} XP</div>
                <div style="font-size:0.85rem;">🔥 {row['streak']} day streak</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("---")
st.info("Complete practices to climb the board. Streaks break ties when XP is equal.")
