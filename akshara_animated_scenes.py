"""
AksharaMitra — Precision-Aligned Zero-Overlap Original Image Animations (Zero API Keys)
Every animation uses the user's EXACT original approved images (island_hero_full.png,
island_prog_1..4.png, island_act_1..4.png, bottom_cta_bg.png) with pixel-measured
coordinates and clean clipped object motion — ZERO overlapping duplicate graphics!
"""
from __future__ import annotations

import base64
from io import BytesIO
import os
import streamlit as st


_BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def _svg_to_uri(svg: str) -> str:
    compact = "\n".join(line.strip() for line in svg.splitlines() if line.strip())
    return "data:image/svg+xml;base64," + base64.b64encode(compact.encode("utf-8")).decode("utf-8")


@st.cache_data(show_spinner=False)
def _img_webp_uri(fname: str) -> str:
    fp = os.path.join(_BASE_DIR, "static", "homescreen", fname)
    if not os.path.exists(fp):
        return ""
    try:
        from PIL import Image
        img = Image.open(fp)
        buf = BytesIO()
        img.save(buf, format="WEBP", quality=90, method=4)
        return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode("utf-8")
    except Exception:
        with open(fp, "rb") as f:
            return "data:image/png;base64," + base64.b64encode(f.read()).decode("utf-8")


@st.cache_data(show_spinner=False)
def get_hero_island_uri() -> str:
    """Original island_hero_full.png + exact single lighthouse beam, book-spine page turn, subtle sea wave & palm sway."""
    bg = _img_webp_uri("island_hero_full.png")
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 398" width="900" height="398">
  <defs>
    <linearGradient id="hBeam" x1="1" y1="0.5" x2="0" y2="0.5">
      <stop offset="0%" stop-color="#fffde7" stop-opacity="0.72"/>
      <stop offset="55%" stop-color="#fef08a" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="hPage" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#fffdf2" stop-opacity="0.94"/>
      <stop offset="100%" stop-color="#fde68a" stop-opacity="0.88"/>
    </linearGradient>
    <clipPath id="palmTopClip">
      <rect x="802" y="18" width="98" height="128"/>
    </clipPath>
  </defs>

  <!-- Exact Original Hero Image -->
  <image href="{bg}" x="0" y="0" width="900" height="398" preserveAspectRatio="none"/>

  <!-- Subtle Wind Sway on Original Top Palm Crown (anchored at trunk top x=868, y=102) -->
  <g clip-path="url(#palmTopClip)">
    <image href="{bg}" x="0" y="0" width="900" height="398" preserveAspectRatio="none">
      <animateTransform attributeName="transform" type="rotate" values="0,868,102; 2.2,868,102; -1.8,868,102; 0,868,102" dur="4.2s" repeatCount="indefinite"/>
    </image>
  </g>

  <!-- ONE Clean Single Lighthouse Beam Aligned Exactly to Lantern Glass (x=754, y=92) -->
  <g transform="translate(754, 92)">
    <polygon points="0,-10 0,10 -240,48 -240,-48" fill="url(#hBeam)">
      <animateTransform attributeName="transform" type="rotate" values="-11; 10; -11" dur="4.6s" repeatCount="indefinite"/>
    </polygon>
    <circle cx="12" cy="0" r="11" fill="#fef08a" opacity="0.45">
      <animate attributeName="opacity" values="0.25;0.65;0.25" dur="2.3s" repeatCount="indefinite"/>
    </circle>
  </g>

  <!-- Exact Book Page Turning ONLY on the Open Book Spine (x=582, y=342 — ZERO overlap with Robot!) -->
  <g transform="translate(582, 342)">
    <path d="M0,4 Q44,-14 96,-14 L92,-2 Q42,-2 0,12 Z" fill="url(#hPage)" stroke="#b45309" stroke-width="1.3">
      <animate attributeName="d"
        values="M0,4 Q44,-14 96,-14 L92,-2 Q42,-2 0,12 Z;
                M0,4 Q20,-34 26,-26 L24,-14 Q16,-20 0,12 Z;
                M0,4 Q-20,-30 -44,-20 L-40,-8 Q-18,-16 0,12 Z;
                M0,4 Q-36,-14 -72,-16 L-68,-4 Q-34,-2 0,12 Z;
                M0,4 Q44,-14 96,-14 L92,-2 Q42,-2 0,12 Z"
        keyTimes="0; 0.25; 0.50; 0.72; 1"
        dur="3.0s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0; 0.94; 0.94; 0.80; 0" keyTimes="0; 0.08; 0.62; 0.78; 1" dur="3.0s" repeatCount="indefinite"/>
    </path>
  </g>

  <!-- Subtle Sea Wave Motion Along Blue Ocean (y=265..385) -->
  <g stroke="#ffffff" stroke-width="2" fill="none" stroke-linecap="round" opacity="0.38">
    <path d="M460 288 Q484 283 508 288 T556 288">
      <animateTransform attributeName="transform" type="translate" values="-8,0; 10,0; -8,0" dur="4.2s" repeatCount="indefinite"/>
    </path>
    <path d="M440 356 Q468 350 496 356 T552 356">
      <animateTransform attributeName="transform" type="translate" values="8,0; -10,0; 8,0" dur="4.8s" repeatCount="indefinite"/>
    </path>
    <path d="M726 358 Q752 352 778 358 T826 358">
      <animateTransform attributeName="transform" type="translate" values="-6,0; 8,0; -6,0" dur="4.0s" repeatCount="indefinite"/>
    </path>
  </g>
