"""
AksharaMitra — Stage 2 Visual Experience: Pre-Primary & Nursery
Distinct age-calibrated early-years worlds inheriting approved Stage 1 visual identity:
- Single-Row Floating White Pill Header (8 illustrated icons, dynamic class pill,
  segmented Telugu|EN pill, circular Account button, responsive mobile drawer).
- Style 5 (Lobster Two) Bold Bubbly Calligraphy in Two-Tone Royal Blue (#0f3a7d)
  and Vibrant Orange (#ea580c), with crisp Noto Sans Telugu preserved on Telugu text.
- Lingokids tactile 3D play cards (26px radius, pastel outer frames, 6px 3D ledges).
- Distinct visual worlds:
    * Pre-Primary (2.5 - 3.5 Years): "Baby Meadow & First Sounds" (అ–ఎ / A–H)
    * Nursery (3.5 - 4.5 Years): "Butterfly Garden & Picture Stories" (అ–అః / A–M)
- 100% preservation of all 6 early-years modules, Quick Start reading, language/class
  switching, real user stats (zero fabricated data), and all 4 canonical Voicebox IDs.
"""
from __future__ import annotations

import html as _html
import os
from typing import Any, Dict, List
from urllib.parse import quote_plus
import streamlit as st

import akshara_class_content as cc
import akshara_animated_scenes as _anim
from akshara_home_exact import _asset_uri


def _build_href(
    is_guest: bool,
    nav: str = "",
    cls: str = "",
    lang: str = "",
    quick_read: bool = False,
) -> str:
    params: List[str] = []
    if is_guest:
        params.append("guest=1")
    try:
        _tok = str(st.session_state.get("_akshara_session_token") or st.query_params.get("shr_session") or "").strip()
        if _tok and not is_guest:
            params.append(f"shr_session={quote_plus(_tok)}")
    except Exception:
        pass
    if nav:
        params.append(f"ak_nav={quote_plus(nav)}")
    if cls:
        params.append(f"ak_cls={quote_plus(cls)}")
    if lang:
        params.append(f"ak_lang={quote_plus(lang)}")
    if quick_read:
        params.append("ak_quick_read=1")
    return "?" + "&".join(params) if params else "?"


def _get_robot_logo_uri() -> str:
    for rel in (
        os.path.join("static", "homescreen", "aksharamitra_logo.png"),
        os.path.join("static", "aksharamitra_robot_logo.png"),
        os.path.join("static", "aksharamitra_logo.png"),
    ):
        u = _asset_uri(rel)
        if u:
            return u
    return ""


