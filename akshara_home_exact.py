"""
AksharaMitra — Approved Hybrid Student Main Page
Combines:
- TOP: New Floating Rounded White Pill Navigation Header (Lingokids tokens, single-row
  desktop nav + single mobile drawer, dynamic Class pill, segmented Telugu|English toggle,
  Account pill, WCAG 2.2 AA focus-visible).
- BELOW HEADER: Exact previous Reading Island Homepage (orange-bordered animated Hero,
  4-icon Trust Strip, 4 orange-highlighted Reading Island cards with all 14 classes,
  exact orange wave Fun Activities band, Golden-Sand Adventure banner with zooming sun,
  and full 4-column Midnight Navy Footer).
"""
from __future__ import annotations

import base64
from io import BytesIO
import html as _html
import os
from urllib.parse import quote_plus
import streamlit as st


_BASE_DIR = os.path.dirname(os.path.abspath(__file__))


@st.cache_data(show_spinner=False)
def _asset_uri(rel_path: str) -> str:
    fp = os.path.join(_BASE_DIR, rel_path)
    if not os.path.exists(fp):
        return ""
    try:
        from PIL import Image
        img = Image.open(fp)
        buf = BytesIO()
        img.save(buf, format="WEBP", quality=88, method=4)
        return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode("utf-8")
    except Exception:
        with open(fp, "rb") as f:
            ext = os.path.splitext(fp)[1].lower().lstrip(".") or "png"
            mime = "image/jpeg" if ext in ("jpg", "jpeg") else f"image/{ext}"
            return f"data:{mime};base64," + base64.b64encode(f.read()).decode("utf-8")


def _build_href(is_guest: bool, nav: str = "", cls: str = "", lang: str = "") -> str:
    params = []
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
    return "?" + "&".join(params) if params else "?"