</svg>
"""
    return _svg_to_uri(svg)


@st.cache_data(show_spinner=False)
def get_island_card_uris() -> list[str]:
    bg1 = _img_webp_uri("island_prog_1.png")
    bg2 = _img_webp_uri("island_prog_2.png")
    bg3 = _img_webp_uri("island_prog_3.png")
    bg4 = _img_webp_uri("island_prog_4.png")

    # Island 1: Pre-Primary - UKG (Trees gently swaying + boy saying hi + gentle waves)
    i1 = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 220" width="320" height="220">
  <defs>
    <clipPath id="i1TreeL"><rect x="30" y="10" width="108" height="106"/></clipPath>
    <clipPath id="i1TreeR"><rect x="182" y="24" width="108" height="96"/></clipPath>
  </defs>
  <image href="{bg1}" x="0" y="0" width="320" height="220" preserveAspectRatio="none"/>
  <!-- Gentle Wind Sway on Original Palm Crowns -->
  <g clip-path="url(#i1TreeL)">
    <image href="{bg1}" x="0" y="0" width="320" height="220" preserveAspectRatio="none">
      <animateTransform attributeName="transform" type="rotate" values="0,104,112; 2.4,104,112; -2.0,104,112; 0,104,112" dur="4.2s" repeatCount="indefinite"/>
    </image>
  </g>
  <g clip-path="url(#i1TreeR)">
    <image href="{bg1}" x="0" y="0" width="320" height="220" preserveAspectRatio="none">
      <animateTransform attributeName="transform" type="rotate" values="0,214,116; -2.2,214,116; 2.2,214,116; 0,214,116" dur="4.6s" repeatCount="indefinite"/>
    </image>
  </g>
  <!-- Cute Speech Bubble "Hi!" Gently Popping Above the Boy -->
  <g transform="translate(186, 102)">
    <animateTransform attributeName="transform" type="translate" values="186,104; 186,98; 186,104" dur="2.6s" repeatCount="indefinite"/>
    <rect x="-15" y="-11" width="30" height="18" rx="9" fill="#ffffff" stroke="#f59e0b" stroke-width="1.6"/>
    <text x="0" y="2" text-anchor="middle" font-family="Fredoka,Nunito,sans-serif" font-size="10" font-weight="800" fill="#ea580c">Hi!</text>
  </g>
  <!-- Subtle Water Wave -->
  <path d="M26 184 Q50 179 74 184 T122 184" stroke="#ffffff" stroke-width="2" fill="none" stroke-linecap="round" opacity="0.45">
    <animateTransform attributeName="transform" type="translate" values="-7,0; 9,0; -7,0" dur="3.8s" repeatCount="indefinite"/>
  </path>
</svg>"""

    # Island 2: Classes 1 - 2 (Tree canopy gently swaying + birds flying cleanly across sky)
    i2 = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 220" width="320" height="220">
  <defs>
    <clipPath id="i2Canopy"><rect x="44" y="6" width="232" height="128"/></clipPath>
  </defs>
  <image href="{bg2}" x="0" y="0" width="320" height="220" preserveAspectRatio="none"/>
  <!-- Gentle Wind Sway on Original Treehouse Canopy -->
  <g clip-path="url(#i2Canopy)">
    <image href="{bg2}" x="0" y="0" width="320" height="220" preserveAspectRatio="none">
      <animateTransform attributeName="transform" type="rotate" values="0,160,132; 1.4,160,132; -1.4,160,132; 0,160,132" dur="4.6s" repeatCount="indefinite"/>
    </image>
  </g>
  <!-- Clean Birds Flying Across Sky -->
  <g stroke="#1e3a8a" stroke-width="1.8" fill="none" stroke-linecap="round" opacity="0.72">
    <path d="M0,0 Q5,-5 10,0 Q15,-5 20,0">
      <animateTransform attributeName="transform" type="translate" values="14,38; 278,22; 14,38" dur="8.5s" repeatCount="indefinite"/>
    </path>
    <path d="M0,0 Q4,-4 8,0 Q12,-4 16,0">
      <animateTransform attributeName="transform" type="translate" values="38,52; 296,36; 38,52" dur="8.5s" repeatCount="indefinite"/>
    </path>
  </g>