def render_early_years_dashboard(student: Dict[str, Any], cls: str) -> None:
    """Render the dedicated Stage 2 Pre-Primary or Nursery playful dashboard."""
    is_preprimary = cls == "Pre-Primary"
    is_guest = bool(st.session_state.get("is_guest_preview", False))
    cur_lang = str(st.session_state.get("selected_language") or "Telugu")
    if cur_lang not in ("Telugu", "English"):
        cur_lang = "Telugu"

    prof = cc.get_class_profile(cls)
    safe_name = _html.escape(str(student.get("name") or "Explorer"))
    summary = student.get("summary") or {}
    completed_cnt = int(summary.get("completed_assessments") or 0)
    streak_days = int(summary.get("streak_days") or 0)
    earned_stars = min(5, completed_cnt)
    target_wpm = prof["wpm_te"] if cur_lang == "Telugu" else prof["wpm_en"]

    # Assets (reusing existing verified static/homescreen & 3D theme scene)
    import akshara_design_system as ds
    logo_uri = _get_robot_logo_uri()
    _theme_obj = ds.get_class_visual_theme(cls)
    hero_uri = _theme_obj.get("img_uri") or _anim.get_hero_island_uri()
    island_uris = _anim.get_island_card_uris()
    act_uris = _anim.get_activity_card_uris()
    trust_uris = [_asset_uri(os.path.join("static", "homescreen", f"trust_{i}.png")) for i in range(1, 5)]
    nav_icons = {
        "home": _asset_uri(os.path.join("static", "homescreen", "nav_home.png")),
        "letters": _asset_uri(os.path.join("static", "homescreen", "nav_letters.png")),
        "stories": _asset_uri(os.path.join("static", "homescreen", "nav_stories.png")),
        "games": _asset_uri(os.path.join("static", "homescreen", "nav_games.png")),
        "rhymes": _asset_uri(os.path.join("static", "homescreen", "nav_rhymes.png")),
        "teacher": _asset_uri(os.path.join("static", "homescreen", "nav_teacher.png")),
        "parent": _asset_uri(os.path.join("static", "homescreen", "nav_parent.png")),
        "help": _asset_uri(os.path.join("static", "homescreen", "nav_help.png")),
    }

    # World-specific visual differentiation (Pre-Primary vs Nursery)
    if is_preprimary:
        world_theme_cls = "ey-world-preprimary"
        world_badge = f"PRE-PRIMARY • {prof['age'].upper()} • RAINBOW SKY THEME"
        hero_blue = f"Hello {safe_name}! Welcome to"
        hero_orange = "Pre-Primary"
        cta_label = "▶ Start First Reading"
        ribbon_blue = "First Sounds"
        ribbon_orange = "with Sushma"
        ribbon_sub = "Tap any big letter tile to hear Sushma pronounce it!"
        letters_te = ["అ", "ఆ", "ఇ", "ఈ", "ఉ", "ఊ", "ఋ", "ఎ"]
        letters_en = ["A", "B", "C", "D", "E", "F", "G", "H"]
        hero_art_uri = hero_uri or (island_uris[0] if island_uris else "")
    else:
        world_theme_cls = "ey-world-nursery"
        world_badge = f"NURSERY • {prof['age'].upper()} • RAINBOW SKY THEME"
        hero_blue = f"Hello {safe_name}! Ready for"
        hero_orange = "Nursery"
        cta_label = "▶ Start Reading Now"
        ribbon_blue = "Achulu & A–M"
        ribbon_orange = "Explorer Ribbon"
        ribbon_sub = "Tap any letter bubble to open your Nursery Letters & Sounds lab with Sushma!"
        letters_te = ["అ", "ఆ", "ఇ", "ఈ", "ఉ", "ఊ", "ఋ", "ౠ", "ఎ", "ఏ", "ఐ", "ఒ", "ఓ", "ఔ", "అం", "అః"]
        letters_en = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M"]
        hero_art_uri = hero_uri or (island_uris[0] if island_uris else "")

    active_letters = letters_te if cur_lang == "Telugu" else letters_en
    tile_palettes = [
        ("#fce7f3", "#ec4899", "#9d174d"),
        ("#fef3c7", "#f59e0b", "#92400e"),
        ("#e0f2fe", "#0284c7", "#075985"),
        ("#dcfce7", "#10b981", "#065f46"),
        ("#ede9fe", "#7c3aed", "#5b21b6"),
        ("#ffedd5", "#ea580c", "#9a3412"),
    ]
    phonics_href = _build_href(is_guest, nav="akshara_phonics_lab", cls=cls)
    letter_tiles_html = []
    for idx, ch in enumerate(active_letters):
        t_bg, t_ledge, t_fg = tile_palettes[idx % len(tile_palettes)]
        script_cls = "ak-te-script" if cur_lang == "Telugu" else ""
        letter_tiles_html.append(
            f'<a href="{phonics_href}" target="_self" class="ey-letter-tile {script_cls}" '
            f'style="background:{t_bg};color:{t_fg};border-color:{t_ledge};box-shadow:0 5px 0 {t_ledge};" '
            f'title="Hear {_html.escape(ch)} with Sushma">{_html.escape(ch)}</a>'
        )

    # Single-Row Floating Pill Header navigation
    nav_items = [
        ("Home", "student_dashboard", nav_icons["home"], False),
        ("Phonics", "akshara_phonics_lab", nav_icons["letters"], False),
        ("Stories", "stories_world", nav_icons["stories"], False),
        ("Games", "learning_games", nav_icons["games"], False),
        ("Rhymes", "music_rhymes", nav_icons["rhymes"], False),
        ("Teacher", "teacher_dashboard", nav_icons["teacher"], False),
        ("Parent", "parent_dashboard", nav_icons["parent"], False),
        ("Help", "help_guide", nav_icons["help"], False),
    ]
    desk_nav_html = []
    mob_nav_html = []
    for lbl, scr, ico_u, is_act in nav_items:
        href = _build_href(is_guest, nav=scr)
        ico_tag = f'<img src="{ico_u}" alt="" class="ak-nav-ico" />' if ico_u else ""
        desk_nav_html.append(
            f'<a href="{href}" target="_self" class="ak-nav-pill">{ico_tag}<span class="ak-nav-lbl">{lbl}</span></a>'
        )
        mob_nav_html.append(
            f'<a href="{href}" target="_self" class="ak-mob-link">{ico_tag}<span>{lbl}</span></a>'
        )
    for extra_lbl, extra_scr in [
        ("Select Class", "class_picker"),
        ("Reading Topics", "reading_topics"),
        ("My Account", "my_account"),
    ]:
        mob_nav_html.append(
            f'<a href="{_build_href(is_guest, nav=extra_scr)}" target="_self" class="ak-mob-link">{extra_lbl}</a>'
        )

    # 6 Playful Early-Years Tactile Cards (100% preserving _dashboard_modules_for_stage("early_years"))
    mods = prof["dashboard_modules"]
    card_visuals = {
        "akshara_phonics_lab": {
            "img": act_uris[0] if len(act_uris) > 0 else "",
            "bg": "#fdf2f8",
            "frame": "#fbcfe8",
            "ledge": "#db2777",
            "voice": "🎙️ Sushma Voice",
            "voice_bg": "#fce7f3",
            "voice_fg": "#9d174d",
            "t_blue": f"{cls}",
            "t_or": "Letters & Sounds",
        },
        "stories_world": {
            "img": act_uris[1] if len(act_uris) > 1 else "",
            "bg": "#fffbeb",
            "frame": "#fde68a",
            "ledge": "#d97706",
            "voice": "🎙️ Hema Voice",
            "voice_bg": "#fef3c7",
            "voice_fg": "#92400e",
            "t_blue": f"{cls}",
            "t_or": "Picture Stories",
        },
        "music_rhymes": {
            "img": act_uris[3] if len(act_uris) > 3 else "",
            "bg": "#ecfeff",
            "frame": "#a5f3fc",
            "ledge": "#0891b2",
            "voice": "🎙️ Chirag Voice",
            "voice_bg": "#cffafe",
            "voice_fg": "#155e75",
            "t_blue": f"{cls}",
            "t_or": "Fun Rhymes",
        },
        "spelling_practice": {
            "img": act_uris[2] if len(act_uris) > 2 else "",
            "bg": "#ecfdf5",
            "frame": "#a7f3d0",
            "ledge": "#059669",
            "voice": "🎙️ Manideep Voice",
            "voice_bg": "#d1fae5",
            "voice_fg": "#065f46",
            "t_blue": f"{cls}",
            "t_or": "First Spelling",
        },
        "reading_topics": {
            "img": island_uris[0] if len(island_uris) > 0 else "",
            "bg": "#eef2ff",
            "frame": "#c7d2fe",
            "ledge": "#4f46e5",
            "voice": "🎙️ Manideep Voice",
            "voice_bg": "#e0e7ff",
            "voice_fg": "#3730a3",
            "t_blue": f"{cls}",
            "t_or": "Reading Topics",
        },
        "reading_assessment": {
            "img": trust_uris[0] if len(trust_uris) > 0 else "",
            "bg": "#fff1f2",
            "frame": "#fecdd3",
            "ledge": "#e11d48",
            "voice": "🎙️ Manideep Voice",
            "voice_bg": "#ffe4e6",
            "voice_fg": "#9f1239",
            "t_blue": "Listen &",
            "t_or": "Repeat",
        },
    }

    cards_html = []
    for m in mods:
        scr = m["screen"]
        cv = card_visuals.get(scr) or {
            "img": "",
            "bg": "#ffffff",
            "frame": "#e2e8f0",
            "ledge": "#0f3a7d",
            "voice": "🎙️ AksharaMitra",
            "voice_bg": "#f1f5f9",
            "voice_fg": "#0f3a7d",
            "t_blue": m["title"],
            "t_or": "",
        }
        m_href = _build_href(is_guest, nav=scr, cls=cls)
        art_html = (
            f'<img src="{cv["img"]}" alt="{_html.escape(m["title"])}" class="ey-card-img" />'
            if cv["img"]
            else f'<div class="ey-card-emoji">{m["icon"]}</div>'
        )
        cards_html.append(
            f'<a href="{m_href}" target="_self" class="ey-play-card" '
            f'style="background:{cv["bg"]};border-color:{cv["frame"]};box-shadow:0 7px 0 {cv["ledge"]}, 0 14px 28px -12px rgba(15,58,125,0.16);">'
            f'<div class="ey-card-stage">{art_html}</div>'
            f'<div class="ey-card-body">'
            f'<span class="ey-voice-pill" style="background:{cv["voice_bg"]};color:{cv["voice_fg"]};">{cv["voice"]}</span>'
            f'<div class="ey-card-title"><span class="ak-c-blue">{_html.escape(cv["t_blue"])}</span> <span class="ak-c-or">{_html.escape(cv["t_or"])}</span></div>'
            f'<div class="ey-card-desc">{_html.escape(m["desc"])}</div>'
            f'<span class="ey-open-btn" style="background:{cv["ledge"]};">Open {m["icon"]} &rarr;</span>'
            f'</div>'
            f'</a>'
        )

    # Real progress stars (zero fabricated data)
    stars_str = "".join("⭐" if i < earned_stars else "☆" for i in range(5))
    star_caption = (
        f"{completed_cnt} Completed • {streak_days}d Streak"
        if completed_cnt > 0
        else "Start your first activity to earn ⭐!"
    )

    # Navigation URLs
    te_href = _build_href(is_guest, nav="class_dashboard", cls=cls, lang="Telugu")
    en_href = _build_href(is_guest, nav="class_dashboard", cls=cls, lang="English")
    pp_href = _build_href(is_guest, nav="class_dashboard", cls="Pre-Primary")
    nu_href = _build_href(is_guest, nav="class_dashboard", cls="Nursery")
    all_cls_href = _build_href(is_guest, nav="class_picker")
    home_href = _build_href(is_guest, nav="student_dashboard")
    acct_href = _build_href(is_guest, nav="my_account")
    quick_read_href = _build_href(is_guest, nav="class_dashboard", cls=cls, quick_read=True)
    parent_href = _build_href(is_guest, nav="parent_dashboard")
    help_href = _build_href(is_guest, nav="help_guide")
    topics_href = _build_href(is_guest, nav="reading_topics", cls=cls)

    te_cls = "ak-lang-btn ak-lang-active" if cur_lang == "Telugu" else "ak-lang-btn"
    en_cls = "ak-lang-btn ak-lang-active" if cur_lang == "English" else "ak-lang-btn"
    pp_sw_cls = "ey-sw-pill ey-sw-on" if is_preprimary else "ey-sw-pill"
    nu_sw_cls = "ey-sw-pill ey-sw-on" if not is_preprimary else "ey-sw-pill"

    logo_img = f'<img src="{logo_uri}" alt="AksharaMitra" class="ak-brand-logo" />' if logo_uri else ""
    footer_logo_img = f'<img src="{logo_uri}" alt="AksharaMitra" class="ak-ftr-logo" />' if logo_uri else ""

    css = """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Lobster+Two:ital,wght@0,700;1,700&family=Nunito:wght@500;700;800;900&family=Noto+Sans+Telugu:wght@500;700;800&display=swap');

    /* Hide legacy Streamlit chrome ONLY on Stage 2 Pre-Primary & Nursery Dashboard */
    header[data-testid="stHeader"],
    section[data-testid="stSidebar"],
    div[data-testid="collapsedControl"],
    div[data-testid="stSidebarCollapsedControl"],
    .st-key-c1_pill_nav,
    .ak-default-footer,
    [data-testid="stFooter"] {
        display: none !important;
    }
    .block-container,
    section.main > div.block-container,
    [data-testid="stMainBlockContainer"] {
        padding: 0 !important;
        margin: 0 !important;
        max-width: 100% !important;
    }
    [data-testid="stVerticalBlock"] {
        gap: 0 !important;
    }

    .ey-shell {
        width: 100%;
        min-height: 100vh;
        font-family: 'Lobster Two', 'Noto Sans Telugu', cursive !important;
        color: #0f3a7d;
        display: flex;
        flex-direction: column;
        overflow-x: hidden;
    }
    .ey-world-preprimary {
        background: linear-gradient(180deg, #fffaf3 0%, #fef3e2 48%, #f8fafc 100%);
    }
    .ey-world-nursery {
        background: linear-gradient(180deg, #f4f9ff 0%, #eef2ff 48%, #f8fafc 100%);
    }
    /* Enforce Style 5 Lobster Two calligraphy on ALL text (defeating global Fredoka !important) */
    .ey-shell h1,
    .ey-shell h2,
    .ey-shell h3,
    .ey-shell p,
    .ey-shell a,
    .ey-shell span,
    .ey-shell div {
        font-family: 'Lobster Two', 'Noto Sans Telugu', cursive !important;
    }
    .ak-te-script {
        font-family: 'Noto Sans Telugu', 'Nunito', sans-serif !important;
    }
    .ak-c-blue { color: #0f3a7d !important; }
    .ak-c-or   { color: #ea580c !important; }
    .ey-shell a { text-decoration: none !important; }
    .ey-shell a:focus-visible,
    .ey-shell summary:focus-visible {
        outline: 3px solid #634bf5 !important;
        outline-offset: 2px !important;
    }

    /* 1. APPROVED SINGLE-ROW FLOATING WHITE PILL HEADER */
    .ak-top-wrap {
        width: 100%;
        max-width: 1320px;
        margin: 0 auto;
        padding: 10px 18px 0 18px;
        box-sizing: border-box;
        position: sticky;
        top: 0;
        z-index: 100;
    }
    .ak-pill-header {
        background: rgba(255, 255, 255, 0.96);
        backdrop-filter: blur(10px);
        border: 1.5px solid #e2e8f0;
        border-radius: 999px;
        padding: 6px 16px;
        box-shadow: 0 8px 26px -10px rgba(15, 58, 125, 0.16);
        display: flex;
        align-items: center;
        justify-content: space-between;
        flex-wrap: nowrap;
        gap: 10px;
    }
    .ak-brand-group {
        display: flex;
        align-items: center;
        gap: 9px;
        flex-shrink: 0;
    }
    .ak-brand-logo {
        width: 38px;
        height: 38px;
        border-radius: 11px;
        object-fit: contain;
        box-shadow: 0 3px 10px rgba(15, 58, 125, 0.18);
    }
    .ak-brand-name {
        font-size: 1.38rem;
        font-weight: 700;
        line-height: 1.05;
        white-space: nowrap;
    }
    .ak-brand-te {
        color: #ea580c;
        font-size: 0.88rem;
        font-weight: 700;
    }
    .ak-brand-sub {
        font-size: 0.82rem;
        font-weight: 700;
        white-space: nowrap;
    }
    .ak-desk-nav {
        display: flex;
        align-items: center;
        gap: 2px;
        flex-wrap: nowrap;
        justify-content: center;
    }
    .ak-nav-pill {
        display: inline-flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        gap: 2px;
        padding: 4px 9px;
        border-radius: 16px;
        transition: all 0.2s ease;
        white-space: nowrap;
        min-width: 54px;
    }
    .ak-nav-ico {
        width: 22px;
        height: 22px;
        object-fit: contain;
        border-radius: 6px;
        transition: transform 0.2s ease;
    }
    .ak-nav-lbl {
        font-size: 0.88rem;
        font-weight: 700;
        line-height: 1.05;
    }
    .ak-nav-pill:nth-child(odd) .ak-nav-lbl { color: #0f3a7d; }
    .ak-nav-pill:nth-child(even) .ak-nav-lbl { color: #ea580c; }
    .ak-nav-pill:hover {
        background: #fff7ed;
        transform: translateY(-2px);
    }
    .ak-nav-pill:hover .ak-nav-ico {
        transform: scale(1.12);
    }
    .ak-header-right {
        display: flex;
        align-items: center;
        gap: 7px;
        flex-shrink: 0;
    }
    .ak-cls-badge {
        background: #d1fae5;
        color: #065f46 !important;
        border: 1.5px solid #6ee7b7;
        border-radius: 999px;
        padding: 5px 12px;
        font-size: 0.88rem;
        font-weight: 700;
        white-space: nowrap;
        box-shadow: 0 3px 0 #10b981;
    }
    .ak-lang-toggle {
        display: inline-flex;
        background: #f1f5f9;
        border: 1.5px solid #cbd5e1;
        border-radius: 999px;
        padding: 2px;
        gap: 2px;
    }
    .ak-lang-btn {
        padding: 4px 10px;
        border-radius: 999px;
        font-size: 0.82rem;
        font-weight: 700;
        color: #0f3a7d;
        white-space: nowrap;
    }
    .ak-lang-active {
        background: linear-gradient(135deg, #634bf5, #4f46e5);
        color: #ffffff !important;
        box-shadow: 0 2px 8px rgba(99, 75, 245, 0.35);
    }
    .ak-acct-btn {
        width: 34px;
        height: 34px;
        border-radius: 999px;
        background: #fff7ed;
        border: 1.5px solid #fdba74;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-size: 1rem;
        box-shadow: 0 3px 0 #ea580c;
    }
    .ak-mob-menu {
        display: none;
        position: relative;
    }
    .ak-mob-menu summary {
        list-style: none;
        cursor: pointer;
        width: 38px;
        height: 38px;
        border-radius: 12px;
        background: #f1f5f9;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.25rem;
        color: #0f3a7d;
    }
    .ak-mob-menu summary::-webkit-details-marker { display: none; }
    .ak-mob-drawer {
        position: absolute;
        right: 0;
        top: 46px;
        width: 230px;
        background: #ffffff;
        border: 2px solid #e2e8f0;
        border-radius: 20px;
        padding: 10px;
        box-shadow: 0 18px 40px rgba(15, 58, 125, 0.22);
        display: flex;
        flex-direction: column;
        gap: 4px;
        z-index: 200;
    }
    .ak-mob-link {
        display: flex;
        align-items: center;
        gap: 10px;
        padding: 8px 12px;
        border-radius: 12px;
        color: #0f3a7d;
        font-size: 0.98rem;
        font-weight: 700;
    }
    .ak-mob-link:hover { background: #fff7ed; }

    /* 2. MAIN CONTAINER & STAGE 2 HERO BANNER */
    .ey-main {
        width: 100%;
        max-width: 1240px;
        margin: 18px auto 34px auto;
        padding: 0 20px;
        box-sizing: border-box;
        flex: 1;
    }
    .ey-hero {
        position: relative;
        border: 3.5px solid #dd5e07;
        border-radius: 32px;
        padding: 26px 32px;
        display: grid;
        grid-template-columns: 1.35fr 0.95fr;
        align-items: center;
        gap: 24px;
        box-shadow: 0 8px 0 #c2410c, 0 20px 38px -16px rgba(15, 58, 125, 0.22);
        overflow: hidden;
    }
    .ey-world-preprimary .ey-hero {
        background: linear-gradient(135deg, #fff7ed 0%, #ffedd5 52%, #e0f2fe 100%);
    }
    .ey-world-nursery .ey-hero {
        background: linear-gradient(135deg, #eff6ff 0%, #ede9fe 52%, #d1fae5 100%);
    }
    .ey-age-badge {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        background: #ffffff;
        color: #ea580c !important;
        border: 2px solid #fdba74;
        border-radius: 999px;
        padding: 5px 15px;
        font-size: 0.9rem;
        font-weight: 700;
        box-shadow: 0 3px 0 #fb923c;
        margin-bottom: 10px;
    }
    .ey-hero-title {
        margin: 4px 0 8px 0;
        font-size: clamp(1.95rem, 3.3vw, 2.75rem);
        line-height: 1.12;
        font-weight: 700;
    }
    .ey-hero-focus {
        margin: 0 0 16px 0;
        font-size: 1.15rem;
        color: #0f3a7d;
        line-height: 1.38;
    }
    .ey-hero-actions {
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        gap: 10px;
        margin-bottom: 14px;
    }
    .ey-cta-primary {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        background: linear-gradient(180deg, #fb923c 0%, #ea580c 100%);
        color: #ffffff !important;
        border-radius: 999px;
        padding: 11px 24px;
        font-size: 1.16rem;
        font-weight: 700;
        box-shadow: 0 6px 0 #9a3412, 0 10px 20px rgba(234, 88, 12, 0.32);
        transition: transform 0.16s ease, box-shadow 0.16s ease;
    }
    .ey-cta-primary:hover { transform: translateY(-2px); }
    .ey-cta-primary:active { transform: translateY(3px); box-shadow: 0 3px 0 #9a3412; }

    .ey-sw-group {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        background: rgba(255, 255, 255, 0.9);
        border: 2px solid #cbd5e1;
        border-radius: 999px;
        padding: 4px;
    }
    .ey-sw-pill {
        padding: 6px 14px;
        border-radius: 999px;
        font-size: 0.95rem;
        font-weight: 700;
        color: #0f3a7d !important;
        transition: all 0.18s ease;
    }
    .ey-sw-on {
        background: #0f3a7d;
        color: #ffffff !important;
        box-shadow: 0 3px 0 #082452;
    }
    .ey-all-cls-btn {
        display: inline-flex;
        align-items: center;
        gap: 5px;
        background: #ffffff;
        color: #0f3a7d !important;
        border: 2px solid #93c5fd;
        border-radius: 999px;
        padding: 8px 15px;
        font-size: 0.95rem;
        font-weight: 700;
        box-shadow: 0 4px 0 #60a5fa;
    }
    .ey-meta-row {
        display: flex;
        flex-wrap: wrap;
        gap: 10px;
        align-items: center;
    }
    .ey-stat-chip {
        background: rgba(255, 255, 255, 0.92);
        border: 1.5px solid #cbd5e1;
        border-radius: 16px;
        padding: 6px 13px;
        font-size: 0.92rem;
        color: #0f3a7d;
        font-weight: 700;
    }
    .ey-hero-art-wrap {
        position: relative;
        background: rgba(255, 255, 255, 0.72);
        border: 2.5px solid #ffffff;
        border-radius: 26px;
        padding: 10px;
        box-shadow: 0 12px 26px -10px rgba(15, 58, 125, 0.2);
    }
    .ey-hero-art {
        width: 100%;
        height: 225px;
        object-fit: cover;
        border-radius: 18px;
        display: block;
    }
    .ey-star-bar {
        margin-top: 8px;
        background: #ffffff;
        border-radius: 14px;
        padding: 7px 12px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 8px;
        border: 1.5px solid #fde68a;
    }
    .ey-stars { font-size: 1.12rem; letter-spacing: 2px; }
    .ey-star-lbl { font-size: 0.88rem; color: #ea580c; font-weight: 700; }

    /* 3. INTERACTIVE LETTER PREVIEW RIBBON */
    .ey-ribbon-box {
        margin-top: 22px;
        background: #ffffff;
        border: 2.5px solid #fed7aa;
        border-radius: 28px;
        padding: 18px 22px;
        box-shadow: 0 6px 0 #fb923c, 0 12px 26px -14px rgba(15, 58, 125, 0.14);
    }
    .ey-ribbon-head {
        display: flex;
        align-items: center;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 8px;
        margin-bottom: 12px;
    }
    .ey-ribbon-title {
        font-size: 1.48rem;
        font-weight: 700;
    }
    .ey-ribbon-sub {
        font-size: 0.96rem;
        color: #475569;
    }
    .ey-letter-row {
        display: flex;
        flex-wrap: wrap;
        gap: 10px;
        align-items: center;
    }
    .ey-letter-tile {
        min-width: 54px;
        height: 54px;
        padding: 0 12px;
        border-radius: 18px;
        border: 2px solid;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-size: 1.55rem;
        font-weight: 800;
        transition: transform 0.16s ease;
    }
    .ey-letter-tile:hover {
        transform: translateY(-4px) scale(1.06);
    }

    /* 4. 6 GIANT LINGOKIDS-STYLE 3D TACTILE PLAY CARDS */
    .ey-sec-head {
        margin: 28px 0 16px 0;
        text-align: center;
    }
    .ey-sec-title {
        margin: 0;
        font-size: clamp(1.7rem, 2.8vw, 2.25rem);
        font-weight: 700;
    }
    .ey-sec-sub {
        margin: 4px 0 0 0;
        font-size: 1.05rem;
        color: #475569;
    }
    .ey-cards-grid {
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 20px;
    }
    .ey-play-card {
        border: 3px solid;
        border-radius: 26px;
        padding: 14px;
        display: flex;
        flex-direction: column;
        transition: transform 0.18s ease, box-shadow 0.18s ease;
    }
    .ey-play-card:hover {
        transform: translateY(-5px);
    }
    .ey-card-stage {
        background: #ffffff;
        border-radius: 18px;
        height: 152px;
        overflow: hidden;
        display: flex;
        align-items: center;
        justify-content: center;
        border: 1.5px solid rgba(15, 58, 125, 0.08);
    }
    .ey-card-img {
        width: 100%;
        height: 100%;
        object-fit: cover;
        display: block;
    }
    .ey-card-emoji {
        font-size: 3.4rem;
    }
    .ey-card-body {
        padding: 12px 4px 4px 4px;
        display: flex;
        flex-direction: column;
        flex: 1;
    }
    .ey-voice-pill {
        align-self: flex-start;
        padding: 3px 11px;
        border-radius: 999px;
        font-size: 0.82rem;
        font-weight: 700;
        margin-bottom: 6px;
    }
    .ey-card-title {
        font-size: 1.42rem;
        line-height: 1.15;
        font-weight: 700;
        margin-bottom: 5px;
    }
    .ey-card-desc {
        font-size: 0.96rem;
        color: #334155;
        line-height: 1.35;
        margin-bottom: 14px;
        flex: 1;
    }
    .ey-open-btn {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 100%;
        padding: 9px 14px;
        border-radius: 16px;
        color: #ffffff !important;
        font-size: 1.05rem;
        font-weight: 700;
        box-sizing: border-box;
        box-shadow: inset 0 -3px 0 rgba(0, 0, 0, 0.18);
    }

    /* 5. MATCHING MIDNIGHT NAVY FOOTER */
    .ak-footer {
        background: #0b254f;
        color: #e2e8f0;
        padding: 28px 24px 20px 24px;
        margin-top: auto;
    }
    .ak-ftr-inner {
        max-width: 1200px;
        margin: 0 auto;
        display: grid;
        grid-template-columns: 1.4fr 1fr 1fr 1fr;
        gap: 20px;
    }
    .ak-ftr-logo {
        width: 38px;
        height: 38px;
        border-radius: 10px;
        object-fit: contain;
    }
    .ak-ftr-h {
        color: #fb923c !important;
        font-size: 1.12rem;
        margin-bottom: 8px;
    }
    .ak-ftr-link {
        display: block;
        color: #cbd5e1 !important;
        font-size: 0.95rem;
        margin-bottom: 5px;
    }
    .ak-ftr-link:hover { color: #ffffff !important; }
    .ak-ftr-bot {
        max-width: 1200px;
        margin: 18px auto 0 auto;
        padding-top: 12px;
        border-top: 1px solid rgba(255, 255, 255, 0.14);
        text-align: center;
        font-size: 0.88rem;
        color: #94a3b8;
    }

    /* RESPONSIVE: TABLET & MOBILE */
    @media (max-width: 1099px) {
        .ak-desk-nav { display: none; }
        .ak-mob-menu { display: block; }
        .ey-hero { grid-template-columns: 1fr; padding: 22px; }
        .ey-cards-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
        .ak-ftr-inner { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    }
    @media (max-width: 680px) {
        .ak-top-wrap { padding: 8px 10px 0 10px; }
        .ak-pill-header { padding: 6px 12px; }
        .ak-brand-sub, .ak-cls-badge { display: none; }
        .ey-main { padding: 0 12px; margin-top: 12px; }
        .ey-cards-grid { grid-template-columns: 1fr; }
        .ey-letter-tile { min-width: 48px; height: 48px; font-size: 1.35rem; }
        .ak-ftr-inner { grid-template-columns: 1fr; }
    }
    </style>
    """

    html_body = f"""
    <div class="ey-shell {world_theme_cls}">
      <div class="ak-top-wrap">
        <header class="ak-pill-header" role="banner">
          <a href="{home_href}" target="_self" class="ak-brand-group">
            {logo_img}
            <div>
              <div class="ak-brand-name">
                <span class="ak-c-blue">Akshara</span><span class="ak-c-or">Mitra</span>
                <span class="ak-brand-te ak-te-script"> &bull; అక్షరమిత్ర</span>
              </div>
              <div class="ak-brand-sub"><span class="ak-c-blue">AI Reading</span> <span class="ak-c-or">Partner</span></div>
            </div>
          </a>
          <nav class="ak-desk-nav" aria-label="Main navigation">
            {"".join(desk_nav_html)}
          </nav>
          <div class="ak-header-right">
            <a href="{all_cls_href}" target="_self" class="ak-cls-badge" title="Switch Class">{_html.escape(cls)}</a>
            <div class="ak-lang-toggle" role="group" aria-label="Language switcher">
              <a href="{te_href}" target="_self" class="{te_cls} ak-te-script">తెలుగు</a>
              <a href="{en_href}" target="_self" class="{en_cls}">EN</a>
            </div>
            <a href="{acct_href}" target="_self" class="ak-acct-btn" title="My Account ({safe_name})">👤</a>
            <details class="ak-mob-menu">
              <summary aria-label="Open menu">☰</summary>
              <div class="ak-mob-drawer">{"".join(mob_nav_html)}</div>
            </details>
          </div>
        </header>
      </div>

      <main class="ey-main">
        <section class="ey-hero" aria-label="{_html.escape(cls)} Dashboard Hero">
          <div>
            <div class="ey-age-badge">✨ {_html.escape(world_badge)}</div>
            <h1 class="ey-hero-title">
              <span class="ak-c-blue">{hero_blue}</span> <span class="ak-c-or">{hero_orange}!</span>
            </h1>
            <p class="ey-hero-focus">
              <span class="ak-c-or">Focus:</span> <span class="ak-te-script">{_html.escape(prof['focus'])}</span>
            </p>
            <div class="ey-hero-actions">
              <a href="{quick_read_href}" target="_self" class="ey-cta-primary">{cta_label}</a>
              <div class="ey-sw-group" aria-label="Early years class switcher">
                <a href="{pp_href}" target="_self" class="{pp_sw_cls}">Pre-Primary</a>
                <a href="{nu_href}" target="_self" class="{nu_sw_cls}">Nursery</a>
              </div>
              <a href="{all_cls_href}" target="_self" class="ey-all-cls-btn">🔄 All Classes</a>
            </div>
            <div class="ey-meta-row">
              <span class="ey-stat-chip">📚 500 Items (200 Passages • 100 Stories • 100 Rhymes • 100 Words)</span>
              <span class="ey-stat-chip">🎯 Target: {target_wpm} WPM ({_html.escape(cur_lang)})</span>
            </div>
          </div>
          <div class="ey-hero-art-wrap">
            <img src="{hero_art_uri}" alt="{_html.escape(cls)} Learning World" class="ey-hero-art" />
            <div class="ey-star-bar">
              <span class="ey-stars" aria-label="Earned reading stars">{stars_str}</span>
              <span class="ey-star-lbl">{_html.escape(star_caption)}</span>
            </div>
          </div>
        </section>

        <section class="ey-ribbon-box" aria-label="Interactive letter preview">
          <div class="ey-ribbon-head">
            <div class="ey-ribbon-title">
              <span class="ak-c-blue">{ribbon_blue}</span> <span class="ak-c-or">{ribbon_orange}</span>
            </div>
            <div class="ey-ribbon-sub">{ribbon_sub}</div>
          </div>
          <div class="ey-letter-row">
            {"".join(letter_tiles_html)}
          </div>
        </section>

        <div class="ey-sec-head">
          <h2 class="ey-sec-title">
            <span class="ak-c-blue">{_html.escape(cls)}</span> <span class="ak-c-or">Play &amp; Learn Activities</span>
          </h2>
          <p class="ey-sec-sub">Choose any colorful adventure card below to start learning with your AksharaMitra voice companions</p>
        </div>

        <section class="ey-cards-grid" aria-label="{_html.escape(cls)} Activities">
          {"".join(cards_html)}
        </section>
      </main>

      <footer class="ak-footer">
        <div class="ak-ftr-inner">
          <div>
            <div style="display:flex;align-items:center;gap:10px;margin-bottom:8px;">
              {footer_logo_img}
              <span style="font-size:1.3rem;color:#ffffff;">AksharaMitra &bull; <span class="ak-te-script" style="color:#fb923c;">అక్షరమిత్ర</span></span>
            </div>
            <div style="font-size:0.9rem;color:#cbd5e1;line-height:1.45;">
              Making Every Child's Reading Journey Visible — Bilingual Telugu &amp; English Reading Platform by SHR Trinity.
            </div>
          </div>
          <div>
            <div class="ak-ftr-h">Quick Links</div>
            <a href="{home_href}" target="_self" class="ak-ftr-link">Home Island</a>
            <a href="{topics_href}" target="_self" class="ak-ftr-link">{_html.escape(cls)} Reading Topics</a>
            <a href="{parent_href}" target="_self" class="ak-ftr-link">Parent Portal</a>
            <a href="{help_href}" target="_self" class="ak-ftr-link">Help Guide</a>
          </div>
          <div>
            <div class="ak-ftr-h">Official Website</div>
            <a href="https://aksharamitra.shrtrinity.io" target="_blank" rel="noopener" class="ak-ftr-link">aksharamitra.shrtrinity.io</a>
            <a href="mailto:contact@shrtrinity.com" class="ak-ftr-link">contact@shrtrinity.com</a>
          </div>
          <div>
            <div class="ak-ftr-h">Connect with SHR Trinity</div>
            <a href="https://www.youtube.com/@SHRTrinity" target="_blank" rel="noopener" class="ak-ftr-link">YouTube: @SHRTrinity</a>
            <a href="https://www.instagram.com/shrtrinity" target="_blank" rel="noopener" class="ak-ftr-link">Instagram: @shrtrinity</a>
          </div>
        </div>
        <div class="ak-ftr-bot">
          &copy; SHR Trinity • AksharaMitra (అక్షరమిత్ర) • Stage 2 Early-Years Experience
        </div>
      </footer>
    </div>
    """

    clean_html = "\n".join(line.strip() for line in (css + html_body).splitlines() if line.strip())
    st.html(clean_html)
