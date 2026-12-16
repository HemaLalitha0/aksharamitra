"""
AksharaMitra (అక్షరమిత్ర) – Concept 1: Playful Learning Universe Design System
Exact Approved Palette Tokens:
  - Berry Blue:    #0099e5 (Primary)
  - Bright Blue:   #00a8e8 (Secondary)
  - Cinder Yellow: #ffd43b (Highlight / Star)
  - Coral:         #ff6b6b (Warm Accent)
  - Mint:          #20c997 (Success / Playful Mint)
  - White:         #ffffff (Surface / Card)
  - Sky Canvas:    #e0f7ff -> #f8fdff -> #fefce8
"""

import html as _html
from typing import Dict
import streamlit as st

TOKENS = {
    "primary": "#0099e5",
    "secondary": "#00a8e8",
    "yellow": "#ffd43b",
    "coral": "#ff6b6b",
    "mint": "#20c997",
    "surface": "#ffffff",
    "bg_canvas": "linear-gradient(180deg, #e0f7ff 0%, #f8fdff 55%, #fefce8 100%)",
    "hero_grad": "linear-gradient(135deg, #0099e5 0%, #00a8e8 55%, #20c997 100%)",
    "text_dark": "#0f172a",
    "text_muted": "#475569",
    "success": "#20c997",
    "error": "#ff6b6b",
}


def get_module_svg_badge(kind: str) -> str:
    """Return an original crisp inline SVG educational badge in Concept 1 colors."""
    badges = {
        "alphabet": '<svg viewBox="0 0 64 64" width="52" height="52"><rect width="64" height="64" rx="18" fill="#e0f2fe"/><text x="32" y="42" font-size="28" font-weight="800" fill="#0099e5" text-anchor="middle" font-family="Fredoka,sans-serif">అA</text></svg>',
        "phonics": '<svg viewBox="0 0 64 64" width="52" height="52"><rect width="64" height="64" rx="18" fill="#ffe4e6"/><path d="M18 38 V26 H28 L40 16 V48 L28 38 Z" fill="#ff6b6b"/><path d="M46 24 Q52 32 46 40" stroke="#0099e5" stroke-width="4" fill="none" stroke-linecap="round"/></svg>',
        "stories": '<svg viewBox="0 0 64 64" width="52" height="52"><rect width="64" height="64" rx="18" fill="#fef9c3"/><path d="M12 18 Q32 24 32 48 Q32 24 52 18 V46 Q32 52 32 52 Q32 52 12 46 Z" fill="#0099e5"/><circle cx="44" cy="18" r="6" fill="#ffd43b"/></svg>',
        "music": '<svg viewBox="0 0 64 64" width="52" height="52"><rect width="64" height="64" rx="18" fill="#fef3c7"/><circle cx="24" cy="44" r="7" fill="#ff6b6b"/><circle cx="44" cy="40" r="7" fill="#0099e5"/><path d="M29 44 V18 L49 14 V40" stroke="#0f172a" stroke-width="4" fill="none"/></svg>',
        "games": '<svg viewBox="0 0 64 64" width="52" height="52"><rect width="64" height="64" rx="18" fill="#d1fae5"/><rect x="14" y="22" width="36" height="22" rx="10" fill="#20c997"/><circle cx="24" cy="33" r="4" fill="#ffd43b"/><circle cx="40" cy="30" r="3" fill="#ff6b6b"/><circle cx="44" cy="36" r="3" fill="#ffffff"/></svg>',
        "reading": '<svg viewBox="0 0 64 64" width="52" height="52"><rect width="64" height="64" rx="18" fill="#e0f7ff"/><rect x="25" y="12" width="14" height="24" rx="7" fill="#ff6b6b"/><path d="M18 30 A14 14 0 0 0 46 30" stroke="#0099e5" stroke-width="4" fill="none"/><line x1="32" y1="44" x2="32" y2="52" stroke="#0099e5" stroke-width="4"/></svg>',
        "library": '<svg viewBox="0 0 64 64" width="52" height="52"><rect width="64" height="64" rx="18" fill="#dbeafe"/><rect x="14" y="16" width="10" height="32" rx="3" fill="#0099e5"/><rect x="27" y="12" width="10" height="36" rx="3" fill="#20c997"/><rect x="40" y="18" width="10" height="30" rx="3" fill="#ff6b6b"/></svg>',
    }
    return badges.get(kind, badges["reading"])