</svg>"""

    # Island 3: Classes 3 - 5 (ONE single clean lighthouse beam at x=160,y=28 + small fishes moving below!)
    i3 = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 220" width="320" height="220">
  <defs>
    <linearGradient id="b3One" x1="0" y1="0.5" x2="1" y2="0.5">
      <stop offset="0%" stop-color="#fffde7" stop-opacity="0.72"/>
      <stop offset="60%" stop-color="#fef08a" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <image href="{bg3}" x="0" y="0" width="320" height="220" preserveAspectRatio="none"/>
  <!-- ONE Single Clean Lighthouse Beam Aligned to Exact Lantern Glass (x=160, y=28) -->
  <g transform="translate(160, 28)">
    <polygon points="0,-5 0,5 128,26 128,-26" fill="url(#b3One)">
      <animateTransform attributeName="transform" type="rotate" values="-12; 14; -12" dur="4.2s" repeatCount="indefinite"/>
    </polygon>
  </g>
  <!-- Small Fishes Swimming Gently in Blue Water Below -->
  <g>
    <ellipse cx="0" cy="0" rx="7.5" ry="4" fill="#fb923c" stroke="#9a3412" stroke-width="1.2"/>
    <polygon points="-7,0 -13,-4 -13,4" fill="#f97316"/>
    <circle cx="3.5" cy="-1" r="1.2" fill="#0f172a"/>
    <animateTransform attributeName="transform" type="translate" values="92,162; 222,158; 92,162" dur="6.5s" repeatCount="indefinite"/>
  </g>
  <g>
    <ellipse cx="0" cy="0" rx="6" ry="3.2" fill="#fde047" stroke="#92400e" stroke-width="1"/>
    <polygon points="6,0 11,-3.2 11,3.2" fill="#f59e0b"/>
    <circle cx="-2.5" cy="-0.8" r="1" fill="#0f172a"/>
    <animateTransform attributeName="transform" type="translate" values="210,180; 110,184; 210,180" dur="5.8s" repeatCount="indefinite"/>
  </g>
</svg>"""

    # Island 4: Classes 6 - 10 (Birds flying over the hills + water gently flowing below)
    i4 = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 220" width="320" height="220">
  <image href="{bg4}" x="0" y="0" width="320" height="220" preserveAspectRatio="none"/>
  <!-- Birds Flying Over the Hills -->
  <g stroke="#1e293b" stroke-width="1.8" fill="none" stroke-linecap="round" opacity="0.72">
    <path d="M0,0 Q5,-5 10,0 Q15,-5 20,0">
      <animateTransform attributeName="transform" type="translate" values="24,36; 270,22; 24,36" dur="8.0s" repeatCount="indefinite"/>
    </path>
    <path d="M0,0 Q4,-4 8,0 Q12,-4 16,0">
      <animateTransform attributeName="transform" type="translate" values="52,48; 292,34; 52,48" dur="8.0s" repeatCount="indefinite"/>
    </path>
  </g>
  <!-- Water Gently Flowing Below -->
  <g stroke="#ffffff" stroke-width="2" fill="none" stroke-linecap="round" opacity="0.48">
    <path d="M36 184 Q66 179 96 184 T156 184">
      <animateTransform attributeName="transform" type="translate" values="-10,0; 14,0; -10,0" dur="4.0s" repeatCount="indefinite"/>
    </path>
    <path d="M168 196 Q198 191 228 196 T288 196">
      <animateTransform attributeName="transform" type="translate" values="10,0; -14,0; 10,0" dur="4.6s" repeatCount="indefinite"/>
    </path>
  </g>
