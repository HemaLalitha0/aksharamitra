"""
AksharaMitra (అక్షరమిత్ర) — Unified 4-Band Class Dashboard UI (LKG through Class 10)
Extends the approved Stage 1 Floating White Pill Header & Stage 2 Lingokids tactile language
across all remaining 12 classes with 4 genuinely distinct age-calibrated experiences:
  1. Group A (LKG, UKG, Class 1, Class 2): Colorful, playful, guided early-reading worlds
  2. Group B (Class 3, Class 4, Class 5): Reading-focused "Lighthouse Explorers" world
  3. Group C (Class 6, Class 7, Class 8): Organized, independent "Middle School Academy"
  4. Group D (Class 9, Class 10): Mature, structured "Senior Academic Studio"

Strictly preserves:
- All existing dashboard_modules from akshara_class_content.get_class_profile(cls)
- Quick Start reading launch (?ak_quick_read=1)
- Language toggle (Telugu / English) & class switching
- Real user stats from student["summary"] (zero fabricated data)
- All 4 canonical Voicebox IDs & assignments (Manideep, Hema, Sushma, Chirag)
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


def _band_config(cls: str, cur_lang: str) -> Dict[str, Any]:
    if cls in ("LKG", "UKG", "Class 1", "Class 2"):
        siblings = ["LKG", "UKG"] if cls in ("LKG", "UKG") else ["Class 1", "Class 2"]
        worlds = {
            "LKG": ("RAINBOW ALPHABET PARK", "Achulu + Hallulu (క–న) & Full A–Z", ["క", "ఖ", "గ", "ఘ", "చ", "జ", "ట", "త", "ద", "న"] if cur_lang == "Telugu" else ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L"]),
            "UKG": ("PHONICS BRIDGE CAMP", "Full Hallulu & CVC Blending", ["ప", "ఫ", "బ", "భ", "మ", "య", "ర", "ల", "వ", "శ", "ష", "స"] if cur_lang == "Telugu" else ["cat", "sun", "pen", "hop", "map", "dog", "bag", "tin", "cup", "run"]),
            "Class 1": ("STORYBOOK COTTAGE", "Guninthalu & Digraphs Studio", ["క", "కా", "కి", "కీ", "కు", "కూ", "కె", "కే", "కై", "కొ"] if cur_lang == "Telugu" else ["sh", "ch", "th", "wh", "ph", "ee", "oo", "ai", "oa"]),
            "Class 2": ("ADVENTURE READER VILLAGE", "Ottulu & Consonant Clusters", ["అమ్మ", "ఇల్లు", "పుస్తకం", "పిల్లి", "చెట్టు", "సూర్యుడు"] if cur_lang == "Telugu" else ["star", "clap", "frog", "ship", "tree", "milk", "bird", "lamp"]),
        }
        w_name, w_strip_lbl, tiles = worlds[cls]
        return {
            "band": "group_a_early",
            "theme_cls": "cd-band-a",
            "world_name": f"{w_name} • {'RAINBOW SKY' if cls in ('LKG', 'UKG') else 'ANIMAL SAFARI'}",
            "siblings": siblings,
            "bg": (
                "linear-gradient(180deg, #fff1f2 0%, #fef9c3 32%, #ecfdf5 68%, #eff6ff 100%)"
                if cls in ("LKG", "UKG")
                else "linear-gradient(180deg, #ecfdf5 0%, #fefce8 52%, #f0fdf4 100%)"
            ),
            "hero_bg": (
                "linear-gradient(135deg, #fce7f3 0%, #fef9c3 35%, #dcfce7 68%, #e0f2fe 100%)"
                if cls in ("LKG", "UKG")
                else "linear-gradient(135deg, #dcfce7 0%, #fef3c7 52%, #e0f2fe 100%)"
            ),
            "hero_border": "#ec4899" if cls in ("LKG", "UKG") else "#059669",
            "hero_ledge": "#be185d" if cls in ("LKG", "UKG") else "#047857",
            "cta_bg": "linear-gradient(180deg, #fb923c 0%, #ea580c 100%)",
            "cta_ledge": "#9a3412",
            "cta_label": "▶ Start Reading Adventure",
            "accent_primary": "#0f3a7d",
            "accent_secondary": "#ea580c",
            "card_radius": "26px",
            "ledge_px": "7px",
            "font_css": "'Lobster Two', 'Noto Sans Telugu', cursive",
            "strip_title_a": w_strip_lbl,
            "strip_title_b": "Quick Preview",
            "strip_sub": "Tap any tile to jump into interactive pronunciation & reading practice!",
            "strip_nav": "akshara_phonics_lab",
            "tiles": tiles,
            "island_idx": 0 if cls in ("LKG", "UKG") else 1,
            "show_stars": True,
        }

    if cls in ("Class 3", "Class 4", "Class 5"):
        tiles = (
            ["ప్రాణ అక్షరాలు", "సంయుక్తాక్షరాలు", "వేగం & లయ", "పదజాలం", "అవగాహన", "నీతి కథలు"]
            if cur_lang == "Telugu"
            else ["Prana Pairs", "Fluency Pace", "Expression", "Idioms", "Vocabulary", "Comprehension"]
        )
        return {
            "band": "group_b_primary",
            "theme_cls": "cd-band-b",
            "world_name": "LIGHTHOUSE READING CLUB",
            "siblings": ["Class 3", "Class 4", "Class 5"],
            "bg": "linear-gradient(180deg, #f0f9ff 0%, #ffffff 55%, #ecfdf5 100%)",
            "hero_bg": "linear-gradient(135deg, #e0f2fe 0%, #f0fdfa 52%, #fef9c3 100%)",
            "hero_border": "#0099e5",
            "hero_ledge": "#0369a1",
            "cta_bg": "linear-gradient(180deg, #fb923c 0%, #ea580c 100%)",
            "cta_ledge": "#9a3412",
            "cta_label": "▶ Start Reading Passage",
            "accent_primary": "#0f3a7d",
            "accent_secondary": "#ea580c",
            "card_radius": "22px",
            "ledge_px": "6px",
            "font_css": "'Lobster Two', 'Noto Sans Telugu', cursive",
            "strip_title_a": f"{cls} Reading",
            "strip_title_b": "Focus Skills",
            "strip_sub": "Jump directly to your class skill topics and build confident reading fluency.",
            "strip_nav": "reading_topics",
            "tiles": tiles,
            "island_idx": 2,
            "show_stars": True,
        }

    if cls in ("Class 6", "Class 7", "Class 8"):
        tiles = (
            ["సంధులు", "సమాసాలు", "తెలుగు పద్యాలు", "విశ్లేషణా పఠనం", "అలంకారాలు", "శాస్త్రీయ గద్యం"]
            if cur_lang == "Telugu"
            else ["Sandhulu", "Samasaalu", "Classical Poetry", "Analytical Prose", "Science Reading", "Vocabulary"]
        )
        return {
            "band": "group_c_middle",
            "theme_cls": "cd-band-c",
            "world_name": "MIDDLE SCHOOL READING ACADEMY",
            "siblings": ["Class 6", "Class 7", "Class 8"],
            "bg": "linear-gradient(180deg, #f8fafc 0%, #eef2ff 55%, #f8fafc 100%)",
            "hero_bg": "linear-gradient(135deg, #1e3a8a 0%, #3730a3 55%, #0e7490 100%)",
            "hero_border": "#1e3a8a",
            "hero_ledge": "#172554",
            "cta_bg": "linear-gradient(180deg, #fbbf24 0%, #f59e0b 100%)",
            "cta_ledge": "#b45309",
            "cta_label": "▶ Launch Reading Session",
            "accent_primary": "#1e3a8a",
            "accent_secondary": "#0e7490",
            "card_radius": "18px",
            "ledge_px": "4px",
            "font_css": "'Plus Jakarta Sans', 'Noto Sans Telugu', sans-serif",
            "strip_title_a": f"{cls} Core",
            "strip_title_b": "Curriculum Tracks",
            "strip_sub": "Structured independent reading pathways aligned with your class curriculum.",
            "strip_nav": "reading_topics",
            "tiles": tiles,
            "island_idx": 3,
            "show_stars": False,
            "dark_hero": True,
        }

    # Group D: Class 9 & Class 10
    tiles = (
        ["సమాస విశ్లేషణ", "పద్య పఠనం", "వ్యాసాలు", "వక్తృత్వ శైలి", "బోర్డు సన్నద్ధత", "అవగాహన పరీక్ష"]
        if cur_lang == "Telugu"
        else ["Rhetoric & Prose", "Board Fluency", "Classical Verse", "Debate Reading", "Critical Analysis", "Mock Evaluation"]
    )
    return {
        "band": "group_d_senior",
        "theme_cls": "cd-band-d",
        "world_name": "SENIOR ACADEMIC READING STUDIO",
        "siblings": ["Class 9", "Class 10"],
        "bg": "#f8fafc",
        "hero_bg": "linear-gradient(135deg, #0f172a 0%, #1e293b 58%, #047857 100%)",
        "hero_border": "#047857",
        "hero_ledge": "#064e3b",
        "cta_bg": "linear-gradient(180deg, #34d399 0%, #10b981 100%)",
        "cta_ledge": "#047857",
        "cta_label": "▶ Start Fluency Assessment",
        "accent_primary": "#0f172a",
        "accent_secondary": "#047857",
        "card_radius": "14px",
        "ledge_px": "3px",
        "font_css": "'Plus Jakarta Sans', 'Noto Sans Telugu', sans-serif",
        "strip_title_a": f"{cls} Academic",
        "strip_title_b": "Mastery Pillars",
        "strip_sub": "Focused reading speed, pronunciation precision, and board-level comprehension.",
        "strip_nav": "reading_topics",
        "tiles": tiles,
        "island_idx": 3,
        "show_stars": False,
        "dark_hero": True,
    }


def render_class_dashboard_unified(student: Dict[str, Any], cls: str) -> None:
    """Render the unified 4-band age-calibrated dashboard for LKG through Class 10."""
    is_guest = bool(st.session_state.get("is_guest_preview", False))
    cur_lang = str(st.session_state.get("selected_language") or "Telugu")
    if cur_lang not in ("Telugu", "English"):
        cur_lang = "Telugu"

    prof = cc.get_class_profile(cls)
    cfg = _band_config(cls, cur_lang)
    dark_hero = bool(cfg.get("dark_hero", False))
    safe_name = _html.escape(str(student.get("name") or "Learner"))
    summary = student.get("summary") or {}
    completed_cnt = int(summary.get("completed_assessments") or 0)
    avg_acc = float(summary.get("avg_accuracy") or 0.0)
    avg_wpm = int(summary.get("avg_wpm") or 0)
    streak_days = int(summary.get("streak_days") or 0)
    target_wpm = prof["wpm_te"] if cur_lang == "Telugu" else prof["wpm_en"]

    # Assets
    logo_uri = _get_robot_logo_uri()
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
    import akshara_design_system as ds
    _theme_obj = ds.get_class_visual_theme(cls)
    hero_art_uri = _theme_obj.get("img_uri") or (island_uris[cfg["island_idx"]] if cfg["island_idx"] < len(island_uris) else "")

    # Shared Floating White Pill Navigation
    nav_items = [
        ("Home", "student_dashboard", nav_icons["home"]),
        ("Phonics", "akshara_phonics_lab", nav_icons["letters"]),
        ("Stories", "stories_world", nav_icons["stories"]),
        ("Games", "learning_games", nav_icons["games"]),
        ("Rhymes", "music_rhymes", nav_icons["rhymes"]),
        ("Teacher", "teacher_dashboard", nav_icons["teacher"]),
        ("Parent", "parent_dashboard", nav_icons["parent"]),
        ("Help", "help_guide", nav_icons["help"]),
    ]
    desk_nav_html = []
    mob_nav_html = []
    for lbl, scr, ico_u in nav_items:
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

    # Sibling class switcher pills
    sib_html = []
    for sc in cfg["siblings"]:
        sc_cls = "cd-sw-pill cd-sw-on" if sc == cls else "cd-sw-pill"
        sib_html.append(
            f'<a href="{_build_href(is_guest, nav="class_dashboard", cls=sc)}" target="_self" class="{sc_cls}">{_html.escape(sc)}</a>'
        )

    # Interactive preview strip tiles
    strip_href = _build_href(is_guest, nav=cfg["strip_nav"], cls=cls)
    tile_colors = [
        ("#e0f2fe", "#0284c7", "#0c4a6e"),
        ("#fef3c7", "#d97706", "#78350f"),
        ("#dcfce7", "#059669", "#064e3b"),
        ("#ede9fe", "#7c3aed", "#4c1d95"),
        ("#fce7f3", "#db2777", "#831843"),
        ("#ffedd5", "#ea580c", "#7c2d12"),
    ]
    tiles_html = []
    for i, t_lbl in enumerate(cfg["tiles"]):
        tb, tl, tf = tile_colors[i % len(tile_colors)]
        sc_cls = "ak-te-script" if cur_lang == "Telugu" else ""
        tiles_html.append(
            f'<a href="{strip_href}" target="_self" class="cd-tile {sc_cls}" '
            f'style="background:{tb};color:{tf};border-color:{tl};box-shadow:0 4px 0 {tl};">'
            f'{_html.escape(t_lbl)}</a>'
        )

    # Module cards — strictly preserving _dashboard_modules_for_stage(stage, cls) & canonical Voicebox companions
    mods = prof["dashboard_modules"]
    voice_by_screen = {
        "akshara_phonics_lab": ("🎙️ Sushma Voice", "#fce7f3", "#9d174d", act_uris[0] if len(act_uris) > 0 else ""),
        "stories_world": ("🎙️ Hema Voice", "#fef3c7", "#92400e", act_uris[1] if len(act_uris) > 1 else ""),
        "music_rhymes": ("🎙️ Chirag Voice", "#cffafe", "#155e75", act_uris[3] if len(act_uris) > 3 else ""),
        "spelling_practice": ("🎙️ Manideep Voice", "#d1fae5", "#065f46", act_uris[2] if len(act_uris) > 2 else ""),
        "reading_topics": ("🎙️ Manideep Voice", "#e0e7ff", "#3730a3", hero_art_uri),
        "reading_assessment": ("🎙️ Manideep Voice", "#ffe4e6", "#9f1239", trust_uris[0] if len(trust_uris) > 0 else ""),
    }
    card_palettes = [
        ("#f0f9ff", "#bae6fd", "#0284c7"),
        ("#fffbeb", "#fde68a", "#d97706"),
        ("#ecfdf5", "#a7f3d0", "#059669"),
        ("#fdf2f8", "#fbcfe8", "#db2777"),
        ("#eef2ff", "#c7d2fe", "#4f46e5"),
        ("#ecfeff", "#a5f3fc", "#0891b2"),
    ]
    cards_html = []
    for idx, m in enumerate(mods):
        scr = m["screen"]
        v_lbl, v_bg, v_fg, c_img = voice_by_screen.get(
            scr, ("🎙️ AksharaMitra", "#f1f5f9", "#0f3a7d", "")
        )
        if cfg["band"] in ("group_c_middle", "group_d_senior"):
            c_bg = "#ffffff"
            c_frame = "#cbd5e1"
            c_ledge = m.get("color") or cfg["accent_primary"]
        else:
            c_bg, c_frame, c_ledge = card_palettes[idx % len(card_palettes)]
        m_href = _build_href(is_guest, nav=scr, cls=cls)
        if cfg["band"] in ("group_c_middle", "group_d_senior"):
            stage_html = (
                f'<div class="cd-card-ico-hdr" style="border-left:5px solid {c_ledge};">'
                f'<span class="cd-card-emoji-sm">{m["icon"]}</span>'
                f'<span class="cd-voice-pill" style="background:{v_bg};color:{v_fg};">{v_lbl}</span>'
                f'</div>'
            )
        else:
            art = (
                f'<img src="{c_img}" alt="{_html.escape(m["title"])}" class="cd-card-img" />'
                if c_img
                else f'<div class="cd-card-emoji-lg">{m["icon"]}</div>'
            )
            stage_html = f'<div class="cd-card-stage">{art}</div>'

        voice_inline = (
            ""
            if cfg["band"] in ("group_c_middle", "group_d_senior")
            else f'<span class="cd-voice-pill" style="background:{v_bg};color:{v_fg};margin-bottom:6px;">{v_lbl}</span>'
        )
        cards_html.append(
            f'<a href="{m_href}" target="_self" class="cd-card" '
            f'style="background:{c_bg};border-color:{c_frame};box-shadow:0 {cfg["ledge_px"]} 0 {c_ledge}, 0 12px 24px -14px rgba(15,23,42,0.16);">'
            f'{stage_html}'
            f'<div class="cd-card-body">'
            f'{voice_inline}'
            f'<div class="cd-card-title">{_html.escape(m["title"])}</div>'
            f'<div class="cd-card-desc">{_html.escape(m["desc"])}</div>'
            f'<span class="cd-open-btn" style="background:{c_ledge};">Open {m["icon"]} &rarr;</span>'
            f'</div>'
            f'</a>'
        )

    # Real dynamic progress readout (zero fabricated stats)
    if completed_cnt > 0:
        stat_text = f"{completed_cnt} Done • {avg_acc:.0f}% Acc • {avg_wpm} WPM • {streak_days}d Streak"
    else:
        stat_text = "Ready for your first reading session!"
    stars_html = "".join("⭐" if i < min(5, completed_cnt) else "☆" for i in range(5))

    # URLs
    te_href = _build_href(is_guest, nav="class_dashboard", cls=cls, lang="Telugu")
    en_href = _build_href(is_guest, nav="class_dashboard", cls=cls, lang="English")
    all_cls_href = _build_href(is_guest, nav="class_picker")
    home_href = _build_href(is_guest, nav="student_dashboard")
    acct_href = _build_href(is_guest, nav="my_account")
    quick_read_href = _build_href(is_guest, nav="class_dashboard", cls=cls, quick_read=True)
    parent_href = _build_href(is_guest, nav="parent_dashboard")
    help_href = _build_href(is_guest, nav="help_guide")
    topics_href = _build_href(is_guest, nav="reading_topics", cls=cls)

    te_cls = "ak-lang-btn ak-lang-active" if cur_lang == "Telugu" else "ak-lang-btn"
    en_cls = "ak-lang-btn ak-lang-active" if cur_lang == "English" else "ak-lang-btn"
    hero_txt_cls = "cd-hero-dark" if dark_hero else "cd-hero-light"
    cta_fg = "#0f172a" if dark_hero else "#ffffff"
    logo_img = f'<img src="{logo_uri}" alt="AksharaMitra" class="ak-brand-logo" />' if logo_uri else ""
    footer_logo_img = f'<img src="{logo_uri}" alt="AksharaMitra" class="ak-ftr-logo" />' if logo_uri else ""

    css = f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Lobster+Two:ital,wght@0,700;1,700&family=Plus+Jakarta+Sans:wght@500;600;700;800&family=Noto+Sans+Telugu:wght@500;700;800&display=swap');

    header[data-testid="stHeader"],
    section[data-testid="stSidebar"],
    div[data-testid="collapsedControl"],
    div[data-testid="stSidebarCollapsedControl"],
    .st-key-c1_pill_nav,
    .ak-default-footer,
    [data-testid="stFooter"] {{
        display: none !important;
    }}
    .block-container,
    section.main > div.block-container,
    [data-testid="stMainBlockContainer"] {{
        padding: 0 !important;
        margin: 0 !important;
        max-width: 100% !important;
    }}
    [data-testid="stVerticalBlock"] {{ gap: 0 !important; }}

    .cd-shell {{
        width: 100%;
        min-height: 100vh;
        background: {cfg['bg']};
        font-family: {cfg['font_css']} !important;
        color: {cfg['accent_primary']};
        display: flex;
        flex-direction: column;
        overflow-x: hidden;
    }}
    .cd-shell h1, .cd-shell h2, .cd-shell h3, .cd-shell p, .cd-shell a, .cd-shell span, .cd-shell div {{
        font-family: {cfg['font_css']} !important;
    }}
    .ak-brand-name, .ak-brand-name span, .ak-brand-sub, .ak-brand-sub span, .ak-nav-lbl {{
        font-family: 'Lobster Two', 'Noto Sans Telugu', cursive !important;
    }}
    .ak-te-script {{
        font-family: 'Noto Sans Telugu', 'Plus Jakarta Sans', sans-serif !important;
    }}
    .ak-c-blue {{ color: #0f3a7d !important; }}
    .ak-c-or   {{ color: #ea580c !important; }}
    .cd-shell a {{ text-decoration: none !important; }}
    .cd-shell a:focus-visible, .cd-shell summary:focus-visible {{
        outline: 3px solid #634bf5 !important;
        outline-offset: 2px !important;
    }}

    /* Shared Single-Row Floating White Pill Header */
    .ak-top-wrap {{
        width: 100%; max-width: 1320px; margin: 0 auto; padding: 10px 18px 0 18px;
        box-sizing: border-box; position: sticky; top: 0; z-index: 100;
    }}
    .ak-pill-header {{
        background: rgba(255,255,255,0.96); backdrop-filter: blur(10px);
        border: 1.5px solid #e2e8f0; border-radius: 999px; padding: 6px 16px;
        box-shadow: 0 8px 26px -10px rgba(15,58,125,0.16);
        display: flex; align-items: center; justify-content: space-between;
        flex-wrap: nowrap; gap: 10px;
    }}
    .ak-brand-group {{ display:flex; align-items:center; gap:9px; flex-shrink:0; }}
    .ak-brand-logo {{ width:38px; height:38px; border-radius:11px; object-fit:contain; box-shadow:0 3px 10px rgba(15,58,125,0.18); }}
    .ak-brand-name {{ font-size:1.38rem; font-weight:700; line-height:1.05; white-space:nowrap; }}
    .ak-brand-te {{ color:#ea580c; font-size:0.88rem; font-weight:700; }}
    .ak-brand-sub {{ font-size:0.82rem; font-weight:700; white-space:nowrap; }}
    .ak-desk-nav {{ display:flex; align-items:center; gap:2px; flex-wrap:nowrap; justify-content:center; }}
    .ak-nav-pill {{
        display:inline-flex; flex-direction:column; align-items:center; justify-content:center;
        gap:2px; padding:4px 9px; border-radius:16px; transition:all 0.2s ease;
        white-space:nowrap; min-width:54px;
    }}
    .ak-nav-ico {{ width:22px; height:22px; object-fit:contain; border-radius:6px; transition:transform 0.2s ease; }}
    .ak-nav-lbl {{ font-size:0.88rem; font-weight:700; line-height:1.05; }}
    .ak-nav-pill:nth-child(odd) .ak-nav-lbl {{ color:#0f3a7d; }}
    .ak-nav-pill:nth-child(even) .ak-nav-lbl {{ color:#ea580c; }}
    .ak-nav-pill:hover {{ background:#fff7ed; transform:translateY(-2px); }}
    .ak-header-right {{ display:flex; align-items:center; gap:7px; flex-shrink:0; }}
    .ak-cls-badge {{
        background:#d1fae5; color:#065f46 !important; border:1.5px solid #6ee7b7;
        border-radius:999px; padding:5px 12px; font-size:0.88rem; font-weight:700;
        white-space:nowrap; box-shadow:0 3px 0 #10b981;
    }}
    .ak-lang-toggle {{
        display:inline-flex; background:#f1f5f9; border:1.5px solid #cbd5e1;
        border-radius:999px; padding:2px; gap:2px;
    }}
    .ak-lang-btn {{ padding:4px 10px; border-radius:999px; font-size:0.82rem; font-weight:700; color:#0f3a7d; white-space:nowrap; }}
    .ak-lang-active {{ background:linear-gradient(135deg,#634bf5,#4f46e5); color:#ffffff !important; }}
    .ak-acct-btn {{
        width:34px; height:34px; border-radius:999px; background:#fff7ed; border:1.5px solid #fdba74;
        display:inline-flex; align-items:center; justify-content:center; font-size:1rem;
        box-shadow:0 3px 0 #ea580c;
    }}
    .ak-mob-menu {{ display:none; position:relative; }}
    .ak-mob-menu summary {{
        list-style:none; cursor:pointer; width:38px; height:38px; border-radius:12px;
        background:#f1f5f9; display:flex; align-items:center; justify-content:center;
        font-size:1.25rem; color:#0f3a7d;
    }}
    .ak-mob-menu summary::-webkit-details-marker {{ display:none; }}
    .ak-mob-drawer {{
        position:absolute; right:0; top:46px; width:230px; background:#ffffff;
        border:2px solid #e2e8f0; border-radius:20px; padding:10px;
        box-shadow:0 18px 40px rgba(15,58,125,0.22); display:flex; flex-direction:column; gap:4px; z-index:200;
    }}
    .ak-mob-link {{ display:flex; align-items:center; gap:10px; padding:8px 12px; border-radius:12px; color:#0f3a7d; font-size:0.95rem; font-weight:700; }}
    .ak-mob-link:hover {{ background:#fff7ed; }}

    /* Main Container & Hero */
    .cd-main {{ width:100%; max-width:1240px; margin:18px auto 34px auto; padding:0 20px; box-sizing:border-box; flex:1; }}
    .cd-hero {{
        background: {cfg['hero_bg']};
        border: 3px solid {cfg['hero_border']};
        border-radius: {cfg['card_radius']};
        padding: 26px 32px;
        display: grid;
        grid-template-columns: 1.4fr 0.9fr;
        align-items: center;
        gap: 24px;
        box-shadow: 0 {cfg['ledge_px']} 0 {cfg['hero_ledge']}, 0 20px 38px -16px rgba(15,23,42,0.2);
    }}
    .cd-hero-badge {{
        display:inline-flex; align-items:center; gap:6px;
        background: rgba(255,255,255,0.95); color:{cfg['accent_secondary']} !important;
        border:1.5px solid #cbd5e1; border-radius:999px; padding:5px 14px;
        font-size:0.84rem; font-weight:800; margin-bottom:10px;
    }}
    .cd-hero-title {{ margin:4px 0 8px 0; font-size:clamp(1.85rem, 3vw, 2.55rem); line-height:1.14; font-weight:800; }}
    .cd-hero-light .cd-hero-title {{ color:#0f3a7d; }}
    .cd-hero-dark .cd-hero-title {{ color:#ffffff !important; }}
    .cd-hero-focus {{ margin:0 0 16px 0; font-size:1.06rem; line-height:1.42; }}
    .cd-hero-light .cd-hero-focus {{ color:#334155; }}
    .cd-hero-dark .cd-hero-focus {{ color:#e2e8f0 !important; }}
    .cd-hero-actions {{ display:flex; flex-wrap:wrap; align-items:center; gap:10px; margin-bottom:14px; }}
    .cd-cta-primary {{
        display:inline-flex; align-items:center; gap:8px;
        background:{cfg['cta_bg']}; color:{cta_fg} !important;
        border-radius:999px; padding:11px 22px; font-size:1.06rem; font-weight:800;
        box-shadow:0 5px 0 {cfg['cta_ledge']};
        transition:transform 0.16s ease;
    }}
    .cd-cta-primary:hover {{ transform:translateY(-2px); }}
    .cd-sw-group {{
        display:inline-flex; align-items:center; gap:4px;
        background:rgba(255,255,255,0.94); border:1.5px solid #cbd5e1; border-radius:999px; padding:3px;
    }}
    .cd-sw-pill {{ padding:5px 12px; border-radius:999px; font-size:0.88rem; font-weight:700; color:#0f3a7d !important; white-space:nowrap; }}
    .cd-sw-on {{ background:{cfg['accent_primary']}; color:#ffffff !important; }}
    .cd-all-cls-btn {{
        display:inline-flex; align-items:center; gap:5px; background:#ffffff;
        color:#0f3a7d !important; border:1.5px solid #93c5fd; border-radius:999px;
        padding:7px 14px; font-size:0.88rem; font-weight:700;
    }}
    .cd-meta-row {{ display:flex; flex-wrap:wrap; gap:10px; }}
    .cd-stat-chip {{
        background:rgba(255,255,255,0.94); border:1.5px solid #cbd5e1; border-radius:14px;
        padding:6px 12px; font-size:0.86rem; color:#0f172a !important; font-weight:700;
    }}
    .cd-hero-art-wrap {{
        background:rgba(255,255,255,0.88); border:2px solid rgba(255,255,255,0.95);
        border-radius:20px; padding:10px; box-shadow:0 12px 24px -10px rgba(15,23,42,0.22);
    }}
    .cd-hero-art {{ width:100%; height:200px; object-fit:cover; border-radius:14px; display:block; }}
    .cd-prog-bar {{
        margin-top:8px; background:#ffffff; border-radius:12px; padding:8px 12px;
        display:flex; align-items:center; justify-content:space-between; gap:8px;
        border:1.5px solid #e2e8f0; color:#0f172a; font-size:0.86rem; font-weight:700;
    }}

    /* Preview / Track Ribbon */
    .cd-ribbon {{
        margin-top:20px; background:#ffffff; border:2px solid #e2e8f0;
        border-radius:{cfg['card_radius']}; padding:16px 22px;
        box-shadow:0 4px 0 #cbd5e1;
    }}
    .cd-ribbon-head {{ display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:8px; margin-bottom:12px; }}
    .cd-ribbon-title {{ font-size:1.34rem; font-weight:800; }}
    .cd-ribbon-sub {{ font-size:0.92rem; color:#475569; }}
    .cd-tiles-row {{ display:flex; flex-wrap:wrap; gap:9px; }}
    .cd-tile {{
        padding:9px 15px; border-radius:14px; border:2px solid;
        font-size:1.02rem; font-weight:800; transition:transform 0.16s ease;
    }}
    .cd-tile:hover {{ transform:translateY(-3px); }}

    /* Module Grid */
    .cd-sec-head {{ margin:26px 0 14px 0; text-align:center; }}
    .cd-sec-title {{ margin:0; font-size:clamp(1.55rem, 2.5vw, 2.05rem); font-weight:800; }}
    .cd-sec-sub {{ margin:4px 0 0 0; font-size:0.98rem; color:#475569; }}
    .cd-grid {{ display:grid; grid-template-columns:repeat(3, minmax(0, 1fr)); gap:18px; }}
    .cd-card {{
        border:2.5px solid; border-radius:{cfg['card_radius']}; padding:14px;
        display:flex; flex-direction:column; transition:transform 0.18s ease;
    }}
    .cd-card:hover {{ transform:translateY(-4px); }}
    .cd-card-stage {{
        background:#ffffff; border-radius:16px; height:142px; overflow:hidden;
        display:flex; align-items:center; justify-content:center; border:1px solid rgba(15,23,42,0.08);
    }}
    .cd-card-img {{ width:100%; height:100%; object-fit:cover; display:block; }}
    .cd-card-emoji-lg {{ font-size:3rem; }}
    .cd-card-ico-hdr {{
        display:flex; align-items:center; justify-content:space-between;
        background:#f8fafc; border-radius:10px; padding:10px 12px; margin-bottom:10px;
    }}
    .cd-card-emoji-sm {{ font-size:1.85rem; }}
    .cd-card-body {{ padding:10px 4px 2px 4px; display:flex; flex-direction:column; flex:1; }}
    .cd-voice-pill {{
        align-self:flex-start; padding:3px 10px; border-radius:999px;
        font-size:0.78rem; font-weight:700;
    }}
    .cd-card-title {{ font-size:1.22rem; font-weight:800; color:#0f172a; margin-bottom:4px; line-height:1.2; }}
    .cd-card-desc {{ font-size:0.9rem; color:#475569; line-height:1.38; margin-bottom:12px; flex:1; }}
    .cd-open-btn {{
        display:inline-flex; align-items:center; justify-content:center; width:100%;
        padding:9px 14px; border-radius:12px; color:#ffffff !important;
        font-size:0.96rem; font-weight:800; box-sizing:border-box;
    }}

    /* Footer */
    .ak-footer {{ background:#0b254f; color:#e2e8f0; padding:26px 24px 18px 24px; margin-top:auto; }}
    .ak-ftr-inner {{ max-width:1200px; margin:0 auto; display:grid; grid-template-columns:1.4fr 1fr 1fr 1fr; gap:20px; }}
    .ak-ftr-logo {{ width:38px; height:38px; border-radius:10px; object-fit:contain; }}
    .ak-ftr-h {{ color:#fb923c !important; font-size:1.05rem; font-weight:800; margin-bottom:8px; }}
    .ak-ftr-link {{ display:block; color:#cbd5e1 !important; font-size:0.9rem; margin-bottom:5px; }}
    .ak-ftr-link:hover {{ color:#ffffff !important; }}
    .ak-ftr-bot {{ max-width:1200px; margin:16px auto 0 auto; padding-top:12px; border-top:1px solid rgba(255,255,255,0.14); text-align:center; font-size:0.84rem; color:#94a3b8; }}

    @media (max-width: 1099px) {{
        .ak-desk-nav {{ display:none; }}
        .ak-mob-menu {{ display:block; }}
        .cd-hero {{ grid-template-columns:1fr; padding:20px; }}
        .cd-grid {{ grid-template-columns:repeat(2, minmax(0, 1fr)); }}
        .ak-ftr-inner {{ grid-template-columns:repeat(2, minmax(0, 1fr)); }}
    }}
    @media (max-width: 680px) {{
        .ak-top-wrap {{ padding:8px 10px 0 10px; }}
        .ak-brand-sub, .ak-cls-badge {{ display:none; }}
        .cd-main {{ padding:0 12px; margin-top:12px; }}
        .cd-grid {{ grid-template-columns:1fr; }}
        .ak-ftr-inner {{ grid-template-columns:1fr; }}
    }}
    </style>
    """

    html_body = f"""
    <div class="cd-shell {cfg['theme_cls']}">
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

      <main class="cd-main">
        <section class="cd-hero {hero_txt_cls}" aria-label="{_html.escape(cls)} Dashboard Hero">
          <div>
            <div class="cd-hero-badge">🎓 {_html.escape(cls.upper())} &bull; {_html.escape(prof['age'].upper())} &bull; {_html.escape(cfg['world_name'])}</div>
            <h1 class="cd-hero-title">Hello {safe_name}! Ready for {_html.escape(cls)} ({_html.escape(cur_lang)})</h1>
            <p class="cd-hero-focus">Focus: <span class="ak-te-script">{_html.escape(prof['focus'])}</span></p>
            <div class="cd-hero-actions">
              <a href="{quick_read_href}" target="_self" class="cd-cta-primary">{cfg['cta_label']}</a>
              <div class="cd-sw-group" aria-label="Nearby class switcher">
                {"".join(sib_html)}
              </div>
              <a href="{all_cls_href}" target="_self" class="cd-all-cls-btn">🔄 All Classes</a>
            </div>
            <div class="cd-meta-row">
              <span class="cd-stat-chip">📚 500 Items (200 Passages • 100 Stories • 100 Poems • 100 Words)</span>
              <span class="cd-stat-chip">🎯 Target: {target_wpm} WPM ({_html.escape(cur_lang)})</span>
            </div>
          </div>
          <div class="cd-hero-art-wrap">
            {f'<img src="{hero_art_uri}" alt="{_html.escape(cls)} Learning Space" class="cd-hero-art" />' if hero_art_uri else ''}
            <div class="cd-prog-bar">
              <span>{stars_html if cfg['show_stars'] else '📊 Progress'}</span>
              <span style="color:#ea580c;">{_html.escape(stat_text)}</span>
            </div>
          </div>
        </section>

        <section class="cd-ribbon" aria-label="Curriculum quick preview">
          <div class="cd-ribbon-head">
            <div class="cd-ribbon-title">
              <span style="color:{cfg['accent_primary']};">{_html.escape(cfg['strip_title_a'])}</span>
              <span style="color:{cfg['accent_secondary']};"> {_html.escape(cfg['strip_title_b'])}</span>
            </div>
            <div class="cd-ribbon-sub">{_html.escape(cfg['strip_sub'])}</div>
          </div>
          <div class="cd-tiles-row">{"".join(tiles_html)}</div>
        </section>

        <div class="cd-sec-head">
          <h2 class="cd-sec-title">
            <span style="color:{cfg['accent_primary']};">{_html.escape(cls)}</span>
            <span style="color:{cfg['accent_secondary']};"> Learning Modules</span>
          </h2>
          <p class="cd-sec-sub">Select any module below to practice with your AksharaMitra Voicebox companions</p>
        </div>

        <section class="cd-grid" aria-label="{_html.escape(cls)} Learning Modules">
          {"".join(cards_html)}
        </section>
      </main>

      <footer class="ak-footer">
        <div class="ak-ftr-inner">
          <div>
            <div style="display:flex;align-items:center;gap:10px;margin-bottom:8px;">
              {footer_logo_img}
              <span style="font-size:1.25rem;color:#ffffff;">AksharaMitra &bull; <span class="ak-te-script" style="color:#fb923c;">అక్షరమిత్ర</span></span>
            </div>
            <div style="font-size:0.88rem;color:#cbd5e1;line-height:1.45;">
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
          &copy; 2026 SHR Trinity &bull; AksharaMitra (అక్షరమిత్ర) &bull; aksharamitra.shrtrinity.io
        </div>
      </footer>
    </div>
    """

    clean_html = "\n".join(line.strip() for line in (css + html_body).splitlines() if line.strip())
    st.html(clean_html)