GROUP_A_CLASSES = {"Pre-Primary", "Nursery", "LKG", "UKG", "Class 1", "Class 2"}
GROUP_B_CLASSES = {"Class 3", "Class 4", "Class 5"}
GROUP_C_CLASSES = {"Class 6", "Class 7", "Class 8"}
GROUP_D_CLASSES = {"Class 9", "Class 10"}


def get_age_group(class_level: str) -> str:
    """Return one of the 4 approved AksharaMitra age-group experience bands."""
    cls = (class_level or "Class 4").strip()
    if cls in GROUP_A_CLASSES:
        return "group_a_early"
    if cls in GROUP_B_CLASSES:
        return "group_b_primary"
    if cls in GROUP_C_CLASSES:
        return "group_c_middle"
    if cls in GROUP_D_CLASSES:
        return "group_d_senior"
    return "group_b_primary"


def get_age_theme_tokens(class_level: str) -> Dict[str, str]:
    """Return WCAG-AA-aligned visual tokens for each of the 4 approved class bands."""
    band = get_age_group(class_level)
    if band == "group_a_early":
        return {
            "band": band,
            "band_label": "Early Readers Studio",
            "canvas": "linear-gradient(180deg, #fff7ed 0%, #f0f9ff 52%, #fefce8 100%)",
            "header_grad": "linear-gradient(135deg, #0284c7 0%, #0ea5e9 55%, #10b981 100%)",
            "hero_grad": "linear-gradient(135deg, #7c3aed 0%, #6366f1 52%, #14b8a6 100%)",
            "hero_shadow": "0 12px 28px rgba(124, 58, 237, 0.22)",
            "border_bottom": "4px solid #facc15",
            "badge_bg": "#fef08a",
            "badge_fg": "#0f172a",
            "sub_fg": "#f5f3ff",
            "radius": "24px",
            "card_border": "#ddd6fe",
            "accent": "#7c3aed",
            "pill_bg": "#ede9fe",
            "pill_fg": "#4c1d95",
            "btn_min_h": "48px",
            "heading_font": "'Fredoka', 'Noto Sans Telugu', 'Plus Jakarta Sans', sans-serif",
        }
    if band == "group_b_primary":
        return {
            "band": band,
            "band_label": "Primary Reading Universe",
            "canvas": "linear-gradient(180deg, #f0f9ff 0%, #ffffff 50%, #ecfdf5 100%)",
            "header_grad": "linear-gradient(135deg, #0369a1 0%, #0099e5 55%, #0d9488 100%)",
            "hero_grad": "linear-gradient(135deg, #0284c7 0%, #0ea5e9 55%, #0d9488 100%)",
            "hero_shadow": "0 10px 24px rgba(2, 132, 199, 0.20)",
            "border_bottom": "4px solid #fbbf24",
            "badge_bg": "#fef3c7",
            "badge_fg": "#0f172a",
            "sub_fg": "#e0f2fe",
            "radius": "18px",
            "card_border": "#bae6fd",
            "accent": "#0284c7",
            "pill_bg": "#e0f2fe",
            "pill_fg": "#0c4a6e",
            "btn_min_h": "44px",
            "heading_font": "'Fredoka', 'Noto Sans Telugu', 'Plus Jakarta Sans', sans-serif",
        }
    if band == "group_c_middle":
        return {
            "band": band,
            "band_label": "Middle School Reading Academy",
            "canvas": "linear-gradient(180deg, #f8fafc 0%, #eef2ff 55%, #f8fafc 100%)",
            "header_grad": "linear-gradient(135deg, #1e3a8a 0%, #312e81 60%, #0e7490 100%)",
            "hero_grad": "linear-gradient(135deg, #1e3a8a 0%, #3730a3 55%, #0891b2 100%)",
            "hero_shadow": "0 8px 20px rgba(30, 58, 138, 0.18)",
            "border_bottom": "3px solid #38bdf8",
            "badge_bg": "#e0f2fe",
            "badge_fg": "#0f172a",
            "sub_fg": "#e2e8f0",
            "radius": "14px",
            "card_border": "#cbd5e1",
            "accent": "#1e3a8a",
            "pill_bg": "#e0e7ff",
            "pill_fg": "#1e1b4b",
            "btn_min_h": "42px",
            "heading_font": "'Plus Jakarta Sans', 'Noto Sans Telugu', sans-serif",
        }
    # group_d_senior (Classes 9-10)
    return {
        "band": band,
        "band_label": "Senior Academic Reading Studio",
        "canvas": "linear-gradient(180deg, #f8fafc 0%, #f1f5f9 100%)",
        "header_grad": "linear-gradient(135deg, #0f172a 0%, #1e293b 65%, #065f46 100%)",
        "hero_grad": "linear-gradient(135deg, #0f172a 0%, #1e293b 60%, #047857 100%)",
        "hero_shadow": "0 6px 18px rgba(15, 23, 42, 0.16)",
        "border_bottom": "3px solid #10b981",
        "badge_bg": "#d1fae5",
        "badge_fg": "#064e3b",
        "sub_fg": "#cbd5e1",
        "radius": "10px",
        "card_border": "#cbd5e1",
        "accent": "#0f172a",
        "pill_bg": "#e2e8f0",
        "pill_fg": "#0f172a",
        "btn_min_h": "42px",
        "heading_font": "'Plus Jakarta Sans', 'Noto Sans Telugu', sans-serif",
    }


