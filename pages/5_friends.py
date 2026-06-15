"""Friends — social motivation and comparisons."""

import streamlit as st

from utils.app_shell import gate_onboarding, setup_page
from utils.components import render_header_stats
from utils.friends import add_friend_by_name, get_friends_leaderboard, get_friends_profiles, remove_friend
from utils.theme import COLORS

setup_page("Friends", "Learn together, grow faster", wide=True)
gate_onboarding()
render_header_stats()

st.markdown("### 🤝 Add a friend")
with st.form("add_friend"):
    friend_name = st.text_input("Friend's display name", placeholder="Alex Rivera")
    submitted = st.form_submit_button("ADD FRIEND", type="primary", use_container_width=True)
    if submitted:
        ok, msg = add_friend_by_name(friend_name)
        if ok:
            st.success(msg)
        else:
            st.warning(msg)

st.markdown("### Friends leaderboard")
for i, row in enumerate(get_friends_leaderboard(), start=1):
    tag = " (You)" if row.get("is_me") else ""
    st.markdown(
        f"""
        <div class="g-card" style="{'border-color:' + COLORS['blue'] + ';' if row.get('is_me') else ''}">
            <div style="display:flex;justify-content:space-between;align-items:center;">
                <div style="display:flex;align-items:center;gap:0.75rem;">
                    <span style="font-weight:900;">#{i}</span>
                    <span style="font-size:1.5rem;">{row['avatar']}</span>
                    <strong>{row['name']}{tag}</strong>
                </div>
                <div style="text-align:right;">
                    <div style="font-weight:900;color:{COLORS['green']};">⚡ {row['xp']}</div>
                    <div style="font-size:0.85rem;">🔥 {row['streak']}</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("### Your friends")
profiles = get_friends_profiles()
if not profiles:
    st.caption("No friends yet. Add Alex Rivera, Sam Chen, or Jordan Lee to get started!")
else:
    for p in profiles:
        c1, c2 = st.columns([4, 1])
        with c1:
            st.markdown(
                f"{p.get('avatar', '🦊')} **{p.get('name', '?')}** — "
                f"⚡ {p.get('xp', 0)} XP · 🔥 {p.get('streak', 0)} streak"
            )
        with c2:
            if st.button("Remove", key=f"rm_{p['user_id']}"):
                remove_friend(p["user_id"])
                st.rerun()