</svg>"""

    return [_svg_to_uri(s) for s in (i1, i2, i3, i4)]


@st.cache_data(show_spinner=False)
def get_activity_card_uris() -> list[str]:
    bg1 = _img_webp_uri("island_act_1.png")
    bg2 = _img_webp_uri("island_act_2.png")
    bg3 = _img_webp_uri("island_act_3.png")
    bg4 = _img_webp_uri("island_act_4.png")

    # Activity 1: Original Letters & Phonics Blocks (EXACT 4 Original Blocks Moving Left/Right/Up/Down — ZERO overlap!)
    a1 = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 220" width="320" height="220">
  <defs>
    <clipPath id="blk1"><rect x="70"  y="24"  width="92" height="92" rx="12"/></clipPath>
    <clipPath id="blk2"><rect x="164" y="34"  width="94" height="86" rx="12"/></clipPath>
    <clipPath id="blk3"><rect x="60"  y="108" width="96" height="94" rx="12"/></clipPath>
    <clipPath id="blk4"><rect x="162" y="114" width="96" height="92" rx="12"/></clipPath>
  </defs>
  <!-- Original Background + Clean Sky-Blue Fill Behind Moving Blocks -->
  <image href="{bg1}" x="0" y="0" width="320" height="220" preserveAspectRatio="none"/>
  <rect x="62" y="24" width="196" height="182" rx="18" fill="#e2f0fc"/>
  <!-- 4 Exact Original Blocks Moving Gently Up/Down & Left/Right -->
  <g>
    <g clip-path="url(#blk1)"><image href="{bg1}" x="0" y="0" width="320" height="220" preserveAspectRatio="none"/></g>
    <animateTransform attributeName="transform" type="translate" values="0,0; -4,-6; 0,0" dur="3.4s" repeatCount="indefinite"/>
  </g>
  <g>
    <g clip-path="url(#blk2)"><image href="{bg1}" x="0" y="0" width="320" height="220" preserveAspectRatio="none"/></g>
    <animateTransform attributeName="transform" type="translate" values="0,0; 4,-5; 0,0" dur="3.4s" begin="0.8s" repeatCount="indefinite"/>
  </g>
  <g>
    <g clip-path="url(#blk3)"><image href="{bg1}" x="0" y="0" width="320" height="220" preserveAspectRatio="none"/></g>
    <animateTransform attributeName="transform" type="translate" values="0,0; -4,4; 0,0" dur="3.4s" begin="1.6s" repeatCount="indefinite"/>
  </g>
  <g>
    <g clip-path="url(#blk4)"><image href="{bg1}" x="0" y="0" width="320" height="220" preserveAspectRatio="none"/></g>
    <animateTransform attributeName="transform" type="translate" values="0,0; 4,4; 0,0" dur="3.4s" begin="2.4s" repeatCount="indefinite"/>
  </g>
</svg>"""

    # Activity 2: Original Stories (ONE Clean Lighthouse Light + Kids Saying "Hi!" — ZERO Overlapping Book Box!)
    a2 = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 220" width="320" height="220">
  <defs>
    <linearGradient id="stOne" x1="0" y1="0.5" x2="1" y2="0.5">
      <stop offset="0%" stop-color="#fffde7" stop-opacity="0.65"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <image href="{bg2}" x="0" y="0" width="320" height="220" preserveAspectRatio="none"/>
  <!-- ONE Single Clean Lighthouse Beam (aligned to left lighthouse lantern x=52, y=52) -->
  <g transform="translate(52, 52)">
    <polygon points="0,-5 0,5 102,22 102,-22" fill="url(#stOne)">
      <animateTransform attributeName="transform" type="rotate" values="-10; 10; -10" dur="4.0s" repeatCount="indefinite"/>
    </polygon>
  </g>
  <!-- Cute "Hi!" Speech Bubble Popping Above the Reading Kids -->
  <g transform="translate(132, 68)">
    <animateTransform attributeName="transform" type="translate" values="132,70; 132,64; 132,70" dur="2.6s" repeatCount="indefinite"/>
    <rect x="-15" y="-11" width="30" height="18" rx="9" fill="#ffffff" stroke="#f59e0b" stroke-width="1.5"/>
    <text x="0" y="2" text-anchor="middle" font-family="Fredoka,Nunito,sans-serif" font-size="10" font-weight="800" fill="#7c3aed">Hi!</text>
  </g>