def is_young_class(class_level: str) -> bool:
    """True for Pre-Primary through Class 5 (Groups A & B), False for Class 6–10 (Groups C & D)."""
    return get_age_group(class_level) in ("group_a_early", "group_b_primary")


def inject_age_adaptive_theme(class_level: str) -> None:
    """Apply 4-band age-adaptive theme with WCAG AA contrast and mobile/tablet/desktop responsiveness."""
    t = get_age_theme_tokens(class_level)
    left_accent = f"border-left: 4px solid {t['accent']};" if t["band"] in ("group_c_middle", "group_d_senior") else ""
    st.markdown(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Noto+Sans+Telugu:wght@400;600;700;800&family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap');
        html, body, .stApp, .stMarkdown, p, div, span, button, input, select {{
            font-family: 'Plus Jakarta Sans', 'Noto Sans Telugu', sans-serif;
            color: #0f172a;
        }}
        h1, h2, h3, h4 {{
            font-family: {t['heading_font']};
        }}
        .stApp {{
            background: {t['canvas']} !important;
            overflow-x: hidden;
        }}
        div[data-testid="stVerticalBlockBorderWrapper"] {{
            border-radius: {t['radius']} !important;
        }}
        .stButton > button {{
            min-height: {t['btn_min_h']};
            border-radius: {t['radius']};
            font-weight: 700;
        }}
        .ak-ref-topic-card {{
            background: #ffffff;
            border: 1.5px solid {t['card_border']};
            {left_accent}
            border-radius: {t['radius']};
            padding: 14px 16px;
            margin-bottom: 10px;
            box-shadow: 0 4px 16px rgba(15, 23, 42, 0.06);
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 12px;
            flex-wrap: wrap;
        }}
        .ak-ref-pill {{
            display: inline-block;
            background: {t['pill_bg']};
            color: {t['pill_fg']};
            padding: 3px 10px;
            border-radius: 999px;
            font-size: 0.76rem;
            font-weight: 800;
        }}
        @media (max-width: 768px) {{
            .block-container {{
                padding-left: 0.9rem !important;
                padding-right: 0.9rem !important;
                padding-top: 1rem !important;
            }}
            h1 {{ font-size: 1.55rem !important; }}
            h2 {{ font-size: 1.28rem !important; }}
        }}
        @media (max-width: 480px) {{
            .block-container {{
                padding-left: 0.65rem !important;
                padding-right: 0.65rem !important;
            }}
            .ak-ref-topic-card {{
                padding: 12px;
            }}
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_module_hero(title: str, subtitle: str, badge_text: str = "AKSHARAMITRA LEARNING UNIVERSE", icon: str = "✨") -> None:
    """Render a 4-band age-adaptive hero banner with WCAG AA contrast and dynamic class badge."""
    active_cls = str(st.session_state.get("selected_grade") or "Class 4")
    t = get_age_theme_tokens(active_cls)
    clean_badge = (badge_text or t["band_label"]).replace("CONCEPT 2 ACADEMY • ", "").strip()

    st.markdown(
        f"""
        <div style="background: {t['hero_grad']}; color: #ffffff; border-radius: {t['radius']}; padding: 20px 24px; margin-bottom: 18px; box-shadow: {t['hero_shadow']}; border-bottom: {t['border_bottom']};">
            <span style="background: {t['badge_bg']}; color: {t['badge_fg']}; padding: 4px 12px; border-radius: 999px; font-size: 0.76rem; font-weight: 800; letter-spacing: 0.04em; display: inline-block;">
                {icon} {_html.escape(clean_badge)} &bull; {_html.escape(active_cls)}
            </span>
            <h2 style="margin: 10px 0 4px 0; font-size: 1.5rem; color: #ffffff; font-family: {t['heading_font']};">
                {_html.escape(title)}
            </h2>
            <p style="margin: 0; color: {t['sub_fg']}; font-size: 0.94rem; line-height: 1.45;">
                {_html.escape(subtitle)}
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_branded_empty_state(title: str, message: str, button_label: str = "", target_screen: str = "", key: str = "empty_cta") -> None:
    """Render a friendly illustrated Concept 1 empty state with optional action button."""
    st.markdown(
        f"""
        <div style="background:#ffffff; border:2.5px dashed #00a8e8; border-radius:22px; padding:24px; text-align:center; margin:12px 0; box-shadow:0 6px 18px rgba(0, 153, 229, 0.10);">
            <div style="font-size:2.4rem; margin-bottom:6px;">🤖🌟</div>
            <h3 style="margin:0 0 6px 0; color:#0099e5;">{_html.escape(title)}</h3>
            <p style="margin:0; color:#475569; font-size:0.95rem;">{_html.escape(message)}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if button_label and target_screen:
        if st.button(button_label, key=key, type="primary"):
            st.session_state["active_screen"] = target_screen
            st.rerun()


def get_concept_card_palette(concept: str, young: bool = True) -> Dict[str, str]:
    """Return colorful homepage-inspired card colors for <= Class 5, or clean slate palette for > Class 5."""
    if not young:
        return {
            "bg": "#ffffff",
            "border": "#cbd5e1",
            "accent": "#1e3a8a",
            "pill_bg": "#e2e8f0",
            "pill_fg": "#0f172a",
        }
    palettes = {
        "Lessons (పాఠాలు)": {"bg": "linear-gradient(135deg,#fffbeb 0%,#fef3c7 100%)", "border": "#fcd34d", "accent": "#d97706", "pill_bg": "#fde68a", "pill_fg": "#78350f"},
        "Poems & Rhymes (గేయాలు)": {"bg": "linear-gradient(135deg,#fdf2f8 0%,#fce7f3 100%)", "border": "#f9a8d4", "accent": "#db2777", "pill_bg": "#fbcfe8", "pill_fg": "#831843"},
        "Telugu Padyalu (తెలుగు పద్యాలు)": {"bg": "linear-gradient(135deg,#fff7ed 0%,#ffedd5 100%)", "border": "#fdba74", "accent": "#ea580c", "pill_bg": "#fed7aa", "pill_fg": "#7c2d12"},
        "Moral Stories (నీతి కథలు)": {"bg": "linear-gradient(135deg,#f0fdf4 0%,#dcfce7 100%)", "border": "#86efac", "accent": "#16a34a", "pill_bg": "#bbf7d0", "pill_fg": "#14532d"},
        "Word Difficulty Levels (పద స్థాయిలు)": {"bg": "linear-gradient(135deg,#f5f3ff 0%,#ede9fe 100%)", "border": "#c4b5fd", "accent": "#7c3aed", "pill_bg": "#ddd6fe", "pill_fg": "#4c1d95"},
        "Science & Nature (విజ్ఞానం & ప్రకృతి)": {"bg": "linear-gradient(135deg,#f0f9ff 0%,#e0f2fe 100%)", "border": "#7dd3fc", "accent": "#0284c7", "pill_bg": "#bae6fd", "pill_fg": "#0c4a6e"},
    }
    return palettes.get(concept, palettes["Lessons (పాఠాలు)"])


def get_topic_illustration_svg(title: str, concept: str = "", size: int = 64) -> str:
    """Return a crisp, colorful inline SVG illustration matched to the topic's subject & concept."""
    hay = f"{title} {concept}".lower()
    if any(k in hay for k in ("solar", "planet", "space", "isro", "rocket", "star", "moon", "sun", "సూర్య", "చంద్ర", "గ్రహ", "అంతరిక్ష", "నక్షత్ర")):
        return f'<svg viewBox="0 0 64 64" width="{size}" height="{size}"><rect width="64" height="64" rx="18" fill="#1e1b4b"/><circle cx="32" cy="32" r="14" fill="#fbbf24"/><ellipse cx="32" cy="32" rx="26" ry="9" fill="none" stroke="#38bdf8" stroke-width="2.5" transform="rotate(-20 32 32)"/><circle cx="50" cy="20" r="4" fill="#34d399"/><circle cx="14" cy="14" r="2" fill="#ffffff"/><circle cx="52" cy="48" r="2" fill="#fde047"/></svg>'
    if any(k in hay for k in ("water", "rain", "river", "stream", "boat", "monsoon", "నీటి", "వాన", "నది", "వర్ష", "జల", "పడవ")):
        return f'<svg viewBox="0 0 64 64" width="{size}" height="{size}"><rect width="64" height="64" rx="18" fill="#e0f2fe"/><path d="M18 28 A10 10 0 0 1 36 22 A8 8 0 0 1 48 30 H18 Z" fill="#60a5fa"/><path d="M22 38 L19 46 M32 38 L29 46 M42 38 L39 46" stroke="#0284c7" stroke-width="3" stroke-linecap="round"/><path d="M10 52 Q22 47 32 52 T54 52" fill="none" stroke="#0ea5e9" stroke-width="3"/></svg>'
    if any(k in hay for k in ("crow", "lion", "mouse", "hare", "tortoise", "dog", "fox", "ant", "dove", "monkey", "animal", "bee", "butterfly", "koel", "సింహం", "కాకి", "కుందేలు", "జంతు", "తేనెటీగ", "సీతాకోక", "కోయిల")):
        return f'<svg viewBox="0 0 64 64" width="{size}" height="{size}"><rect width="64" height="64" rx="18" fill="#dcfce7"/><circle cx="32" cy="34" r="16" fill="#f59e0b"/><circle cx="20" cy="20" r="6" fill="#d97706"/><circle cx="44" cy="20" r="6" fill="#d97706"/><circle cx="26" cy="32" r="2.8" fill="#0f172a"/><circle cx="38" cy="32" r="2.8" fill="#0f172a"/><ellipse cx="32" cy="38" rx="4" ry="3" fill="#78350f"/></svg>'
    if any(k in hay for k in ("plant", "tree", "leaf", "forest", "seed", "green", "rainbow", "season", "nature", "మొక్క", "చెట్టు", "ఆకు", "అటవీ", "ప్రకృతి", "ఇంద్రధనుస్సు")):
        return f'<svg viewBox="0 0 64 64" width="{size}" height="{size}"><rect width="64" height="64" rx="18" fill="#ecfdf5"/><rect x="29" y="34" width="6" height="18" rx="2" fill="#92400e"/><circle cx="32" cy="26" r="14" fill="#22c55e"/><circle cx="22" cy="30" r="9" fill="#16a34a"/><circle cx="42" cy="30" r="9" fill="#4ade80"/></svg>'
    if any(k in hay for k in ("padyalu", "vemana", "sumathi", "potana", "bhaskara", "పద్య", "వేమన", "సుమతీ", "శతక", "పోతన")):
        return f'<svg viewBox="0 0 64 64" width="{size}" height="{size}"><rect width="64" height="64" rx="18" fill="#ffedd5"/><ellipse cx="32" cy="44" rx="18" ry="8" fill="#ea580c"/><path d="M32 14 Q40 24 32 34 Q24 24 32 14 Z" fill="#facc15"/><circle cx="32" cy="26" r="3" fill="#ef4444"/></svg>'
    if any(k in hay for k in ("poem", "rhyme", "song", "melody", "music", "గేయ", "పాట", "గీతం", "రాగం")):
        return f'<svg viewBox="0 0 64 64" width="{size}" height="{size}"><rect width="64" height="64" rx="18" fill="#fce7f3"/><circle cx="23" cy="44" r="7" fill="#ec4899"/><circle cx="43" cy="40" r="7" fill="#8b5cf6"/><path d="M28 44 V18 L48 14 V40" stroke="#db2777" stroke-width="4" fill="none" stroke-linecap="round"/></svg>'
    if any(k in hay for k in ("word", "letter", "phonics", "sight", "vowel", "grammar", "పద", "అక్షర", "స్థాయి")):
        return f'<svg viewBox="0 0 64 64" width="{size}" height="{size}"><rect width="64" height="64" rx="18" fill="#ede9fe"/><rect x="10" y="14" width="22" height="22" rx="6" fill="#7c3aed"/><rect x="32" y="28" width="22" height="22" rx="6" fill="#14b8a6"/><text x="21" y="30" font-size="14" font-weight="800" fill="#ffffff" text-anchor="middle">అ</text><text x="43" y="44" font-size="14" font-weight="800" fill="#ffffff" text-anchor="middle">A</text></svg>'
    return f'<svg viewBox="0 0 64 64" width="{size}" height="{size}"><rect width="64" height="64" rx="18" fill="#fef3c7"/><path d="M12 18 Q32 24 32 48 Q32 24 52 18 V46 Q32 52 32 52 Q32 52 12 46 Z" fill="#0ea5e9"/><circle cx="46" cy="18" r="6" fill="#f59e0b"/></svg>'