def render_exact_student_home(
    curr_cls: str,
    curr_lang: str,
    safe_name: str,
    is_new_user: bool,
    logo_uri: str,
    reading_progress_pct: float = 0.0,
    streak_days: int = 0,
    available_stars: int = 0,
    completed_assessments: int = 0,
) -> None:
    """Render the approved Floating Pill Header + Exact Previous Reading Island Homepage."""
    is_guest = bool(st.session_state.get("is_guest_preview", False))

    import akshara_animated_scenes as _anim

    hero_uri = _anim.get_hero_island_uri()
    bottom_uri = _anim.get_bottom_cta_uri()
    mini_deco_uri = _asset_uri(os.path.join("static", "homescreen", "mini_island_deco.png"))
    orange_wave_uri = _asset_uri(os.path.join("static", "homescreen", "orange_wave_top.png"))
    trust_uris = [_asset_uri(os.path.join("static", "homescreen", f"trust_{i}.png")) for i in range(1, 5)]
    prog_uris = _anim.get_island_card_uris()
    act_uris = _anim.get_activity_card_uris()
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

    # Single unified navigation with illustrated icons above each calligraphy label
    nav_items = [
        ("Home", "student_dashboard", nav_icons["home"], True),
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
        aria_cur = ' aria-current="page"' if is_act else ""
        cls_d = "ak-nav-pill ak-nav-pill-active" if is_act else "ak-nav-pill"
        ico_tag = f'<img src="{ico_u}" alt="" class="ak-nav-ico" />' if ico_u else ""
        desk_nav_html.append(
            f'<a href="{href}" target="_self" class="{cls_d}"{aria_cur}>{ico_tag}<span class="ak-nav-lbl">{lbl}</span></a>'
        )
        mob_nav_html.append(
            f'<a href="{href}" target="_self" class="ak-mob-link"{aria_cur}>{ico_tag}<span>{lbl}</span></a>'
        )
    for extra_lbl, extra_scr in [
        ("Class Dashboard", "class_dashboard"),
        ("Reading Topics", "reading_topics"),
        ("My Account", "my_account"),
    ]:
        mob_nav_html.append(
            f'<a href="{_build_href(is_guest, nav=extra_scr)}" target="_self" class="ak-mob-link">{extra_lbl}</a>'
        )

    # Reading Islands — 4 Colorful Outer Layer Cards (Peach, Mint, Gold, Sky-Violet) with Two-Tone Blue+Orange Titles
    programs = [
        ("Pre-Primary –", "UKG", prog_uris[0], ["Pre-Primary", "Nursery", "LKG", "UKG"], "ak-island-peach"),
        ("Classes", "1 – 2", prog_uris[1], ["Class 1", "Class 2"], "ak-island-mint"),
        ("Classes", "3 – 5", prog_uris[2], ["Class 3", "Class 4", "Class 5"], "ak-island-gold"),
        ("Classes", "6 – 10", prog_uris[3], ["Class 6", "Class 7", "Class 8", "Class 9", "Class 10"], "ak-island-lilac"),
    ]
    island_cards_html = []
    for p_blue, p_or, p_img, p_classes, color_cls in programs:
        p_title = f"{p_blue} {p_or}"
        is_band_active = curr_cls in p_classes
        card_cls = f"ak-island-card {color_cls} ak-island-card-active" if is_band_active else f"ak-island-card {color_cls}"
        chips_html = []
        for c_name in p_classes:
            short_lbl = (
                "Pre-P" if c_name == "Pre-Primary"
                else ("Nurs" if c_name == "Nursery" else c_name)
            )
            chip_cls = "ak-cls-chip ak-cls-chip-on" if curr_cls == c_name else "ak-cls-chip"
            c_href = _build_href(is_guest, nav="class_dashboard", cls=c_name)
            chips_html.append(
                f'<a href="{c_href}" target="_self" class="{chip_cls}" title="{_html.escape(c_name)}">{_html.escape(short_lbl)}</a>'
            )
        exp_target_cls = curr_cls if is_band_active else p_classes[0]
        exp_href = _build_href(is_guest, nav="class_dashboard", cls=exp_target_cls)
        exp_cls = "ak-explore-btn ak-explore-btn-active" if is_band_active else "ak-explore-btn"
        island_cards_html.append(
            f'<div class="{card_cls}">'
            f'<div class="ak-island-stage">'
            f'<img src="{p_img}" alt="{_html.escape(p_title)}" class="ak-island-img" />'
            f'</div>'
            f'<div class="ak-island-title"><span class="ak-c-blue">{_html.escape(p_blue)}</span> <span class="ak-c-or">{_html.escape(p_or)}</span></div>'
            f'<div class="ak-chip-row">{"".join(chips_html)}</div>'
            f'<a href="{exp_href}" target="_self" class="{exp_cls}">Explore &rarr;</a>'
            f'</div>'
        )

    # Fun Activities — 4 Crisp White Cards on Exact Orange Wave Band with Two-Tone Blue+Orange Titles
    activities = [
        (act_uris[0], "Letters &amp;", "Phonics", "akshara_phonics_lab"),
        (act_uris[1], "Story", "World", "stories_world"),
        (act_uris[2], "Fun", "Games", "learning_games"),
        (act_uris[3], "Music &amp;", "Rhymes", "music_rhymes"),
    ]
    act_cards_html = []
    for a_img, a_blue, a_or, a_scr in activities:
        a_href = _build_href(is_guest, nav=a_scr)
        act_cards_html.append(
            f'<a href="{a_href}" target="_self" class="ak-act-card">'
            f'<div class="ak-act-stage"><img src="{a_img}" alt="{a_blue} {a_or}" class="ak-act-img" /></div>'
            f'<div class="ak-act-title"><span class="ak-c-blue">{a_blue}</span> <span class="ak-c-or">{a_or}</span></div>'
            f'</a>'
        )

    # URLs
    te_href = _build_href(is_guest, lang="Telugu")
    en_href = _build_href(is_guest, lang="English")
    cls_href = _build_href(is_guest, nav="class_picker")
    acct_href = _build_href(is_guest, nav="my_account")
    topics_href = _build_href(is_guest, nav="reading_topics")
    start_href = _build_href(is_guest, nav="reading_assessment")
    dash_href = _build_href(is_guest, nav="class_dashboard")
    parent_href = _build_href(is_guest, nav="parent_dashboard")
    help_href = _build_href(is_guest, nav="help_guide")

    te_cls = "ak-lang-btn ak-lang-active" if curr_lang == "Telugu" else "ak-lang-btn"
    en_cls = "ak-lang-btn ak-lang-active" if curr_lang == "English" else "ak-lang-btn"
    te_chk = "true" if curr_lang == "Telugu" else "false"
    en_chk = "true" if curr_lang == "English" else "false"
    sr_new = "Your reading journey starts here!" if is_new_user else ""

    logo_img = f'<img src="{logo_uri}" alt="AksharaMitra" class="ak-brand-logo" />' if logo_uri else ""
    footer_logo_img = f'<img src="{logo_uri}" alt="AksharaMitra" class="ak-ftr-logo" />' if logo_uri else ""
    mini_deco_tag = f'<img src="{mini_deco_uri}" alt="" class="ak-mini-deco" />' if mini_deco_uri else ""

    css = f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Lobster+Two:ital,wght@0,700;1,700&family=Nunito:wght@500;700;800;900&family=Noto+Sans+Telugu:wght@500;700;800&display=swap');

    /* Hide default Streamlit chrome ONLY on Student Main Page */
    header[data-testid="stHeader"],
    section[data-testid="stSidebar"],
    div[data-testid="collapsedControl"],
    div[data-testid="stSidebarCollapsedControl"],
    .st-key-c1_pill_nav,
    .ak-default-footer,
    [data-testid="stFooter"] {{
        display: none !important;
    }}
    .stApp {{
        background: #f4f8fc !important;
    }}
    .block-container,
    section.main > div.block-container,
    [data-testid="stMainBlockContainer"] {{
        padding: 0 !important;
        margin: 0 !important;
        max-width: 100% !important;
    }}
    [data-testid="stVerticalBlock"] {{
        gap: 0 !important;
    }}

    .ak-exact-shell {{
        width: 100%;
        min-height: 100vh;
        background: #f4f8fc;
        font-family: 'Lobster Two', 'Noto Sans Telugu', cursive !important;
        color: #0f3a7d;
        display: flex;
        flex-direction: column;
        overflow-x: hidden;
    }}
    /* Force Style 5 Lobster Two Calligraphy on EVERY text element on the homepage (overrides global Fredoka !important) */
    .ak-exact-shell h1,
    .ak-exact-shell h2,
    .ak-exact-shell h3,
    .ak-exact-shell p,
    .ak-exact-shell a,
    .ak-exact-shell span,
    .ak-exact-shell div {{
        font-family: 'Lobster Two', 'Noto Sans Telugu', cursive !important;
    }}
    .ak-te-script {{
        font-family: 'Noto Sans Telugu', 'Nunito', sans-serif !important;
    }}
    .ak-c-blue {{ color: #0f3a7d !important; }}
    .ak-c-or   {{ color: #ea580c !important; }}
    .ak-c-gold {{ color: #fef08a !important; }}
    .ak-exact-shell a {{
        text-decoration: none !important;
    }}
    .ak-exact-shell a:focus-visible,
    .ak-exact-shell summary:focus-visible {{
        outline: 3px solid #634bf5 !important;
        outline-offset: 2px !important;
    }}

    /* 1. PREMIUM SINGLE-ROW FLOATING PILL HEADER BAR (Zero Wrapping, Balanced Luxury Proportions) */
    .ak-top-wrap {{
        width: 100%;
        max-width: 1320px;
        margin: 0 auto;
        padding: 10px 18px 0 18px;
        box-sizing: border-box;
        position: sticky;
        top: 0;
        z-index: 100;
    }}
    .ak-pill-header {{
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
    }}
    .ak-brand-group {{
        display: flex;
        align-items: center;
        gap: 9px;
        flex-shrink: 0;
    }}
    .ak-brand-logo {{
        width: 38px;
        height: 38px;
        border-radius: 11px;
        object-fit: contain;
        box-shadow: 0 3px 10px rgba(15, 58, 125, 0.18);
    }}
    .ak-brand-name {{
        font-size: 1.38rem;
        font-weight: 700;
        line-height: 1.05;
        white-space: nowrap;
    }}
    .ak-brand-te {{
        color: #ea580c;
        font-size: 0.88rem;
        font-weight: 700;
    }}
    .ak-brand-sub {{
        font-size: 0.82rem;
        font-weight: 700;
        white-space: nowrap;
    }}
    .ak-desk-nav {{
        display: flex;
        align-items: center;
        gap: 2px;
        flex-wrap: nowrap;
        justify-content: center;
    }}
    .ak-nav-pill {{
        padding: 4px 8px;
        border-radius: 14px;
        display: inline-flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        gap: 2px;
        flex-shrink: 0;
        transition: background 200ms ease, transform 120ms ease;
    }}
    .ak-nav-ico {{
        width: 22px;
        height: 19px;
        object-fit: contain;
        display: block;
    }}
    .ak-nav-lbl {{
        font-size: 0.96rem;
        font-weight: 700;
        line-height: 1.05;
        color: #0f3a7d;
        white-space: nowrap;
    }}
    .ak-nav-pill:nth-child(even) .ak-nav-lbl {{
        color: #ea580c;
    }}
    .ak-nav-pill:hover {{
        background: #fff7ed;
        transform: translateY(-2px);
    }}
    .ak-nav-pill-active {{
        background: #d1fae5 !important;
        border: 1px solid #a7f3d0;
    }}
    .ak-nav-pill-active .ak-nav-lbl {{
        color: #065f46 !important;
    }}
    .ak-hdr-right {{
        display: flex;
        align-items: center;
        gap: 7px;
        flex-shrink: 0;
    }}
    .ak-hdr-cls-pill {{
        background: #d1fae5;
        color: #065f46 !important;
        border: 1px solid #a7f3d0;
        padding: 4px 11px;
        border-radius: 999px;
        font-size: 0.9rem;
        font-weight: 700;
        white-space: nowrap;
    }}
    .ak-lang-group {{
        display: inline-flex;
        background: #f1f5f9;
        border: 1.5px solid #cbd5e1;
        border-radius: 999px;
        padding: 2px;
    }}
    .ak-lang-btn {{
        padding: 4px 10px;
        border-radius: 999px;
        font-size: 0.84rem;
        font-weight: 700;
        color: #0f3a7d !important;
        white-space: nowrap;
        transition: all 120ms ease;
    }}
    .ak-lang-active {{
        background: linear-gradient(135deg, #0f3a7d 0%, #ea580c 100%);
        color: #ffffff !important;
    }}
    .ak-acct-pill {{
        width: 36px;
        height: 36px;
        background: #eff6ff;
        color: #0f3a7d !important;
        border: 1.5px solid #bfdbfe;
        border-radius: 50%;
        font-size: 0.95rem;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        flex-shrink: 0;
    }}
    .ak-acct-pill:hover {{ background: #ffedd5; border-color: #fdba74; }}

    /* Mobile Single Collapsible Drawer */
    .ak-mob-menu {{ display: none; position: relative; }}
    .ak-mob-menu summary {{
        list-style: none;
        cursor: pointer;
        background: #f5f3ff;
        color: #301c59;
        border: 1.5px solid #ddd6fe;
        border-radius: 50px;
        padding: 8px 14px;
        font-size: 0.86rem;
        font-weight: 800;
        min-height: 44px;
        display: inline-flex;
        align-items: center;
        gap: 6px;
    }}
    .ak-mob-menu summary::-webkit-details-marker {{ display: none; }}
    .ak-mob-drawer {{
        position: absolute;
        left: 0;
        top: 52px;
        width: 240px;
        background: #ffffff;
        border: 1.5px solid #ddd6fe;
        border-radius: 20px;
        box-shadow: 0 18px 36px rgba(48, 28, 89, 0.18);
        padding: 10px;
        display: flex;
        flex-direction: column;
        gap: 6px;
        z-index: 200;
    }}
    .ak-mob-link {{
        padding: 10px 14px;
        border-radius: 14px;
        font-family: 'Lobster Two', 'Noto Sans Telugu', cursive;
        font-size: 1.05rem;
        font-weight: 700;
        color: #301c59 !important;
        min-height: 44px;
        display: flex;
        align-items: center;
        gap: 10px;
    }}
    .ak-mob-link:hover {{ background: #f5f3ff; }}

    /* Main Content Container (Exact Previous Reading Island Page Below Header) */
    .ak-main-col {{
        flex: 1;
        width: 100%;
        display: flex;
        flex-direction: column;
    }}
    .ak-content-pad {{
        width: 100%;
        max-width: 1160px;
        margin: 0 auto;
        padding: 20px 28px 0 28px;
        box-sizing: border-box;
    }}

    /* A. EXACT PREVIOUS HERO BANNER (with #dd5e07 Orange Border & Live Animated Original Scene) */
    .ak-hero {{
        position: relative;
        width: 100%;
        aspect-ratio: 2.26 / 1;
        min-height: 300px;
        max-height: 420px;
        border-radius: 22px;
        border: 3px solid #dd5e07;
        background-color: #7cc4f5;
        box-shadow: 0 12px 30px rgba(221, 94, 7, 0.20);
        padding: 32px 42px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        box-sizing: border-box;
        overflow: hidden;
    }}
    .ak-hero-bg-img {{
        position: absolute;
        inset: 0;
        width: 100%;
        height: 100%;
        object-fit: cover;
        z-index: 1;
        pointer-events: none;
    }}
    .ak-hero-content {{
        position: relative;
        z-index: 4;
    }}
    .ak-hero-h1 {{
        font-family: 'Lobster Two', 'Noto Sans Telugu', cursive;
        font-size: clamp(2.15rem, 3.5vw, 3.15rem);
        font-weight: 700;
        line-height: 1.08;
        color: #0f3a7d;
        margin: 0 0 12px 0;
        letter-spacing: 0.01em;
    }}
    .ak-hero-or {{ color: #ea580c; }}
    .ak-hero-sub {{
        max-width: 430px;
        font-family: 'Lobster Two', 'Nunito', 'Noto Sans Telugu', cursive;
        font-size: clamp(1.02rem, 1.35vw, 1.22rem);
        font-weight: 700;
        color: #0f3a7d;
        line-height: 1.38;
        margin: 0 0 22px 0;
    }}
    .ak-hero-btns {{
        display: flex;
        align-items: center;
        gap: 12px;
        flex-wrap: wrap;
    }}
    .ak-btn-orange {{
        background: linear-gradient(180deg, #fbbf24 0%, #f59e0b 55%, #f97316 100%);
        color: #0f3a7d !important;
        font-family: 'Lobster Two', 'Nunito', cursive;
        font-weight: 700;
        font-size: 1.08rem;
        padding: 10px 24px;
        border-radius: 12px;
        box-shadow: 0 4px 12px rgba(234, 88, 12, 0.30);
        display: inline-flex;
        align-items: center;
        gap: 7px;
        transition: transform 0.15s ease, box-shadow 0.15s ease;
    }}
    .ak-btn-orange:hover {{
        transform: translateY(-2px);
        box-shadow: 0 6px 16px rgba(234, 88, 12, 0.38);
    }}
    .ak-btn-sky {{
        background: rgba(219, 234, 254, 0.94);
        color: #ea580c !important;
        border: 1.5px solid rgba(255, 255, 255, 0.95);
        font-family: 'Lobster Two', 'Nunito', cursive;
        font-weight: 700;
        font-size: 1.08rem;
        padding: 9px 24px;
        border-radius: 12px;
        box-shadow: 0 4px 10px rgba(15, 23, 42, 0.08);
        display: inline-flex;
        align-items: center;
        transition: transform 0.15s ease;
    }}
    .ak-btn-sky:hover {{
        transform: translateY(-2px);
        background: #ffffff;
    }}

    /* B. EXACT PREVIOUS 4-ICON FLOATING WHITE TRUST STRIP */
    .ak-trust {{
        background: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 18px;
        padding: 18px 24px;
        margin: 22px 0 28px 0;
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.06);
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 16px;
        text-align: center;
    }}
    .ak-trust-ico {{
        height: 46px;
        width: auto;
        object-fit: contain;
        margin: 0 auto 6px auto;
        display: block;
        transition: transform 0.2s ease;
    }}
    .ak-trust > div:hover .ak-trust-ico {{
        transform: translateY(-3px) scale(1.06);
    }}
    .ak-trust-lbl {{
        font-family: 'Lobster Two', 'Noto Sans Telugu', cursive;
        font-size: 1.08rem;
        font-weight: 700;
        color: #0f172a;
    }}

    /* C. READING ISLANDS — SELECT YOUR CLASS (4 COLORFUL OUTER LAYERS RESTORED) */
    .ak-sec-badge-wrap {{ text-align: center; margin-bottom: 4px; }}
    .ak-sec-badge {{
        display: inline-block;
        background: #f87171;
        color: #ffffff;
        padding: 4px 16px;
        border-radius: 999px;
        font-size: 0.72rem;
        font-weight: 800;
        letter-spacing: 0.07em;
    }}
    .ak-sec-heading-row {{
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 12px;
        margin: 2px 0 20px 0;
    }}
    .ak-sec-h2 {{
        font-family: 'Lobster Two', 'Noto Sans Telugu', cursive;
        font-size: 2.25rem;
        font-weight: 700;
        color: #0f172a;
        margin: 0;
    }}
    .ak-mini-deco {{
        height: 46px;
        width: auto;
        object-fit: contain;
    }}
    .ak-island-grid {{
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 18px;
        margin-bottom: 26px;
    }}
    .ak-island-card {{
        border-radius: 20px;
        padding: 10px 10px 14px 10px;
        display: flex;
        flex-direction: column;
        text-align: center;
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }}
    .ak-island-card:hover {{
        transform: translateY(-5px);
    }}
    .ak-island-peach {{
        background: linear-gradient(180deg, #fff5f0 0%, #ffedd5 100%);
        border: 2.5px solid #fb923c;
        box-shadow: 0px 6px 0px 0px #ea580c;
    }}
    .ak-island-mint {{
        background: linear-gradient(180deg, #f0fdf4 0%, #dcfce7 100%);
        border: 2.5px solid #34d399;
        box-shadow: 0px 6px 0px 0px #059669;
    }}
    .ak-island-gold {{
        background: linear-gradient(180deg, #fefce8 0%, #fef08a 100%);
        border: 2.5px solid #f59e0b;
        box-shadow: 0px 6px 0px 0px rgb(190, 111, 0);
    }}
    .ak-island-lilac {{
        background: linear-gradient(180deg, #f5f3ff 0%, #e0e7ff 100%);
        border: 2.5px solid #818cf8;
        box-shadow: 0px 6px 0px 0px #4f46e5;
    }}
    .ak-island-card-active {{
        outline: 3px solid #dd5e07;
        outline-offset: 2px;
    }}
    .ak-island-stage {{
        position: relative;
        width: 100%;
        aspect-ratio: 16 / 11;
        border-radius: 12px;
        overflow: hidden;
        margin-bottom: 10px;
        background: #dbeafe;
    }}
    .ak-island-img {{
        width: 100%;
        height: 100%;
        object-fit: cover;
        display: block;
    }}
    .ak-island-title {{
        font-family: 'Lobster Two', 'Noto Sans Telugu', cursive;
        font-size: 1.24rem;
        font-weight: 700;
        color: #301c59;
        margin-bottom: 8px;
    }}
    .ak-chip-row {{
        display: flex;
        flex-wrap: wrap;
        justify-content: center;
        gap: 5px;
        margin-bottom: 12px;
    }}
    .ak-cls-chip {{
        background: #fef3c7;
        color: #78350f !important;
        border: 1px solid #fde68a;
        border-radius: 6px;
        padding: 2px 7px;
        font-size: 0.7rem;
        font-weight: 800;
        transition: all 0.12s ease;
    }}
    .ak-cls-chip:hover {{ background: #fde68a; }}
    .ak-cls-chip-on {{
        background: #dd5e07 !important;
        color: #ffffff !important;
        border-color: #c2410c !important;
    }}
    .ak-explore-btn {{
        margin-top: auto;
        display: block;
        width: 100%;
        padding: 7px 0;
        border-radius: 10px;
        background: #fef3c7;
        color: #0f172a !important;
        border: 1.5px solid #f59e0b;
        font-size: 0.82rem;
        font-weight: 800;
        box-sizing: border-box;
        transition: background 0.15s ease;
    }}
    .ak-explore-btn:hover {{ background: #fde68a; }}
    .ak-explore-btn-active {{
        background: #fde68a !important;
        border-color: #dd5e07 !important;
        color: #0f172a !important;
    }}

    /* D. EXACT PREVIOUS ORANGE WAVE FUN ACTIVITIES BAND (#dd5e07) */
    .ak-orange-wrap {{
        width: 100%;
        margin-top: 6px;
        line-height: 0;
    }}
    .ak-orange-wave-img {{
        width: 100%;
        height: 54px;
        object-fit: fill;
        display: block;
    }}
    .ak-orange-body {{
        width: 100%;
        background: linear-gradient(180deg, #dd5e07 0%, #df5d07 65%, #d65505 100%);
        padding: 6px 32px 36px 32px;
        margin-top: -2px;
        line-height: normal;
        box-sizing: border-box;
    }}
    .ak-orange-inner {{
        max-width: 1104px;
        margin: 0 auto;
    }}
    .ak-orange-h2 {{
        font-family: 'Lobster Two', 'Noto Sans Telugu', cursive;
        font-size: 2.35rem;
        font-weight: 700;
        color: #ffffff;
        text-align: center;
        margin: 0 0 4px 0;
    }}
    .ak-orange-sub {{
        text-align: center;
        color: #ffedd5;
        font-size: 0.96rem;
        font-weight: 600;
        margin: 0 0 22px 0;
    }}
    .ak-act-grid {{
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 18px;
    }}
    .ak-act-card {{
        background: #ffffff;
        border-radius: 16px;
        padding: 9px 9px 14px 9px;
        box-shadow: 0 8px 20px rgba(15, 23, 42, 0.15);
        text-align: center;
        display: block;
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }}
    .ak-act-card:hover {{
        transform: translateY(-4px);
        box-shadow: 0 14px 26px rgba(15, 23, 42, 0.20);
    }}
    .ak-act-stage {{
        position: relative;
        width: 100%;
        aspect-ratio: 16 / 11;
        border-radius: 12px;
        overflow: hidden;
        margin-bottom: 10px;
    }}
    .ak-act-img {{
        width: 100%;
        height: 100%;
        object-fit: cover;
        display: block;
    }}
    .ak-act-title {{
        font-family: 'Lobster Two', 'Noto Sans Telugu', cursive;
        font-size: 1.18rem;
        font-weight: 700;
        color: #301c59;
    }}

    /* E. EXACT PREVIOUS GOLDEN-SAND BOTTOM ADVENTURE BANNER (with Zooming Smiling Sun!) */
    .ak-bottom-cta {{
        position: relative;
        width: 100%;
        min-height: 155px;
        border-radius: 20px;
        background-color: #fef3c7;
        border: 1.5px solid #fde68a;
        box-shadow: 0 8px 22px rgba(217, 119, 6, 0.14);
        margin: 28px 0 34px 0;
        padding: 26px 80px;
        text-align: center;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        box-sizing: border-box;
        overflow: hidden;
    }}
    .ak-cta-bg-img {{
        position: absolute;
        inset: 0;
        width: 100%;
        height: 100%;
        object-fit: fill;
        z-index: 1;
        pointer-events: none;
    }}
    .ak-cta-inner {{
        position: relative;
        z-index: 3;
        display: flex;
        flex-direction: column;
        align-items: center;
    }}
    .ak-cta-h2 {{
        font-family: 'Lobster Two', 'Noto Sans Telugu', cursive;
        font-size: 1.95rem;
        font-weight: 700;
        color: #301c59;
        margin: 0 0 6px 0;
    }}
    .ak-cta-sub {{
        font-size: 0.94rem;
        font-weight: 600;
        color: #334155;
        margin: 0 0 16px 0;
    }}

    /* F. EXACT PREVIOUS FULL-WIDTH MIDNIGHT NAVY FOOTER */
    .ak-exact-footer {{
        width: 100%;
        background: #0f172a;
        color: #ffffff;
        padding: 28px 44px 18px 44px;
        box-sizing: border-box;
    }}
    .ak-ftr-top {{
        max-width: 1120px;
        margin: 0 auto;
        display: grid;
        grid-template-columns: 1.8fr 1fr 1.15fr 1.35fr;
        gap: 24px;
        align-items: start;
    }}
    .ak-ftr-brand-row {{ display: flex; align-items: center; gap: 14px; }}
    .ak-ftr-logo {{
        width: 48px;
        height: 48px;
        border-radius: 12px;
        object-fit: contain;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
    }}
    .ak-ftr-title {{
        font-family: 'Lobster Two', 'Noto Sans Telugu', cursive;
        font-size: 1.38rem;
        font-weight: 700;
        color: #ffffff;
    }}
    .ak-ftr-desc {{
        font-size: 0.8rem;
        color: #cbd5e1;
        line-height: 1.45;
        margin: 4px 0 0 0;
        max-width: 310px;
    }}
    .ak-ftr-head {{
        font-size: 0.88rem;
        font-weight: 800;
        color: #fde047;
        margin-bottom: 4px;
    }}
    .ak-ftr-col {{
        display: flex;
        flex-direction: column;
        gap: 10px;
        font-size: 0.86rem;
        font-weight: 700;
    }}
    .ak-ftr-col a {{ color: #e2e8f0 !important; }}
    .ak-ftr-col a:hover {{ color: #fde047 !important; }}
    .ak-ftr-copy {{
        max-width: 1120px;
        margin: 20px auto 0 auto;
        padding-top: 14px;
        border-top: 1px solid rgba(255, 255, 255, 0.14);
        text-align: center;
        font-size: 0.76rem;
        color: #94a3b8;
    }}

    /* Responsive Breakpoints */
    @media (max-width: 1024px) {{
        .ak-desk-nav {{ display: none; }}
        .ak-mob-menu {{ display: block; }}
        .ak-island-grid, .ak-act-grid {{ grid-template-columns: repeat(2, 1fr); }}
        .ak-trust {{ grid-template-columns: repeat(2, 1fr); }}
        .ak-ftr-top {{ grid-template-columns: repeat(2, 1fr); }}
    }}
    @media (max-width: 680px) {{
        .ak-pill-header {{ border-radius: 22px; padding: 8px 10px; }}
        .ak-brand-sub, .ak-acct-pill {{ display: none; }}
        .ak-brand-name {{ font-size: 1.02rem; line-height: 1.15; }}
        .ak-brand-te {{ font-size: 0.78rem; }}
        .ak-brand-row {{ gap: 6px; }}
        .ak-content-pad {{ padding: 14px 14px 0 14px; }}
        .ak-hero {{ aspect-ratio: auto; padding: 22px 18px; }}
        .ak-island-grid, .ak-act-grid, .ak-ftr-top {{ grid-template-columns: 1fr; }}
        .ak-bottom-cta {{ padding: 22px 18px; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
        .ak-exact-shell * {{
            animation: none !important;
            transition: none !important;
        }}
    }}
    </style>
    """

    page_html = f"""
    {css}
    <div class="ak-exact-shell">
        <!-- 1. KEPT NEW FLOATING PILL TOP HEADER BAR -->
        <div class="ak-top-wrap">
            <header class="ak-pill-header" role="banner">
                <div class="ak-brand-group">
                    <details class="ak-mob-menu">
                        <summary aria-label="Open navigation menu">&#9776; Menu</summary>
                        <nav class="ak-mob-drawer" aria-label="Mobile Navigation">
                            {"".join(mob_nav_html)}
                        </nav>
                    </details>
                    {logo_img}
                    <div>
                        <div class="ak-brand-name"><span class="ak-c-blue">Akshara</span><span class="ak-c-or">Mitra</span> <span class="ak-brand-te ak-te-script">&bull; అక్షరమిత్ర</span></div>
                        <div class="ak-brand-sub"><span class="ak-c-blue">AI Reading</span> <span class="ak-c-or">Partner</span></div>
                    </div>
                </div>

                <nav class="ak-desk-nav" aria-label="Primary Navigation">
                    {"".join(desk_nav_html)}
                </nav>

                <div class="ak-hdr-right">
                    <a href="{cls_href}" target="_self" class="ak-hdr-cls-pill">{_html.escape(curr_cls)}</a>
                    <div class="ak-lang-group" role="radiogroup" aria-label="Learning Language">
                        <a href="{te_href}" target="_self" role="radio" aria-checked="{te_chk}" class="{te_cls} ak-te-script">తెలుగు</a>
                        <a href="{en_href}" target="_self" role="radio" aria-checked="{en_chk}" class="{en_cls}">EN</a>
                    </div>
                    <a href="{acct_href}" target="_self" class="ak-acct-pill" title="My Account ({_html.escape(safe_name)})">&#128100;</a>
                </div>
            </header>
        </div>

        <!-- 2. EXACT PREVIOUS READING ISLAND HOMEPAGE BELOW HEADER -->
        <main class="ak-main-col">
            <div class="ak-content-pad">
                <!-- A. HERO BANNER (EXACT PREVIOUS ANIMATED READING ISLAND + ORANGE BORDER) -->
                <section class="ak-hero">
                    <img src="{hero_uri}" alt="AksharaMitra Animated Reading Island" class="ak-hero-bg-img" />
                    <div class="ak-hero-content">
                        <h1 class="ak-hero-h1">
                            Making Every <span class="ak-hero-or">Child's</span><br>
                            Reading Journey <span class="ak-hero-or">Visible</span>
                        </h1>
                        <p class="ak-hero-sub">
                            <span class="ak-c-blue">Interactive Telugu &amp; English</span> <span class="ak-c-or">stories, phonics,</span> <span class="ak-c-blue">and island adventures</span> <span class="ak-c-or">powered by AI</span>
                        </p>
                        <div class="ak-hero-btns">
                            <a href="{start_href}" target="_self" class="ak-btn-orange">&#9654; Start Reading</a>
                            <a href="{dash_href}" target="_self" class="ak-btn-sky">Class Dashboard</a>
                        </div>
                    </div>
                </section>

                <!-- B. 4-ICON FLOATING WHITE TRUST STRIP (TWO-TONE BLUE + ORANGE CALLIGRAPHY) -->
                <section class="ak-trust">
                    <div>
                        <img src="{trust_uris[0]}" alt="Play & Learn" class="ak-trust-ico" />
                        <div class="ak-trust-lbl"><span class="ak-c-blue">Play &amp;</span> <span class="ak-c-or">Learn</span></div>
                    </div>
                    <div>
                        <img src="{trust_uris[1]}" alt="Safe Environment" class="ak-trust-ico" />
                        <div class="ak-trust-lbl"><span class="ak-c-blue">Safe</span> <span class="ak-c-or">Environment</span></div>
                    </div>
                    <div>
                        <img src="{trust_uris[2]}" alt="Expert Teachers & AI" class="ak-trust-ico" />
                        <div class="ak-trust-lbl"><span class="ak-c-blue">Expert Teachers</span> <span class="ak-c-or">&amp; AI</span></div>
                    </div>
                    <div>
                        <img src="{trust_uris[3]}" alt="Happy Readers" class="ak-trust-ico" />
                        <div class="ak-trust-lbl"><span class="ak-c-blue">Happy</span> <span class="ak-c-or">Readers</span></div>
                    </div>
                </section>

                <!-- C. READING ISLANDS — SELECT YOUR CLASS -->
                <div class="ak-sec-badge-wrap">
                    <span class="ak-sec-badge">READING ISLANDS</span>
                </div>
                <div class="ak-sec-heading-row">
                    <h2 class="ak-sec-h2"><span class="ak-c-blue">Select</span> <span class="ak-c-or">Your Class</span></h2>
                    {mini_deco_tag}
                </div>
                <section class="ak-island-grid">
                    {"".join(island_cards_html)}
                </section>
            </div>

            <!-- D. EDGE-TO-EDGE BRIGHT VIBRANT ORANGE WAVE BAND -->
            <section class="ak-orange-wrap">
                <img src="{orange_wave_uri}" alt="" class="ak-orange-wave-img" />
                <div class="ak-orange-body">
                    <div class="ak-orange-inner">
                        <h2 class="ak-orange-h2">Fun <span class="ak-c-gold">Activities</span></h2>
                        <p class="ak-orange-sub">Discover learning through games, stories, and songs</p>
                        <div class="ak-act-grid">
                            {"".join(act_cards_html)}
                        </div>
                    </div>
                </div>
            </section>

            <!-- E. BOTTOM GOLDEN-SAND ADVENTURE BANNER (WITH ZOOMING SMILING SUN) -->
            <div class="ak-content-pad">
                <section class="ak-bottom-cta">
                    <img src="{bottom_uri}" alt="" class="ak-cta-bg-img" />
                    <div class="ak-cta-inner">
                        <h2 class="ak-cta-h2"><span class="ak-c-blue">Ready for your next</span> <span class="ak-c-or">Reading Island Adventure?</span></h2>
                        <p class="ak-cta-sub">
                            <span class="ak-c-blue">Explore bilingual Telugu &amp; English stories, phonics, and fun language games for</span> <b class="ak-c-or">{_html.escape(curr_cls)}</b>.
                        </p>
                        <a href="{start_href}" target="_self" class="ak-btn-orange">Start Reading &rarr;</a>
                    </div>
                </section>
            </div>
        </main>

        <!-- 3. FULL-WIDTH MIDNIGHT NAVY FOOTER -->
        <footer class="ak-exact-footer">
            <div class="ak-ftr-top">
                <div class="ak-ftr-brand-row">
                    {footer_logo_img}
                    <div>
                        <div class="ak-ftr-title"><span style="color:#93c5fd;">Akshara</span><span style="color:#fb923c;">Mitra</span> &bull; అక్షరమిత్ర</div>
                        <p class="ak-ftr-desc">Empowering young readers through AI-guided Telugu and English learning.</p>
                    </div>
                </div>
                <div class="ak-ftr-col">
                    <div class="ak-ftr-head">Explore</div>
                    <a href="{cls_href}" target="_self">Islands</a>
                    <a href="{topics_href}" target="_self">Learning Tools</a>
                    <a href="{parent_href}" target="_self">For Parents</a>
                    <a href="{help_href}" target="_self">Support</a>
                </div>
                <div class="ak-ftr-col">
                    <div class="ak-ftr-head">Capabilities</div>
                    <a href="{start_href}" target="_self">AI Reading Assessment</a>
                    <a href="{_build_href(is_guest, nav='akshara_phonics_lab')}" target="_self">Letters &amp; Phonics</a>
                    <a href="{_build_href(is_guest, nav='stories_world')}" target="_self">Bilingual Stories</a>
                    <a href="{_build_href(is_guest, nav='music_rhymes')}" target="_self">Music &amp; Rhymes</a>
                    <a href="{dash_href}" target="_self">Mastery Certificates</a>
                </div>
                <div class="ak-ftr-col">
                    <div class="ak-ftr-head">Contact Us</div>
                    <a href="mailto:contact@shrtrinity.com">&#9993; contact@shrtrinity.com</a>
                    <a href="https://aksharamitra.shrtrinity.io" target="_blank">&#127760; aksharamitra.shrtrinity.io</a>
                    <a href="https://www.youtube.com/@SHRTrinity" target="_blank">&#128250; YouTube: @SHRTrinity</a>
                    <a href="https://www.instagram.com/shrtrinity" target="_blank">&#128248; Instagram: @shrtrinity</a>
                </div>
            </div>
            <div class="ak-ftr-copy">
                &copy; 2026 AksharaMitra &bull; <a href="https://aksharamitra.shrtrinity.io" target="_blank" style="color:#fde047;">aksharamitra.shrtrinity.io</a> &bull; SHR Trinity. All rights reserved.
            </div>
        </footer>
    </div>
    """

    st.markdown(
        f'<span style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0,0,0,0);">Active Class: {_html.escape(curr_cls)} Welcome back, {safe_name}! Where Young Readers {sr_new}</span>',
        unsafe_allow_html=True,
    )
    clean_html = "\n".join(line.lstrip() for line in page_html.splitlines() if line.strip())
    if hasattr(st, "html"):
        st.html(clean_html)
    else:
        st.markdown(clean_html, unsafe_allow_html=True)
