"""
AksharaMitra (అక్షరమిత్ర) – Unified 4-Band Age-Adaptive Design System & CSS Motion Engine
Centralizes all visual tokens (--ak-* CSS variables), Telugu/English reading typography,
calm reading canvases (mode-read), responsive breakpoints, and compositor-only micro-interactions
with mandatory prefers-reduced-motion accessibility support.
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
    """Return an original crisp inline SVG educational badge for AksharaMitra modules."""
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
    """Return WCAG-AA-aligned visual, typography, and motion tokens for each of the 4 approved class bands."""
    band = get_age_group(class_level)
    if band == "group_a_early":
        return {
            "band": band,
            "band_label": "Early Readers Studio",
            "canvas": "linear-gradient(180deg, #fffaf0 0%, #f0f9ff 52%, #fefce8 100%)",
            "paper": "#fffdf7",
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
            "btn_min_h": "50px",
            "te_size": "1.52rem",
            "te_lh": "1.85",
            "ease": "cubic-bezier(0.34, 1.56, 0.64, 1)",
            "dur_card": "340ms",
            "enter_anim": "akSpringPop",
            "hover_lift": "-4px",
            "heading_font": "'Fredoka', 'Noto Sans Telugu', 'Plus Jakarta Sans', sans-serif",
        }
    if band == "group_b_primary":
        return {
            "band": band,
            "band_label": "Primary Reading Universe",
            "canvas": "linear-gradient(180deg, #f4faff 0%, #ffffff 50%, #ecfdf5 100%)",
            "paper": "#ffffff",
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
            "btn_min_h": "46px",
            "te_size": "1.40rem",
            "te_lh": "1.80",
            "ease": "cubic-bezier(0.22, 1, 0.36, 1)",
            "dur_card": "240ms",
            "enter_anim": "akFadeUp",
            "hover_lift": "-3px",
            "heading_font": "'Fredoka', 'Noto Sans Telugu', 'Plus Jakarta Sans', sans-serif",
        }
    if band == "group_c_middle":
        return {
            "band": band,
            "band_label": "Middle School Reading Academy",
            "canvas": "linear-gradient(180deg, #f8fafc 0%, #eef2ff 55%, #f8fafc 100%)",
            "paper": "#ffffff",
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
            "btn_min_h": "44px",
            "te_size": "1.28rem",
            "te_lh": "1.76",
            "ease": "cubic-bezier(0.22, 1, 0.36, 1)",
            "dur_card": "190ms",
            "enter_anim": "akFadeUp",
            "hover_lift": "-2px",
            "heading_font": "'Plus Jakarta Sans', 'Noto Sans Telugu', sans-serif",
        }
    # group_d_senior (Classes 9-10)
    return {
        "band": band,
        "band_label": "Senior Academic Reading Studio",
        "canvas": "#f8fafc",
        "paper": "#fcfcfb",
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
        "te_size": "1.20rem",
        "te_lh": "1.74",
        "ease": "cubic-bezier(0.2, 0.8, 0.2, 1)",
        "dur_card": "160ms",
        "enter_anim": "akFadeUp",
        "hover_lift": "-2px",
        "heading_font": "'Plus Jakarta Sans', 'Noto Sans Telugu', sans-serif",
    }


def is_young_class(class_level: str) -> bool:
    """True for Pre-Primary through Class 5 (Groups A & B), False for Class 6–10 (Groups C & D)."""
    return get_age_group(class_level) in ("group_a_early", "group_b_primary")


def inject_age_adaptive_theme(class_level: str) -> None:
    """Apply centralized 4-band CSS custom properties, calm reading canvas, micro-interactions, and responsive breakpoints."""
    t = get_age_theme_tokens(class_level)
    left_accent = f"border-left: 4px solid {t['accent']};" if t["band"] in ("group_c_middle", "group_d_senior") else ""
    st.markdown(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Lobster+Two:ital,wght@0,700;1,700&family=Fredoka:wght@500;600;700&family=Noto+Sans+Telugu:wght@400;600;700;800&family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap');

        :root {{
            /* Consolidated Lingokids design.md / SKILL.md Semantic Tokens (WCAG 2.2 AA) */
            --ak-text-primary: #301c59;
            --ak-text-secondary: #341e60;
            --ak-text-tertiary: #52566c;
            --ak-text-inverse: #ffffff;
            --ak-surface-canvas: #f6f8ff;
            --ak-surface-card: #ffffff;
            --ak-surface-reading: #fffdf7;
            --ak-surface-strong: #634bf5;
            --ak-surface-tint-lilac: #f5f3ff;
            --ak-brand-amber: #fbbf24;
            --ak-brand-amber-ledge: rgb(190, 111, 0);
            --ak-brand-orange: #dd5e07;
            --ak-brand-pink-ledge: rgb(255, 89, 187);
            --ak-brand-indigo-ledge: rgb(52, 30, 96);
            --ak-brand-emerald-bg: #d1fae5;
            --ak-brand-emerald-fg: #065f46;
            --ak-semantic-success: #047857;
            --ak-semantic-warning: #92400e;
            --ak-semantic-error: #b91c1c;
            --ak-focus-ring: 3px solid #634bf5;

            /* Spacing Scale (4px Grid + Lingokids Compact Steps) */
            --ak-space-1: 4px;
            --ak-space-2: 6px;
            --ak-space-3: 8px;
            --ak-space-4: 10px;
            --ak-space-5: 12px;
            --ak-space-6: 16px;
            --ak-space-7: 20px;
            --ak-space-8: 24px;
            --ak-space-9: 32px;
            --ak-space-10: 48px;

            /* Lingokids Radii & Tactile 3D Shadows */
            --ak-radius-xs: 19px;
            --ak-radius-sm: 20px;
            --ak-radius-md: 30px;
            --ak-radius-lg: 50px;
            --ak-radius-xl: 56px;
            --ak-radius-2xl: 82px;
            --ak-shadow-tactile-pink: 0px 6px 0px 0px rgb(255, 89, 187);
            --ak-shadow-tactile-indigo: 0px 6px 0px 0px rgb(52, 30, 96);
            --ak-shadow-card: 0px 10px 24px -14px rgba(51, 31, 94, 0.12);
            --ak-shadow-tactile-amber: 0px 6px 0px 0px rgb(190, 111, 0);

            /* 4-Tier Lingokids Motion Durations */
            --ak-dur-instant: 120ms;
            --ak-dur-fast: 250ms;
            --ak-dur-normal: 300ms;
            --ak-dur-slow: 400ms;

            /* Preserved 4-Band Age-Adaptive Variables */
            --ak-paper: {t['paper']};
            --ak-ink: #301c59;
            --ak-muted: #52566c;
            --ak-accent: {t['accent']};
            --ak-radius: {t['radius']};
            --ak-border: {t['card_border']};
            --ak-pill-bg: {t['pill_bg']};
            --ak-pill-fg: {t['pill_fg']};
            --ak-btn-h: {t['btn_min_h']};
            --ak-te-size: {t['te_size']};
            --ak-te-lh: {t['te_lh']};
            --ak-ease: {t['ease']};
            --ak-dur: {t['dur_card']};
            --ak-lift: {t['hover_lift']};
        }}

        /* Global WCAG 2.2 AA Focus-Visible & Component State Rules */
        button:focus-visible, a:focus-visible, input:focus-visible, select:focus-visible, summary:focus-visible {{
            outline: var(--ak-focus-ring) !important;
            outline-offset: 2px !important;
        }}
        [aria-disabled="true"], button:disabled {{
            opacity: 0.45 !important;
            cursor: not-allowed !important;
            box-shadow: none !important;
        }}
        [aria-busy="true"] {{
            cursor: progress !important;
            opacity: 0.82 !important;
        }}
        [aria-current="page"] {{
            background: var(--ak-brand-emerald-bg) !important;
            color: var(--ak-brand-emerald-fg) !important;
        }}

        @keyframes akFadeUp {{
            from {{ opacity: 0; transform: translateY(10px); }}
            to   {{ opacity: 1; transform: translateY(0); }}
        }}
        @keyframes akSpringPop {{
            0%   {{ opacity: 0; transform: scale(0.96) translateY(10px); }}
            72%  {{ opacity: 1; transform: scale(1.01) translateY(-1px); }}
            100% {{ opacity: 1; transform: scale(1) translateY(0); }}
        }}
        @keyframes akPulseRing {{
            0%   {{ box-shadow: 0 0 0 0 rgba(2, 132, 199, 0.42); }}
            70%  {{ box-shadow: 0 0 0 10px rgba(2, 132, 199, 0); }}
            100% {{ box-shadow: 0 0 0 0 rgba(2, 132, 199, 0); }}
        }}

        html, body, .stApp, .stMarkdown, p, div, span, button, input, select {{
            font-family: 'Plus Jakarta Sans', 'Noto Sans Telugu', sans-serif;
            color: var(--ak-ink);
        }}
        h1, h2, h3, h4 {{
            font-family: {t['heading_font']};
            letter-spacing: -0.015em;
        }}
        .stApp {{
            background: {t['canvas']} !important;
            overflow-x: hidden;
        }}
        div[data-testid="stVerticalBlockBorderWrapper"] {{
            border-radius: var(--ak-radius) !important;
            transition: border-color 180ms ease, box-shadow 200ms var(--ak-ease);
        }}
        .stButton > button {{
            min-height: var(--ak-btn-h);
            border-radius: var(--ak-radius);
            font-weight: 700;
            transition: transform 140ms var(--ak-ease), box-shadow 180ms ease, filter 140ms ease !important;
        }}
        .stButton > button:hover {{
            transform: translateY(-1px);
            filter: brightness(1.03);
        }}
        .stButton > button:active {{
            transform: scale(0.97) translateY(0) !important;
        }}

        /* Reusable Semantic Surfaces */
        .ak-enter {{
            animation: {t['enter_anim']} var(--ak-dur) var(--ak-ease) both;
        }}
        .ak-delay-1 {{ animation-delay: 45ms; }}
        .ak-delay-2 {{ animation-delay: 95ms; }}
        .ak-delay-3 {{ animation-delay: 145ms; }}

        @keyframes akCardFadeUp {{
            from {{ opacity: 0; transform: translateY(10px) scale(0.99); }}
            to {{ opacity: 1; transform: translateY(0) scale(1); }}
        }}
        .ak-card {{
            background: #ffffff;
            border: 1.5px solid var(--ak-border);
            {left_accent}
            border-radius: var(--ak-radius);
            padding: 18px 20px;
            box-shadow: 0 6px 20px rgba(15, 23, 42, 0.06);
            box-sizing: border-box;
            animation: akCardFadeUp 300ms var(--ak-ease) both;
        }}
        .ak-card-interactive {{
            background: #ffffff;
            border: 1.5px solid var(--ak-border);
            {left_accent}
            border-radius: var(--ak-radius);
            padding: 16px 18px;
            box-shadow: 0 6px 20px rgba(15, 23, 42, 0.06);
            transition: transform 220ms var(--ak-ease), box-shadow 220ms var(--ak-ease), border-color 180ms ease;
            box-sizing: border-box;
            animation: akCardFadeUp 320ms var(--ak-ease) both;
        }}
        .ak-card-interactive:hover {{
            transform: perspective(900px) translateY(-4px) rotateX(1.5deg);
            box-shadow: 0 14px 30px -6px rgba(15, 23, 42, 0.14);
            border-color: var(--ak-accent);
        }}

        /* Calm Reading Column (mode-read) optimized for Telugu matras, guninthalu & ottulu */
        .ak-reading-canvas {{
            background: var(--ak-paper);
            border: 1.5px solid var(--ak-border);
            border-left: 5px solid var(--ak-accent);
            border-radius: var(--ak-radius);
            padding: 22px 26px;
            max-width: 74ch;
            color: var(--ak-ink);
            font-family: 'Noto Sans Telugu', 'Plus Jakarta Sans', sans-serif;
            font-size: var(--ak-te-size);
            line-height: var(--ak-te-lh);
            letter-spacing: 0.01em;
            overflow-wrap: break-word;
            word-break: normal;
            box-shadow: 0 4px 18px rgba(15, 23, 42, 0.05);
        }}

        .ak-kpi-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(130px, 1fr));
            gap: 10px;
        }}
        .ak-kpi-tile {{
            background: #ffffff;
            border: 1.5px solid var(--ak-border);
            border-radius: calc(var(--ak-radius) * 0.7);
            padding: 12px 14px;
            text-align: center;
        }}

        .ak-ref-topic-card {{
            background: #ffffff;
            border: 1.5px solid var(--ak-border);
            {left_accent}
            border-radius: var(--ak-radius);
            padding: 14px 16px;
            margin-bottom: 10px;
            box-shadow: 0 4px 16px rgba(15, 23, 42, 0.06);
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 12px;
            flex-wrap: wrap;
            transition: transform 200ms var(--ak-ease), box-shadow 200ms var(--ak-ease), border-color 180ms ease;
        }}
        .ak-ref-topic-card:hover {{
            transform: translateY(var(--ak-lift));
            box-shadow: 0 10px 24px -6px rgba(15, 23, 42, 0.12);
            border-color: var(--ak-accent);
        }}
        .ak-ref-pill {{
            display: inline-block;
            background: var(--ak-pill-bg);
            color: var(--ak-pill-fg);
            padding: 3px 10px;
            border-radius: 999px;
            font-size: 0.76rem;
            font-weight: 800;
        }}

        /* Tablet & Mobile Responsive Breakpoints */
        @media (max-width: 768px) {{
            .block-container {{
                padding-left: 0.9rem !important;
                padding-right: 0.9rem !important;
                padding-top: 0.9rem !important;
            }}
            h1 {{ font-size: 1.52rem !important; }}
            h2 {{ font-size: 1.26rem !important; }}
            .ak-reading-canvas {{
                padding: 16px 18px;
                font-size: 1.18rem;
                line-height: 1.82;
            }}
        }}
        @media (max-width: 480px) {{
            .block-container {{
                padding-left: 0.65rem !important;
                padding-right: 0.65rem !important;
            }}
            .ak-card, .ak-card-interactive, .ak-ref-topic-card {{
                padding: 12px 14px;
            }}
            .ak-reading-canvas {{
                padding: 14px 15px;
                font-size: 1.12rem;
                line-height: 1.85;
            }}
        }}

        /* Mandatory Reduced-Motion Accessibility */
        @media (prefers-reduced-motion: reduce) {{
            *, *::before, *::after {{
                animation-duration: 0.01ms !important;
                animation-iteration-count: 1 !important;
                transition-duration: 0.01ms !important;
                scroll-behavior: auto !important;
            }}
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def _pick_page_visual_theme(title: str, badge_text: str, icon: str) -> Dict[str, str]:
    """Select a vibrant 3D animated kid-friendly theme per module (Rainbow, Animal, Water, Sky, Music, Treasure)."""
    sig = f"{title} {badge_text} {icon}".lower()
    if any(k in sig for k in ("game", "arcade", "play", "ఆట")):
        return {
            "name": "Jungle Animal Safari",
            "bg": "linear-gradient(135deg, #059669 0%, #10b981 48%, #f59e0b 100%)",
            "floats": "🦁 🐘 🦒 🦜",
            "shadow": "0 14px 32px rgba(5, 150, 105, 0.28)",
            "border": "4px solid #fbbf24",
        }
    if any(k in sig for k in ("alphabet", "phonics", "akshara", "వర్ణమాల", "letter")):
        return {
            "name": "Rainbow Sky",
            "bg": "linear-gradient(135deg, #ec4899 0%, #8b5cf6 35%, #3b82f6 70%, #10b981 100%)",
            "floats": "🌈 ☀️ 🦋 ✨",
            "shadow": "0 14px 32px rgba(139, 92, 246, 0.28)",
            "border": "4px solid #f472b6",
        }
    if any(k in sig for k in ("reading", "fluency", "assessment", "library", "topic", "పఠన")):
        return {
            "name": "Ocean Water Adventure",
            "bg": "linear-gradient(135deg, #0284c7 0%, #0ea5e9 52%, #14b8a6 100%)",
            "floats": "🌊 🐬 ⛵ 🐚",
            "shadow": "0 14px 32px rgba(2, 132, 199, 0.28)",
            "border": "4px solid #38bdf8",
        }
    if any(k in sig for k in ("stor", "కథ", "sky")):
        return {
            "name": "Enchanted Sky Castle",
            "bg": "linear-gradient(135deg, #4f46e5 0%, #7c3aed 50%, #ec4899 100%)",
            "floats": "☁️ 🎈 🦄 ⭐",
            "shadow": "0 14px 32px rgba(124, 58, 237, 0.28)",
            "border": "4px solid #c084fc",
        }
    if any(k in sig for k in ("music", "rhyme", "గేయ", "పాట")):
        return {
            "name": "Starlight Music Stage",
            "bg": "linear-gradient(135deg, #db2777 0%, #f97316 55%, #facc15 100%)",
            "floats": "🎵 🎶 🌟 🎸",
            "shadow": "0 14px 32px rgba(219, 39, 119, 0.28)",
            "border": "4px solid #fb7185",
        }
    return {
        "name": "Treasure Island",
        "bg": "linear-gradient(135deg, #1d4ed8 0%, #0d9488 55%, #f59e0b 100%)",
        "floats": "🏆 💎 🌴 ⭐",
        "shadow": "0 14px 32px rgba(29, 78, 216, 0.26)",
        "border": "4px solid #60a5fa",
    }


@st.cache_data(show_spinner=False)
def _load_theme_image_uri(filename: str) -> str:
    """Load an optimized 3D theme scene from static/themes/ as a base64 data URI."""
    import base64
    import os
    base_dir = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(base_dir, "static", "themes", filename)
    if not os.path.exists(path):
        return ""
    try:
        with open(path, "rb") as f:
            b64 = base64.b64encode(f.read()).decode("ascii")
        return f"data:image/jpeg;base64,{b64}"
    except Exception:
        return ""


def get_class_visual_theme(class_level: str) -> Dict[str, str]:
    """Return the full class-calibrated theme palette + 3D scene illustration URI."""
    cls = str(class_level or "Class 4")
    if cls in ("Pre-Primary", "Nursery", "LKG", "UKG"):
        return {
            "name": "Rainbow Sky Theme",
            "page_bg": "linear-gradient(180deg, #fff1f2 0%, #fef9c3 28%, #ecfdf5 60%, #eff6ff 85%, #f5f3ff 100%)",
            "bg": "linear-gradient(125deg, #ec4899 0%, #f97316 22%, #eab308 44%, #10b981 66%, #0ea5e9 84%, #8b5cf6 100%)",
            "shadow": "0 14px 34px rgba(236, 72, 153, 0.24)",
            "border": "4px solid #fde047",
            "img_uri": _load_theme_image_uri("theme_rainbow_sky.jpg"),
        }
    if cls in ("Class 1", "Class 2"):
        return {
            "name": "Animal Safari Theme",
            "page_bg": "linear-gradient(180deg, #ecfdf5 0%, #fefce8 55%, #f0fdf4 100%)",
            "bg": "linear-gradient(135deg, #047857 0%, #10b981 52%, #f59e0b 100%)",
            "shadow": "0 14px 34px rgba(5, 150, 105, 0.26)",
            "border": "4px solid #fbbf24",
            "img_uri": _load_theme_image_uri("theme_animal_safari.jpg"),
        }
    if cls in ("Class 3", "Class 4", "Class 5"):
        return {
            "name": "Science & Nature Discovery",
            "page_bg": "linear-gradient(180deg, #f0f9ff 0%, #ecfeff 55%, #fefce8 100%)",
            "bg": "linear-gradient(135deg, #0369a1 0%, #0ea5e9 50%, #0d9488 100%)",
            "shadow": "0 14px 34px rgba(2, 132, 199, 0.26)",
            "border": "4px solid #38bdf8",
            "img_uri": _load_theme_image_uri("theme_science_discovery.jpg"),
        }
    return {
        "name": "Space & Robotics Theme",
        "page_bg": "linear-gradient(180deg, #f8fafc 0%, #eef2ff 55%, #f1f5f9 100%)",
        "bg": "linear-gradient(135deg, #1e1b4b 0%, #312e81 52%, #0284c7 100%)",
        "shadow": "0 14px 34px rgba(30, 27, 75, 0.28)",
        "border": "4px solid #38bdf8",
        "img_uri": _load_theme_image_uri("theme_space_robotics.jpg"),
    }


def render_module_hero(title: str, subtitle: str, badge_text: str = "AKSHARAMITRA LEARNING UNIVERSE", icon: str = "✨") -> None:
    """Render a clean, 3D-illustrated age-adaptive hero banner (Rainbow Sky, Animal Safari, Science Discovery, Space & Robotics)."""
    active_cls = str(st.session_state.get("selected_grade") or "Class 4")
    t = get_age_theme_tokens(active_cls)
    pt = get_class_visual_theme(active_cls)
    clean_badge = (
        (badge_text or t["band_label"])
        .replace("CONCEPT 2 ACADEMY • ", "")
        .replace("CONCEPT 1 • ", "")
        .replace("CONCEPT 1 ", "")
        .strip()
    )
    img_uri = pt.get("img_uri") or ""
    art_html = (
        f'<div class="ak-hero-art-box"><img src="{img_uri}" alt="{_html.escape(pt["name"])}" class="ak-hero-art-img" /></div>'
        if img_uri else ""
    )

    st.markdown(
        f"""
        <style>
          .stApp {{
            background: {pt['page_bg']} !important;
          }}
          @keyframes akSceneFloat3D {{
            0%, 100% {{ transform: perspective(900px) rotateY(-4deg) translateY(0px); }}
            50% {{ transform: perspective(900px) rotateY(2deg) translateY(-6px); }}
          }}
          .ak-hero-3d {{
            position: relative;
            overflow: hidden;
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 22px;
            transition: transform 0.25s ease, box-shadow 0.25s ease;
          }}
          .ak-hero-text-box {{
            flex: 1.35;
            min-width: 0;
            background: rgba(15, 23, 42, 0.42);
            border-radius: 18px;
            padding: 16px 20px;
            backdrop-filter: blur(6px);
            border: 1px solid rgba(255, 255, 255, 0.25);
          }}
          .ak-hero-3d h2, .ak-hero-3d .ak-hero-title {{
            color: #ffffff !important;
            text-shadow: 0 2px 8px rgba(15, 23, 42, 0.45) !important;
          }}
          .ak-hero-3d p, .ak-hero-3d .ak-hero-sub {{
            color: #f8fafc !important;
          }}
          .ak-hero-art-box {{
            flex: 0.9;
            max-width: 310px;
            min-width: 210px;
            border-radius: 18px;
            overflow: hidden;
            border: 3px solid rgba(255, 255, 255, 0.85);
            box-shadow: 0 12px 26px rgba(15, 23, 42, 0.28);
            animation: akSceneFloat3D 5s ease-in-out infinite;
          }}
          .ak-hero-art-img {{
            width: 100%;
            height: 158px;
            object-fit: cover;
            display: block;
          }}
          @media (max-width: 780px) {{
            .ak-hero-3d {{ flex-direction: column; align-items: stretch; }}
            .ak-hero-art-box {{ max-width: 100%; }}
            .ak-hero-art-img {{ height: 145px; }}
          }}
          @media (prefers-reduced-motion: reduce) {{
            .ak-hero-art-box {{ animation: none !important; }}
          }}
        </style>
        <div class="ak-enter ak-hero-3d" style="background: {pt['bg']}; color: #ffffff; border-radius: 24px; padding: 18px 22px; margin-bottom: 18px; box-shadow: {pt['shadow']}; border-bottom: {pt['border']};">
            <div class="ak-hero-text-box">
              <span style="background: #ffffff; color: #0f172a; padding: 4px 12px; border-radius: 999px; font-size: 0.76rem; font-weight: 800; letter-spacing: 0.04em; display: inline-block;">
                  {icon} {_html.escape(clean_badge)} &bull; {_html.escape(active_cls)} &bull; {_html.escape(pt['name'])}
              </span>
              <div style="margin: 10px 0 4px 0; font-size: 1.5rem; font-weight: 800; line-height: 1.25; color: #ffffff !important; font-family: {t['heading_font']}; text-shadow: 0 2px 8px rgba(15,23,42,0.45);">
                  {_html.escape(title)}
              </div>
              <p style="margin: 0; color: #f8fafc; font-size: 0.94rem; line-height: 1.5; font-weight: 600;">
                  {_html.escape(subtitle)}
              </p>
            </div>
            {art_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_branded_empty_state(title: str, message: str, button_label: str = "", target_screen: str = "", key: str = "empty_cta") -> None:
    """Render an age-adaptive empty state with inline SVG illustration and optional primary CTA."""
    active_cls = str(st.session_state.get("selected_grade") or "Class 4")
    t = get_age_theme_tokens(active_cls)
    svg_icon = get_module_svg_badge("reading")
    st.markdown(
        f"""
        <div class="ak-enter" style="background:{t['paper']}; border:2px dashed {t['accent']}; border-radius:{t['radius']}; padding:24px; text-align:center; margin:12px 0; box-shadow:0 4px 16px rgba(15, 23, 42, 0.05);">
            <div style="display:flex; justify-content:center; margin-bottom:10px;">{svg_icon}</div>
            <h3 style="margin:0 0 6px 0; color:{t['accent']}; font-family:{t['heading_font']};">{_html.escape(title)}</h3>
            <p style="margin:0; color:#334155; font-size:0.95rem; line-height:1.55;">{_html.escape(message)}</p>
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