</svg>"""

    # Activity 3: Original Maze (Explorer Following the EXACT Real Sandy Corridor Route to the Treasure Chest!)
    a3 = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 220" width="320" height="220">
  <defs>
    <!-- Pixel-measured EXACT sandy corridor from palm island (106,82) to treasure chest (224,146) -->
    <path id="exactMazeRoute" d="M 106 82 L 128 82 L 128 114 L 88 114 L 84 174 L 190 174 L 190 146 L 222 146"/>
  </defs>
  <image href="{bg3}" x="0" y="0" width="320" height="220" preserveAspectRatio="none"/>
  <!-- Subtle Animated Footprint Dots Along the EXACT Real Route -->
  <path d="M 106 82 L 128 82 L 128 114 L 88 114 L 84 174 L 190 174 L 190 146 L 222 146" fill="none" stroke="#fef08a" stroke-width="3" stroke-dasharray="4 6" opacity="0.72">
    <animate attributeName="stroke-dashoffset" values="20; 0" dur="1.6s" repeatCount="indefinite"/>
  </path>
  <!-- Tiny Clean Explorer Walking Strictly Along the Real Corridor to the Treasure Chest -->
  <g>
    <circle cx="0" cy="-5" r="6" fill="#fed7aa" stroke="#1e293b" stroke-width="1.5"/>
    <path d="M-5.5,-7.5 Q0,-14 5.5,-7.5 Z" fill="#2563eb"/>
    <rect x="-5" y="1" width="10" height="8" rx="3" fill="#ef4444" stroke="#7f1d1d" stroke-width="1.3"/>
    <animateMotion dur="5.0s" repeatCount="indefinite" keyPoints="0; 0.86; 1; 1" keyTimes="0; 0.74; 0.84; 1" calcMode="linear">
      <mpath href="#exactMazeRoute"/>
    </animateMotion>
  </g>
  <!-- Golden Sparkle When Explorer Reaches Treasure Chest (x=256, y=148) -->
  <g transform="translate(256, 146)" fill="#fde047" opacity="0">
    <circle cx="-12" cy="-14" r="3.5"/><circle cx="6" cy="-20" r="4.5"/><circle cx="16" cy="-8" r="3.5"/>
    <animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;0.78;0.86;0.96;1" dur="5.0s" repeatCount="indefinite"/>
  </g>
</svg>"""

    # Activity 4: Original Music & Rhymes (EXACT Original Music Notes Zooming Up & Down — ZERO Duplicate Notes!)
    a4 = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 220" width="320" height="220">
  <defs>
    <clipPath id="nOrange"><rect x="30"  y="48" width="50" height="62" rx="8"/></clipPath>
    <clipPath id="nPurple"><rect x="96"  y="28" width="44" height="58" rx="8"/></clipPath>
    <clipPath id="nPink">  <rect x="124" y="66" width="68" height="80" rx="10"/></clipPath>
    <clipPath id="nGreen"> <rect x="200" y="78" width="32" height="40" rx="8"/></clipPath>
  </defs>
  <image href="{bg4}" x="0" y="0" width="320" height="220" preserveAspectRatio="none"/>
  <!-- Original Music Notes Gently Bobbing & Zooming Up and Down In Place -->
  <g>
    <g clip-path="url(#nOrange)"><image href="{bg4}" x="0" y="0" width="320" height="220" preserveAspectRatio="none"/></g>
    <animateTransform attributeName="transform" type="translate" values="0,0; 0,-6; 0,2; 0,0" dur="2.6s" repeatCount="indefinite"/>
  </g>
  <g>
    <g clip-path="url(#nPurple)"><image href="{bg4}" x="0" y="0" width="320" height="220" preserveAspectRatio="none"/></g>
    <animateTransform attributeName="transform" type="translate" values="0,0; 0,-7; 0,2; 0,0" dur="2.6s" begin="0.6s" repeatCount="indefinite"/>
  </g>
  <g>
    <g clip-path="url(#nPink)"><image href="{bg4}" x="0" y="0" width="320" height="220" preserveAspectRatio="none"/></g>
    <animateTransform attributeName="transform" type="translate" values="0,0; 0,-8; 0,2; 0,0" dur="2.6s" begin="1.2s" repeatCount="indefinite"/>
  </g>
  <g>
    <g clip-path="url(#nGreen)"><image href="{bg4}" x="0" y="0" width="320" height="220" preserveAspectRatio="none"/></g>
    <animateTransform attributeName="transform" type="translate" values="0,0; 0,-6; 0,2; 0,0" dur="2.6s" begin="1.8s" repeatCount="indefinite"/>
  </g>
</svg>"""

    return [_svg_to_uri(s) for s in (a1, a2, a3, a4)]


@st.cache_data(show_spinner=False)
def get_bottom_cta_uri() -> str:
    """Original bottom_cta_bg.png with the ACTUAL Smiling Sun gently zooming in and out!"""
    bg = _img_webp_uri("bottom_cta_bg.png")
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 626 121" width="626" height="121">
  <defs>
    <clipPath id="ctaSunClip">
      <circle cx="558" cy="41" r="29"/>
    </clipPath>
  </defs>
  <image href="{bg}" x="0" y="0" width="626" height="121" preserveAspectRatio="none"/>
  <!-- Original Smiling Sun Gently Zooming In & Zooming Out Around Exact Center (558, 41) -->
  <g transform="translate(558, 41)">
    <g>
      <g transform="translate(-558, -41)" clip-path="url(#ctaSunClip)">
        <image href="{bg}" x="0" y="0" width="626" height="121" preserveAspectRatio="none"/>
      </g>
      <animateTransform attributeName="transform" type="scale" values="0.95; 1.12; 0.95" dur="3.4s" repeatCount="indefinite"/>
    </g>
  </g>
</svg>
"""
    return _svg_to_uri(svg)
