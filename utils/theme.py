"""Global design system and reusable UI helpers."""

from __future__ import annotations

import streamlit as st

COLORS = {
    "green": "#58CC02",
    "green_dark": "#46A302",
    "blue": "#1CB0F6",
    "blue_dark": "#1899D6",
    "orange": "#FF9600",
    "orange_dark": "#E68600",
    "bg_light": "#F7F9FC",
    "bg_dark": "#121826",
    "card_dark": "#1A2234",
    "card_dark_border": "#2A3448",
    "text_primary": "#1F2937",
    "text_secondary": "#6B7280",
    "text_light": "#F9FAFB",
    "text_muted": "#9CA3AF",
    "purple": "#CE82FF",
    "red": "#FF4B4B",
    "gold": "#FFC800",
}


def is_dark_mode() -> bool:
    return st.session_state.get("theme", "dark") == "dark"


def inject_global_css() -> None:
    dark = is_dark_mode()
    bg = COLORS["bg_dark"] if dark else COLORS["bg_light"]
    text = COLORS["text_light"] if dark else COLORS["text_primary"]
    subtext = COLORS["text_muted"] if dark else COLORS["text_secondary"]
    card_bg = COLORS["card_dark"] if dark else "#FFFFFF"
    card_border = COLORS["card_dark_border"] if dark else "#E5E7EB"

    st.markdown(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&display=swap');

        html, body, [class*="css"] {{
            font-family: 'Nunito', sans-serif !important;
        }}

        .stApp {{
            background: {bg};
            color: {text};
        }}

        #MainMenu, footer, header {{
            visibility: hidden;
        }}

        .block-container {{
            padding-top: 1.5rem;
            max-width: 920px;
        }}

        [data-testid="stSidebar"] {{
            background: {COLORS["card_dark"] if dark else "#FFFFFF"};
            border-right: 1px solid {card_border};
        }}

        [data-testid="stSidebar"] .stMarkdown p,
        [data-testid="stSidebar"] label {{
            color: {text} !important;
        }}

        div[data-testid="stMetric"] {{
            background: {card_bg};
            border: 1px solid {card_border};
            border-radius: 16px;
            padding: 12px 16px;
            box-shadow: 0 4px 14px rgba(0,0,0,0.08);
        }}

        .stButton > button {{
            border-radius: 16px !important;
            font-weight: 800 !important;
            letter-spacing: 0.03em;
            border: none !important;
            padding: 0.65rem 1.25rem !important;
            transition: transform 0.15s ease, box-shadow 0.15s ease;
        }}

        .stButton > button:hover {{
            transform: translateY(-1px);
        }}

        .stTextInput input, .stTextArea textarea, .stSelectbox div[data-baseweb="select"] {{
            border-radius: 14px !important;
        }}

        .gallopi-logo {{
            font-size: 2rem;
            font-weight: 900;
            color: {COLORS["green"]};
            letter-spacing: -0.02em;
            margin-bottom: 0.25rem;
        }}

        .gallopi-subtitle {{
            color: {subtext};
            font-size: 0.95rem;
            margin-bottom: 1rem;
        }}

        .g-card {{
            background: {card_bg};
            border: 2px solid {card_border};
            border-radius: 20px;
            padding: 1.25rem 1.5rem;
            margin-bottom: 1rem;
            box-shadow: 0 8px 24px rgba(0,0,0,0.12);
        }}

        .g-card-green {{
            background: linear-gradient(135deg, {COLORS["green"]}, {COLORS["green_dark"]});
            border: none;
            color: white;
        }}

        .g-card-blue {{
            background: linear-gradient(135deg, {COLORS["blue"]}, {COLORS["blue_dark"]});
            border: none;
            color: white;
        }}

        .g-pill {{
            display: inline-block;
            padding: 0.35rem 0.85rem;
            border-radius: 999px;
            font-size: 0.75rem;
            font-weight: 800;
            letter-spacing: 0.04em;
            text-transform: uppercase;
        }}

        .g-pill-purple {{ background: {COLORS["purple"]}; color: #1F2937; }}
        .g-pill-orange {{ background: {COLORS["orange"]}; color: #1F2937; }}
        .g-pill-blue {{ background: {COLORS["blue"]}; color: white; }}
        .g-pill-green {{ background: {COLORS["green"]}; color: #1F2937; }}

        .g-progress-track {{
            width: 100%;
            height: 14px;
            background: {card_border};
            border-radius: 999px;
            overflow: hidden;
        }}

        .g-progress-fill {{
            height: 100%;
            border-radius: 999px;
            background: linear-gradient(90deg, {COLORS["green"]}, {COLORS["gold"]});
            transition: width 0.4s ease;
        }}

        .g-stat-chip {{
            display: inline-flex;
            align-items: center;
            gap: 0.35rem;
            background: {card_bg};
            border: 2px solid {card_border};
            border-radius: 999px;
            padding: 0.4rem 0.85rem;
            font-weight: 800;
            font-size: 0.9rem;
            margin-right: 0.5rem;
        }}

        .g-speech-bubble {{
            background: {card_bg};
            border: 2px solid {card_border};
            border-radius: 18px;
            padding: 1rem 1.25rem;
            position: relative;
            margin-left: 0.5rem;
        }}

        .g-path-node {{
            width: 72px;
            height: 72px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.6rem;
            font-weight: 900;
            margin: 0 auto;
            border: 4px solid transparent;
            box-shadow: 0 6px 0 rgba(0,0,0,0.15);
        }}

        .g-path-node-active {{
            background: {COLORS["green"]};
            color: white;
            border-color: {COLORS["gold"]};
            animation: pulse 2s infinite;
        }}

        .g-path-node-done {{
            background: {COLORS["blue"]};
            color: white;
        }}

        .g-path-node-locked {{
            background: {card_border};
            color: {subtext};
            opacity: 0.7;
        }}

        .g-path-node-milestone {{
            background: {COLORS["orange"]};
            color: white;
        }}

        @keyframes pulse {{
            0%, 100% {{ transform: scale(1); }}
            50% {{ transform: scale(1.04); }}
        }}

        .g-lesson-complete {{
            text-align: center;
            animation: popIn 0.5s ease;
        }}

        @keyframes popIn {{
            from {{ opacity: 0; transform: scale(0.92); }}
            to {{ opacity: 1; transform: scale(1); }}
        }}

        .g-score-ring {{
            width: 110px;
            height: 110px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 2rem;
            font-weight: 900;
            margin: 0 auto;
            border: 6px solid {COLORS["green"]};
            background: {card_bg};
        }}

        .g-feedback-section {{
            background: {card_bg};
            border-left: 4px solid {COLORS["blue"]};
            border-radius: 12px;
            padding: 0.85rem 1rem;
            margin-bottom: 0.75rem;
        }}

        .g-avatar-btn {{
            font-size: 2rem;
            text-align: center;
            padding: 0.75rem;
            border-radius: 16px;
            border: 3px solid {card_border};
            cursor: pointer;
            transition: all 0.15s ease;
        }}

        .g-avatar-selected {{
            border-color: {COLORS["green"]} !important;
            background: rgba(88, 204, 2, 0.15);
            transform: scale(1.05);
        }}

        .g-top-bar {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 1.25rem;
            flex-wrap: wrap;
            gap: 0.5rem;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_logo(subtitle: str = "") -> None:
    st.markdown('<div class="gallopi-logo">gallopi</div>', unsafe_allow_html=True)
    if subtitle:
        st.markdown(f'<div class="gallopi-subtitle">{subtitle}</div>', unsafe_allow_html=True)


def render_pill(label: str, variant: str = "green") -> None:
    st.markdown(f'<span class="g-pill g-pill-{variant}">{label}</span>', unsafe_allow_html=True)


def render_progress_bar(progress: float, label: str = "") -> None:
    pct = max(0, min(100, progress))
    label_html = f'<div style="margin-bottom:6px;font-weight:700;">{label}</div>' if label else ""
    st.markdown(
        f"""
        {label_html}
        <div class="g-progress-track">
            <div class="g-progress-fill" style="width:{pct}%;"></div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_stat_chips(streak: int, xp: int, hearts: int = 5) -> None:
    st.markdown(
        f"""
        <div class="g-top-bar">
            <div>
                <span class="g-stat-chip">🔥 {streak}</span>
                <span class="g-stat-chip">⚡ {xp} XP</span>
                <span class="g-stat-chip">❤️ {hearts}</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_card(content: str, variant: str = "") -> None:
    cls = f"g-card g-card-{variant}" if variant else "g-card"
    st.markdown(f'<div class="{cls}">{content}</div>', unsafe_allow_html=True)


def primary_button_label(text: str) -> str:
    return text.upper()


def score_color(score: int) -> str:
    if score >= 80:
        return COLORS["green"]
    if score >= 60:
        return COLORS["blue"]
    if score >= 40:
        return COLORS["orange"]
    return COLORS["red"]
