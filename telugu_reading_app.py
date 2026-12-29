"""
AksharaMitra (అక్షరమిత్ర) – AI-Powered Bilingual Reading Intelligence & Personalized Learning Platform
An Education Technology Innovation by SHR Trinity
Core Streamlit UI Module
"""
import base64
import html as _html
import json
import os
import time
import textwrap
from datetime import datetime
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

import auth_guard
import telugu_reading_data as data
import aksharamitra_engine as engine
import akshara_curriculum_data as curr_data
import akshara_learning_engine as learn_engine
import akshara_ui_components as ui_comp
import akshara_voice_config as voice_cfg
import akshara_design_system as ds


def get_aksharamitra_robot_logo_b64() -> str:
    """Load the official AksharaMitra robot mascot logo as a base64 data URI."""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(base_dir, "static", "logos", "aksharamitra_robot_logo.png"),
        os.path.join(base_dir, "static", "logos", "aksharamitra_kids_logo.png"),
    ]
    for path in candidates:
        if os.path.exists(path):
            try:
                with open(path, "rb") as f:
                    encoded = base64.b64encode(f.read()).decode("utf-8")
                return f"data:image/png;base64,{encoded}"
            except Exception:
                pass
    return ""


def get_shr_trinity_logo_b64() -> str:
    """Load the original SHR Trinity logo as a base64 data URI if available."""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(base_dir, "TISC_Pitch_Deck_Assets", "shr_trinity_logo.png"),
        os.path.join(base_dir, "shr_trinity_logo.png"),
    ]
    for path in candidates:
        if os.path.exists(path):
            try:
                with open(path, "rb") as f:
                    encoded = base64.b64encode(f.read()).decode("utf-8")
                return f"data:image/png;base64,{encoded}"
            except Exception:
                pass
    return ""


def render_html(html_str: str):
    """Render HTML safely ensuring leading indentation does not trigger markdown code blocks."""
    clean = "\n".join(line.strip() for line in html_str.splitlines())
    st.markdown(clean, unsafe_allow_html=True)


# ============================================================================
# 1. CSS & TYPOGRAPHY INJECTION
# ============================================================================
def inject_custom_styles():
    """Inject modern, government-tech styles with Telugu Unicode font support."""
    st.markdown(
        """
        <style>
        /* Google Fonts Import for English & Telugu */
        @import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Nunito:wght@500;700;800&family=Noto+Sans+Telugu:wght@400;500;700;800&display=swap');

        /* Root Variables - Concept 1: Playful Learning Universe */
        :root {
            --gov-blue: #0099e5;
            --gov-navy: #00a8e8;
            --gov-teal: #20c997;
            --gov-green: #20c997;
            --gov-coral: #ff6b6b;
            --gov-yellow: #ffd43b;
            --gov-bg: #e0f7ff;
            --gov-card-border: #bae6fd;
            --text-dark: #0f172a;
            --text-muted: #475569;
        }

        /* Concept 1 Playful Sky-to-Sunbeam Canvas */
        .stApp {
            background: linear-gradient(180deg, #e0f7ff 0%, #f8fdff 55%, #fefce8 100%) !important;
        }
        /* Concept 1 Playful Learning Sidebar */
        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #e0f7ff 0%, #ffffff 55%, #fef9c3 100%) !important;
            border-right: 3px solid #7dd3fc !important;
        }
        section[data-testid="stSidebar"] .stButton > button {
            border-radius: 16px !important;
            font-weight: 800 !important;
            border: 2px solid #bae6fd !important;
            background: #ffffff !important;
            color: #0f172a !important;
            box-shadow: 0 3px 0 rgba(0, 153, 229, 0.14) !important;
        }
        section[data-testid="stSidebar"] .stButton > button[kind="primary"] {
            background: linear-gradient(90deg, #0099e5 0%, #00a8e8 100%) !important;
            color: #ffffff !important;
            border-color: #0099e5 !important;
            box-shadow: 0 4px 0 #0284c7 !important;
        }
        section[data-testid="stSidebar"] .st-key-sb_menu_hamburger button {
            background: #0f172a !important;
            color: #ffffff !important;
            border: 2px solid #38bdf8 !important;
            font-size: 0.96rem !important;
            font-weight: 800 !important;
            box-shadow: 0 3px 0 #0284c7 !important;
        }
        section[data-testid="stSidebar"] .st-key-sb_menu_drawer {
            background: #f0f9ff !important;
            border: 1.5px solid #7dd3fc !important;
            border-radius: 16px !important;
            padding: 10px !important;
            margin: 8px 0 12px 0 !important;
            max-height: calc(100vh - 185px);
            overflow-y: auto;
            overflow-x: hidden;
            box-sizing: border-box;
        }
        section[data-testid="stSidebar"] .st-key-sb_drawer_sign_out button {
            background: #ff6b6b !important;
            color: #ffffff !important;
            border-color: #ef4444 !important;
            box-shadow: 0 3px 0 #dc2626 !important;
        }
        /* Crisp Icy-White Page Canvas matching approved mockup */
        .stApp {
            background: #f8fbff !important;
        }

        /* Pure Crisp White Top Header Bar (flush, zero blue frame) */
        .st-key-c1_pill_nav {
            background: #ffffff !important;
            border-radius: 16px !important;
            padding: 8px 16px !important;
            box-shadow: 0 2px 12px rgba(15, 23, 42, 0.06) !important;
            margin-bottom: 14px !important;
            border: 1px solid #e2e8f0 !important;
        }
        .st-key-c1_pill_nav .stButton > button {
            min-height: 32px !important;
            padding: 3px 10px !important;
            font-size: 0.78rem !important;
            border-radius: 999px !important;
        }
        .st-key-c1_pill_nav button[kind="primary"],
        .st-key-c1_pill_nav button[kind="primary"] * {
            background: #0f3a7d !important;
            color: #ffffff !important;
            border-color: #0f3a7d !important;
        }
        .st-key-c1_pill_nav button[kind="secondary"],
        .st-key-c1_pill_nav button[kind="secondary"] * {
            background: #f1f5f9 !important;
            color: #334155 !important;
            border-color: #cbd5e1 !important;
        }

        /* Tighten Streamlit default top header chrome */
        header[data-testid="stHeader"] {
            height: 1.6rem !important;
            background: transparent !important;
        }

        /* Responsive & Anti-Clipping Guards across Desktop, Tablet, and Mobile */
        html, body, .stApp {
            overflow-x: hidden !important;
        }
        .block-container {
            max-width: 1120px !important;
            padding-top: 0.5rem !important;
            padding-left: 1.5rem !important;
            padding-right: 1.5rem !important;
        }
        .stButton > button {
            white-space: normal !important;
            word-break: break-word !important;
            line-height: 1.25 !important;
            min-height: 36px;
            height: auto !important;
        }

        /* Hero Banner Box (Full Artwork Visible Without Cropped Edges) */
        .st-key-c1_hero_box {
            background-color: #7cc4f5 !important;
            background-size: contain !important;
            background-position: right center !important;
            background-repeat: no-repeat !important;
            border-radius: 22px !important;
            padding: 28px 36px 26px 36px !important;
            min-height: 320px !important;
            box-shadow: 0 12px 30px rgba(2, 132, 199, 0.16) !important;
            margin-bottom: 16px !important;
            box-sizing: border-box !important;
        }
        .st-key-c1_hero_box .st-key-c1_hero_read_wrap button {
            background: linear-gradient(135deg, #fbbf24 0%, #f59e0b 65%, #f97316 100%) !important;
            color: #0f172a !important;
            border: none !important;
            border-radius: 10px !important;
            padding: 9px 16px !important;
            font-size: 0.9rem !important;
            font-weight: 800 !important;
            box-shadow: 0 4px 12px rgba(234, 88, 12, 0.28) !important;
        }
        .st-key-c1_hero_box .st-key-c1_hero_adv_wrap button {
            background: rgba(219, 234, 254, 0.92) !important;
            color: #0f3a7d !important;
            border: 1.5px solid rgba(255, 255, 255, 0.95) !important;
            border-radius: 10px !important;
            padding: 9px 16px !important;
            font-size: 0.9rem !important;
            font-weight: 800 !important;
            box-shadow: 0 4px 10px rgba(15, 23, 42, 0.08) !important;
        }

        /* Slim Icon-Above-Label Pure White Left Rail (Pin-to-Pin Match with Mockup) */
        section[data-testid="stSidebar"] {
            background: #ffffff !important;
            border-right: 1px solid #e2e8f0 !important;
            width: 132px !important;
            min-width: 128px !important;
            max-width: 140px !important;
        }
        section[data-testid="stSidebar"] > div:first-child {
            padding-top: 0.5rem !important;
            padding-left: 0.45rem !important;
            padding-right: 0.45rem !important;
        }
        section[data-testid="stSidebar"] .stButton > button {
            white-space: pre-line !important;
            word-break: keep-all !important;
            overflow-wrap: normal !important;
            text-align: center !important;
            font-size: 0.7rem !important;
            line-height: 1.25 !important;
            padding: 7px 3px !important;
            min-height: 46px !important;
            border-radius: 14px !important;
        }
        section[data-testid="stSidebar"] button[kind="primary"] {
            background: #d1fae5 !important;
            color: #065f46 !important;
            border: 1px solid #a7f3d0 !important;
            box-shadow: 0 2px 8px rgba(5, 150, 105, 0.12) !important;
        }
        section[data-testid="stSidebar"] button[kind="secondary"] {
            background: transparent !important;
            color: #5b21b6 !important;
            border: 1px solid transparent !important;
        }
        section[data-testid="stSidebar"] button[kind="secondary"]:hover {
            background: #f5f3ff !important;
            border-color: #ede9fe !important;
        }

        /* Unified Reading Island Cards (Image + Title + Tiny Class Chips + Explore button inside ONE crisp white card) */
        .st-key-c1_island_card_0,
        .st-key-c1_island_card_1,
        .st-key-c1_island_card_2,
        .st-key-c1_island_card_3 {
            background: #ffffff !important;
            border: 1.5px solid #e2e8f0 !important;
            border-radius: 18px !important;
            padding: 8px 8px 10px 8px !important;
            box-shadow: 0 6px 18px rgba(15, 23, 42, 0.06) !important;
        }
        .st-key-c1_island_card_0 button,
        .st-key-c1_island_card_1 button,
        .st-key-c1_island_card_2 button,
        .st-key-c1_island_card_3 button {
            min-height: 26px !important;
            padding: 2px 4px !important;
            font-size: 0.68rem !important;
            border-radius: 999px !important;
            background: #eff6ff !important;
            color: #1e3a8a !important;
            border: 1px solid #dbeafe !important;
            box-shadow: none !important;
        }
        .st-key-c1_island_card_0 .st-key-c1_island_exp_0 button,
        .st-key-c1_island_card_1 .st-key-c1_island_exp_1 button,
        .st-key-c1_island_card_2 .st-key-c1_island_exp_2 button,
        .st-key-c1_island_card_3 .st-key-c1_island_exp_3 button {
            min-height: 32px !important;
            font-size: 0.78rem !important;
            border-radius: 10px !important;
            background: #ffffff !important;
            color: #0f172a !important;
            border: 1.5px solid #cbd5e1 !important;
            margin-top: 4px !important;
        }

        /* 5 Balanced Playful Universe Category Cards */
        .st-key-c1_cat_cards button {
            min-height: 112px !important;
            border-radius: 22px !important;
            color: #0f172a !important;
            font-size: 1.02rem !important;
            font-weight: 800 !important;
            white-space: pre-line !important;
            line-height: 1.35 !important;
            background: #ffffff !important;
        }
        .st-key-c1_cat_0 button { border: 2px solid #7dd3fc !important; border-top: 6px solid #0099e5 !important; box-shadow: 0 6px 16px rgba(0,153,229,0.12) !important; }
        .st-key-c1_cat_1 button { border: 2px solid #fecdd3 !important; border-top: 6px solid #ff6b6b !important; box-shadow: 0 6px 16px rgba(255,107,107,0.12) !important; }
        .st-key-c1_cat_2 button { border: 2px solid #fef08a !important; border-top: 6px solid #ffd43b !important; box-shadow: 0 6px 16px rgba(255,212,59,0.18) !important; }
        .st-key-c1_cat_3 button { border: 2px solid #a7f3d0 !important; border-top: 6px solid #20c997 !important; box-shadow: 0 6px 16px rgba(32,201,151,0.12) !important; }
        .st-key-c1_cat_4 button { border: 2px solid #bae6fd !important; border-top: 6px solid #00a8e8 !important; box-shadow: 0 6px 16px rgba(0,168,232,0.12) !important; }

        /* Approved Bright Vibrant Orange Fun Activities Wave Band */
        .st-key-tks_edu_section {
            background: linear-gradient(180deg, #ea580c 0%, #e0530a 58%, #d95206 100%) !important;
            border-radius: 0 0 24px 24px !important;
            padding: 8px 24px 28px 24px !important;
            margin: -22px 0 22px 0 !important;
            box-shadow: 0 12px 28px rgba(234, 88, 12, 0.22) !important;
            overflow: visible !important;
            box-sizing: border-box !important;
        }
        .st-key-tks_edu_card_0,
        .st-key-tks_edu_card_1,
        .st-key-tks_edu_card_2,
        .st-key-tks_edu_card_3 {
            background: #ffffff !important;
            border: none !important;
            border-radius: 16px !important;
            padding: 8px 8px 6px 8px !important;
            box-shadow: 0 8px 20px rgba(15, 23, 42, 0.14) !important;
        }
        /* Seamless white card title button (zero extra chunky frame, matches mockup 1-to-1) */
        .st-key-tks_edu_btn_0 button,
        .st-key-tks_edu_btn_1 button,
        .st-key-tks_edu_btn_2 button,
        .st-key-tks_edu_btn_3 button {
            background: transparent !important;
            color: #0f172a !important;
            border: none !important;
            border-radius: 10px !important;
            font-weight: 800 !important;
            font-size: 0.92rem !important;
            min-height: 30px !important;
            padding: 4px 4px !important;
            box-shadow: none !important;
        }
        .st-key-tks_edu_btn_0 button:hover,
        .st-key-tks_edu_btn_1 button:hover,
        .st-key-tks_edu_btn_2 button:hover,
        .st-key-tks_edu_btn_3 button:hover {
            background: #fff7ed !important;
            color: #ea580c !important;
        }

        /* Unified Golden-Sand Bottom Adventure Card with Exact Palm Tree & Smiling Sun Artwork */
        .st-key-c1_bottom_cta {
            background-color: #fef3c7 !important;
            background-size: 100% 100% !important;
            background-position: center center !important;
            background-repeat: no-repeat !important;
            border: 1.5px solid #fde68a !important;
            border-radius: 20px !important;
            padding: 22px 26px 22px 26px !important;
            min-height: 145px !important;
            box-shadow: 0 8px 22px rgba(217, 119, 6, 0.14) !important;
            margin: 12px 0 10px 0 !important;
        }
        .st-key-c1_bottom_cta button {
            background: linear-gradient(135deg, #fbbf24 0%, #f59e0b 60%, #f97316 100%) !important;
            color: #0f172a !important;
            border: none !important;
            border-radius: 10px !important;
            font-weight: 800 !important;
            font-size: 0.9rem !important;
            box-shadow: 0 4px 12px rgba(234, 88, 12, 0.25) !important;
        }

        @media (max-width: 1024px) {
            div[data-testid="stHorizontalBlock"] {
                flex-wrap: wrap !important;
                gap: 0.75rem !important;
            }
            div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] {
                min-width: 240px !important;
            }
        }
        @media (max-width: 768px) {
            .st-key-c1_pill_nav { border-radius: 18px; padding: 10px 14px; }
            .st-key-c1_hero_box { padding: 16px !important; }
            .st-key-tks_edu_section { padding: 16px !important; }
            div[data-testid="stHorizontalBlock"] > div[data-testid="stColumn"] {
                min-width: 100% !important;
                width: 100% !important;
            }
            section[data-testid="stSidebar"] .stButton > button {
                font-size: 0.92rem !important;
            }
        }

        /* Global Typography */
        html, body, [class*="css"] {
            font-family: 'Nunito', 'Noto Sans Telugu', -apple-system, BlinkMacSystemFont, sans-serif;
            color: #0f172a;
        }
        h1, h2, h3, .gov-top-bar h1 {
            font-family: 'Fredoka', 'Nunito', 'Noto Sans Telugu', sans-serif !important;
        }
        .ecr-card, .metric-card {
            border-radius: 20px !important;
            box-shadow: 0 6px 18px rgba(14, 116, 144, 0.09) !important;
        }
        .stButton > button {
            border-radius: 14px !important;
            font-weight: 800 !important;
            transition: transform 0.15s ease !important;
        }
        .stButton > button:hover {
            transform: translateY(-2px);
        }

        /* Telugu Unicode text class */
        .telugu-text {
            font-family: 'Noto Sans Telugu', 'Plus Jakarta Sans', sans-serif !important;
            letter-spacing: 0.3px;
            line-height: 1.8;
        }

        /* Top Government Banner */
        .gov-top-bar {
            background: linear-gradient(90deg, #1e3a8a 0%, #1e40af 50%, #0d9488 100%);
            color: #ffffff;
            padding: 12px 24px;
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 24px;
            box-shadow: 0 4px 14px rgba(30, 58, 138, 0.12);
        }
        .gov-top-bar h1 {
            font-size: 1.35rem;
            font-weight: 700;
            margin: 0;
            color: #ffffff !important;
            display: flex;
            align-items: center;
            gap: 10px;
        }
        .gov-top-bar p {
            font-size: 0.85rem;
            margin: 2px 0 0 0;
            color: #e0e7ff;
            opacity: 0.95;
        }
        .gov-badge {
            background: rgba(255, 255, 255, 0.18);
            border: 1px solid rgba(255, 255, 255, 0.3);
            border-radius: 20px;
            padding: 5px 14px;
            font-size: 0.78rem;
            font-weight: 600;
            color: #ffffff;
            letter-spacing: 0.5px;
        }

        /* Unified Card Styles */
        .ecr-card {
            background: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 14px;
            padding: 20px 24px;
            margin-bottom: 18px;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
            transition: all 0.2s ease-in-out;
        }
        .ecr-card:hover {
            border-color: #cbd5e1;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.06);
        }

        .ecr-card-header {
            font-size: 1.1rem;
            font-weight: 700;
            color: #1e3a8a;
            margin-bottom: 12px;
            display: flex;
            align-items: center;
            gap: 8px;
        }

        /* Student Profile Card */
        .student-profile-badge {
            display: flex;
            align-items: center;
            gap: 16px;
            background: linear-gradient(135deg, #f0fdf4 0%, #e0f2fe 100%);
            border: 1px solid #bae6fd;
            border-radius: 14px;
            padding: 16px 20px;
            margin-bottom: 20px;
        }
        .student-avatar {
            font-size: 2.8rem;
            background: #ffffff;
            border-radius: 50%;
            width: 64px;
            height: 64px;
            display: flex;
            align-items: center;
            justify-content: center;
            box-shadow: 0 4px 10px rgba(0, 0, 0, 0.05);
        }

        /* Large Child-Friendly Reading Text Box */
        .reading-box-telugu {
            font-family: 'Noto Sans Telugu', sans-serif !important;
            font-size: 1.55rem;
            line-height: 2.1;
            color: #1e293b;
            background: #ffffff;
            border: 2px solid #93c5fd;
            border-radius: 16px;
            padding: 28px 32px;
            letter-spacing: 0.5px;
            box-shadow: 0 6px 18px rgba(30, 64, 175, 0.06);
        }

        .reading-box-english {
            font-family: 'Plus Jakarta Sans', sans-serif !important;
            font-size: 1.45rem;
            line-height: 2.0;
            color: #1e293b;
            background: #ffffff;
            border: 2px solid #93c5fd;
            border-radius: 16px;
            padding: 28px 32px;
            letter-spacing: 0.3px;
            box-shadow: 0 6px 18px rgba(30, 64, 175, 0.06);
        }

        /* Microphone Recording Pulse Animation */
        .mic-container {
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            padding: 24px;
            background: #f8fafc;
            border: 2px dashed #cbd5e1;
            border-radius: 16px;
            margin: 16px 0;
            text-align: center;
        }
        .mic-active {
            border-color: #ef4444;
            background: #fef2f2;
        }
        .pulse-circle {
            width: 72px;
            height: 72px;
            background: #ef4444;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            color: #ffffff;
            font-size: 2rem;
            box-shadow: 0 0 0 0 rgba(239, 68, 68, 0.7);
            animation: pulse-red 1.5s infinite;
        }
        @keyframes pulse-red {
            0% {
                transform: scale(0.95);
                box-shadow: 0 0 0 0 rgba(239, 68, 68, 0.7);
            }
            70% {
                transform: scale(1.05);
                box-shadow: 0 0 0 16px rgba(239, 68, 68, 0);
            }
            100% {
                transform: scale(0.95);
                box-shadow: 0 0 0 0 rgba(239, 68, 68, 0);
            }
        }

        /* Soundwave animation bars */
        .wave-box {
            display: flex;
            align-items: center;
            gap: 4px;
            height: 36px;
            margin: 12px 0;
        }
        .wave-bar {
            width: 5px;
            height: 100%;
            background: #ef4444;
            border-radius: 4px;
            animation: wave 1s ease-in-out infinite alternate;
        }
        .wave-bar:nth-child(1) { animation-delay: 0.1s; height: 35%; }
        .wave-bar:nth-child(2) { animation-delay: 0.3s; height: 75%; }
        .wave-bar:nth-child(3) { animation-delay: 0.2s; height: 95%; }
        .wave-bar:nth-child(4) { animation-delay: 0.4s; height: 60%; }
        .wave-bar:nth-child(5) { animation-delay: 0.15s; height: 80%; }
        .wave-bar:nth-child(6) { animation-delay: 0.35s; height: 45%; }
        .wave-bar:nth-child(7) { animation-delay: 0.25s; height: 90%; }
        .wave-bar:nth-child(8) { animation-delay: 0.45s; height: 50%; }

        @keyframes wave {
            0% { transform: scaleY(0.3); }
            100% { transform: scaleY(1.0); }
        }

        /* Color-Coded Word Token Badges for Screen 3 */
        .word-token {
            display: inline-block;
            margin: 4px 5px;
            padding: 4px 10px;
            border-radius: 8px;
            font-size: 1.28rem;
            font-weight: 500;
            line-height: 1.8;
            cursor: pointer;
            transition: all 0.15s ease;
        }
        .word-token:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.08);
        }
        .word-correct {
            background-color: #dcfce7;
            color: #15803d;
            border: 1.5px solid #86efac;
        }
        .word-mispronounced {
            background-color: #fee2e2;
            color: #b91c1c;
            border: 1.5px solid #fca5a5;
            text-decoration: underline wavy #ef4444;
        }
        .word-skipped {
            background-color: #ffedd5;
            color: #c2410c;
            border: 1.5px dashed #fdba74;
            opacity: 0.85;
        }
        .word-repeated {
            background-color: #dbeafe;
            color: #1d4ed8;
            border: 1.5px solid #93c5fd;
        }

        /* Legend Pills */
        .legend-pill {
            display: inline-flex;
            align-items: center;
            gap: 6px;
            padding: 6px 14px;
            border-radius: 20px;
            font-size: 0.85rem;
            font-weight: 600;
            margin-right: 8px;
            margin-bottom: 8px;
        }

        /* Metric Score Cards for Screen 4 & 5 */
        .metric-card {
            background: #ffffff;
            border: 1px solid #e2e8f0;
            border-radius: 12px;
            padding: 18px 20px;
            text-align: center;
            box-shadow: 0 2px 6px rgba(0, 0, 0, 0.03);
            border-top: 4px solid #3b82f6;
        }
        .metric-card.green-top { border-top-color: #10b981; }
        .metric-card.red-top { border-top-color: #ef4444; }
        .metric-card.amber-top { border-top-color: #f59e0b; }
        .metric-card.purple-top { border-top-color: #8b5cf6; }

        .metric-val {
            font-size: 2.1rem;
            font-weight: 800;
            color: #0f172a;
            line-height: 1.1;
            margin: 6px 0;
        }
        .metric-lbl {
            font-size: 0.82rem;
            font-weight: 600;
            color: #64748b;
            text-transform: uppercase;
            letter-spacing: 0.6px;
        }
        .metric-sub {
            font-size: 0.78rem;
            color: #10b981;
            font-weight: 600;
        }

        /* Status Pills */
        .status-pill {
            display: inline-block;
            padding: 3px 10px;
            border-radius: 12px;
            font-size: 0.78rem;
            font-weight: 700;
        }
        .status-advanced { background: #dcfce7; color: #15803d; }
        .status-proficient { background: #dbeafe; color: #1e40af; }
        .status-needs-support { background: #fee2e2; color: #b91c1c; }

        /* Ensure top authentication header bar is never vertically clipped */
        .block-container {
            padding-top: 3.4rem !important;
            padding-bottom: 3rem !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


# ============================================================================
# 2. SESSION STATE MANAGEMENT
# ============================================================================
def get_active_authenticated_student() -> dict:
    """
    Build the active student's profile and real database statistics strictly from the
    currently authenticated account (`authenticated_user`). Never returns demo/other user data.
    """
    auth_user = st.session_state.get("authenticated_user") or {}
    email = str(auth_user.get("email") or auth_user.get("username") or "").strip().lower()
    student_id = auth_guard.get_authenticated_user_id(auth_user)
    if not student_id:
        student_id = "USR-GUEST"
    display_name = auth_guard.derive_display_name(str(auth_user.get("full_name") or ""), email)
    summary = engine.get_student_dashboard_summary(student_id)
    grade = str(st.session_state.get("selected_grade") or auth_user.get("grade_class") or "Class 4")

    if summary["completed_assessments"] == 0:
        reading_level = "New Learner"
    elif summary["avg_accuracy"] >= 90.0:
        reading_level = "Advanced Reader (Level 4)"
    elif summary["avg_accuracy"] >= 75.0:
        reading_level = "Proficient Reader (Level 3)"
    else:
        reading_level = "Developing Reader (Level 2)"

    return {
        "student_id": student_id,
        "email": email,
        "name": display_name,
        "name_te": display_name,
        "grade": grade,
        "reading_level": reading_level,
        "preferred_lang": st.session_state.get("selected_language", "Telugu"),
        "summary": summary,
        "streak_days": summary["streak_days"],
        "completed_assessments": summary["completed_assessments"],
        "avg_accuracy": summary["avg_accuracy"],
        "avg_wpm": summary["avg_wpm"],
        "sessions_started": summary["sessions_started"],
        "achievements_earned": summary["achievements_earned"],
        "reading_progress_pct": summary["reading_progress_pct"],
    }


def init_session_state():
    """Initialize state variables cleanly scoped to the authenticated user."""
    auth_user = st.session_state.get("authenticated_user") or {}
    curr_user_id = auth_guard.get_authenticated_user_id(auth_user) or "USR-GUEST"
    prev_user_id = st.session_state.get("_akshara_active_user_key")

    # Reset per-session transient state whenever account changes so users never see prior user data
    if prev_user_id is not None and prev_user_id != curr_user_id:
        for k in (
            "live_eval_result",
            "live_eval_timestamp",
            "recorded_student_audio_bytes",
            "companion_chat_history",
            "custom_passage",
            "assessment_submitted",
            "last_assessment_used_mic",
            "role_initialized_from_auth",
            "manual_transcript_override",
            "adult_gate_unlocked",
            "adult_math_challenge",
            "t_scope_cid",
            "parent_selected_child_id",
            "selected_grade",
            "active_user_role",
        ):
            st.session_state.pop(k, None)
        st.session_state["active_screen"] = "student_dashboard"
    st.session_state["_akshara_active_user_key"] = curr_user_id

    default_grade = str(auth_user.get("grade_class") or "Class 4")
    defaults = {
        "active_screen": "student_dashboard",
        "selected_student_id": curr_user_id,
        "selected_grade": default_grade,
        "selected_language": "Telugu",
        "selected_difficulty": "Intermediate",
        "is_recording": False,
        "recording_elapsed": 0,
        "assessment_submitted": False,
        "active_word_detail": None,
        "teacher_filter_grade": "All",
        "teacher_filter_lang": "All",
        "teacher_filter_status": "All",
        "reading_font_size": "Large (పిల్లలకు అనుకూలం)",
        "live_eval_result": None,
        "live_eval_timestamp": None,
        "custom_passage": None,
        "virtual_kb_buffer": "",
        "selected_gunintham_consonant": "క",
        "companion_chat_history": [],
        "active_user_role": "Student",
        "left_menu_open": False,
        "class_picker_open": False,
        "recorded_student_audio_bytes": None,
        "recorded_student_audio_mime": "audio/wav",
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value
    st.session_state["selected_student_id"] = curr_user_id

    # Check query params for deep-linking, direct navigation, or automated preview
    try:
        requested_screen = st.query_params.get("screen")
        if requested_screen and requested_screen in [
            "student_dashboard",
            "reading_assessment",
            "reading_analysis",
            "assessment_results",
            "class_dashboard",
            "class_picker",
            "my_account",
            "reading_topics",
            "spelling_practice",
            "akshara_phonics_lab",
            "stories_world",
            "music_rhymes",
            "bilingual_library",
            "teacher_dashboard",
            "parent_dashboard",
            "learning_games",
            "help_guide",
        ]:
            st.session_state["active_screen"] = requested_screen
    except Exception:
        pass


# ============================================================================
# 3. GLOBAL HEADER, SIDEBAR NAVIGATION & FOOTER
# ============================================================================
def _activate_class_and_open_dashboard(chosen_cls: str, chosen_lang: str, target_screen: str = "class_dashboard") -> None:
    """Activate chosen class & language, load its default passage #1, and navigate cleanly."""
    import akshara_topic_catalog as catalog

    lang = "English" if str(chosen_lang).strip().lower().startswith("en") else "Telugu"
    cls = chosen_cls if chosen_cls in catalog.ALL_CLASSES else "Class 4"
    if cls in ("Pre-Primary", "Nursery", "LKG", "UKG", "Class 1", "Class 2", "Class 3"):
        new_diff = "Beginner"
    elif cls in ("Class 4", "Class 5", "Class 6", "Class 7"):
        new_diff = "Intermediate"
    else:
        new_diff = "Advanced"

    st.session_state["selected_grade"] = cls
    st.session_state["selected_language"] = lang
    st.session_state["selected_lang"] = lang
    st.session_state["selected_difficulty"] = new_diff
    st.session_state["rt_page_num"] = 1
    st.session_state["left_menu_open"] = False
    st.session_state["class_picker_open"] = False

    cls_topics = catalog.get_topics_for_class(cls, lang)
    if cls_topics:
        first_t = cls_topics[0]
        base_p = data.get_passage(lang, new_diff)
        st.session_state["custom_passage"] = {
            **base_p,
            "topic_id": first_t.get("topic_id"),
            "title": first_t["title"],
            "subtitle": f"{first_t.get('concept', 'Reading')} • {cls} • {first_t.get('difficulty_level', 'Adaptive')}",
            "concept": first_t.get("concept", "Lessons (పాఠాలు)"),
            "grade_band": cls,
            "target_wpm": first_t.get("target_wpm", base_p.get("target_wpm", 45)),
            "reference_text": first_t["reference_text"],
            "student_recognized_text": first_t["reference_text"],
            "source": first_t.get("source", "AksharaMitra Class Library"),
            "topic_svg": ds.get_topic_illustration_svg(first_t["title"], first_t.get("concept", ""), size=74),
        }
        st.session_state["active_topic_id"] = first_t.get("topic_id")
    else:
        st.session_state["custom_passage"] = None
        st.session_state["active_topic_id"] = None

    st.session_state["assessment_submitted"] = False
    st.session_state["active_user_role"] = "Student"
    st.session_state["active_screen"] = target_screen
    st.rerun()


def render_header():
    """Render clean AksharaMitra branded header with dynamic class & language indicator (no duplicate nav bar)."""
    import akshara_class_content as cc

    robot_uri = get_aksharamitra_robot_logo_b64() or get_shr_trinity_logo_b64()
    logo_html = (
        f'<img src="{robot_uri}" alt="AksharaMitra Robot" style="width: 44px; height: 44px; border-radius: 12px; object-fit: contain; background: #e0f2fe; padding: 2px;" />'
        if robot_uri
        else '<span style="font-size: 1.8rem;">🤖</span>'
    )
    active_student = get_active_authenticated_student()
    active_cls = str(st.session_state.get("selected_grade") or active_student.get("grade") or "Class 4")
    if active_cls not in cc.ALL_CLASSES:
        active_cls = "Class 4"
    active_lang = str(st.session_state.get("selected_language") or "Telugu")
    if active_lang not in ("Telugu", "English"):
        active_lang = "Telugu"

    theme_t = ds.get_age_theme_tokens(active_cls)
    with st.container(key="c1_pill_nav"):
        hdr_l, hdr_cls, hdr_te, hdr_en = st.columns([3.4, 0.95, 0.72, 0.72], gap="small", vertical_alignment="center")
        with hdr_l:
            st.markdown(
                f"""
                <div style="display:flex; align-items:center; gap:10px;">
                    {logo_html}
                    <div style="line-height:1.12;">
                        <div style="font-family:'Lobster Two', 'Noto Sans Telugu', cursive; font-weight:700; font-size:1.32rem;">
                            <span style="color:#0f3a7d;">Akshara</span><span style="color:#ea580c;">Mitra</span>
                            <span style="font-family:'Noto Sans Telugu', sans-serif; font-weight:700; font-size:0.9rem; color:#ea580c;"> &bull; అక్షరమిత్ర</span>
                        </div>
                        <div style="font-size:0.74rem; color:#0f3a7d; font-weight:700;">
                            AI Reading <span style="color:#ea580c;">Partner</span>
                        </div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with hdr_cls:
            st.markdown(
                f"""
                <div style="text-align:right;">
                    <span style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0,0,0,0);">Active Class: {_html.escape(active_cls)}</span>
                    <span style="background:#d1fae5; color:#065f46; border:1px solid #a7f3d0; padding:5px 14px; border-radius:999px; font-size:0.8rem; font-weight:800; display:inline-block; white-space:nowrap;">
                        {_html.escape(active_cls)}
                    </span>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with hdr_te:
            if st.button(
                "తెలుగు",
                key="home_lang_te",
                type="primary" if active_lang == "Telugu" else "secondary",
                use_container_width=True,
            ):
                st.session_state["selected_language"] = "Telugu"
                st.session_state["selected_lang"] = "Telugu"
                st.session_state["custom_passage"] = None
                st.rerun()
        with hdr_en:
            if st.button(
                "English",
                key="home_lang_en",
                type="primary" if active_lang == "English" else "secondary",
                use_container_width=True,
            ):
                st.session_state["selected_language"] = "English"
                st.session_state["selected_lang"] = "English"
                st.session_state["custom_passage"] = None
                st.rerun()


def render_sidebar():
    """Render the SINGLE slim left-side icon-above-label vertical navigation rail matching the approved mockup 1-to-1."""
    with st.sidebar:
        import akshara_class_content as cc_sb
        active_student = get_active_authenticated_student()
        auth_user = st.session_state.get("authenticated_user") or {}
        db_role_raw = str(auth_user.get("user_role") or "student").strip().lower()
        role_map_from_db = {"student": "Student", "teacher": "Teacher", "parent": "Parent"}
        if "role_initialized_from_auth" not in st.session_state and db_role_raw in role_map_from_db:
            st.session_state["active_user_role"] = role_map_from_db[db_role_raw]
            st.session_state["role_initialized_from_auth"] = True

        sb_cls_cur = str(st.session_state.get("selected_grade") or active_student.get("grade") or "Class 4")
        if sb_cls_cur not in cc_sb.ALL_CLASSES:
            sb_cls_cur = "Class 4"
        sb_lang_cur = str(st.session_state.get("selected_language") or "Telugu")
        if sb_lang_cur not in ("Telugu", "English"):
            sb_lang_cur = "Telugu"
        sb_cur_scr = st.session_state.get("active_screen", "student_dashboard")

        # Slim icon-above-label vertical navigation rail (matching approved mockup 1-to-1)
        with st.container(key="sb_menu_drawer"):
            # Exact 11 Navigation Items in Exact Required Order (Teacher & Parent right after Rhymes)
            drawer_items = [
                ("🏠\nHome", "student_dashboard", "Student"),
                ("🎯\nDashboard", "class_dashboard", "Student"),
                ("🎓\nClass", "class_picker", "Student"),
                ("🔤\nPhonics", "akshara_phonics_lab", "Student"),
                ("📚\nTopics", "reading_topics", "Student"),
                ("📖\nStories", "stories_world", "Student"),
                ("🎮\nGames", "learning_games", "Student"),
                ("🎵\nRhymes", "music_rhymes", "Student"),
                ("👩‍🏫\nTeacher", "teacher_dashboard", "Teacher"),
                ("👪\nParent", "parent_dashboard", "Parent"),
                ("🛟\nHelp", "help_guide", "Student"),
            ]
            for idx_d, (dlbl, dscr, drole) in enumerate(drawer_items):
                if idx_d == 8:
                    st.markdown(
                        "<hr style='border:none; border-top:1px solid #e2e8f0; margin:6px 4px;' />",
                        unsafe_allow_html=True,
                    )
                is_active = (sb_cur_scr == dscr)
                if st.button(
                    dlbl,
                    key=f"sb_drawer_{dscr}",
                    type="primary" if is_active else "secondary",
                    use_container_width=True,
                ):
                    st.session_state["active_user_role"] = drole
                    st.session_state["active_screen"] = dscr
                    st.rerun()

            if st.button(
                "👤\nMy Account",
                key="sb_drawer_my_account",
                type="primary" if sb_cur_scr == "my_account" else "secondary",
                use_container_width=True,
            ):
                st.session_state["active_user_role"] = "Student"
                st.session_state["active_screen"] = "my_account"
                st.rerun()

            # Expandable Account Details & Settings toggle (keeps user email hidden until opened)
            menu_btn_lbl = "✕\nHide" if st.session_state.get("left_menu_open", False) else "☰\nMenu"
            if st.button(menu_btn_lbl, key="sb_menu_hamburger", use_container_width=True):
                st.session_state["left_menu_open"] = not st.session_state.get("left_menu_open", False)
                st.rerun()

            if st.session_state.get("left_menu_open", False):
                safe_sb_name = _html.escape(str(active_student.get("name") or "Learner"))
                safe_sb_email = _html.escape(str(active_student.get("email") or "Not provided"))
                safe_sb_id = _html.escape(str(active_student.get("student_id") or "USR-GUEST"))
                st.markdown(
                    f"""
                    <div style="background:#f8fafc; border:1.5px solid #d1fae5; border-radius:12px; padding:10px 12px; margin:8px 0; font-size:0.82rem; color:#0f172a; line-height:1.45; word-break:break-word;">
                        <div style="font-weight:800; color:#065f46; margin-bottom:2px;">{safe_sb_name}</div>
                        <div style="font-size:0.76rem; color:#475569;">ID: <code>{safe_sb_id}</code> &bull; Class: <b>{_html.escape(sb_cls_cur)}</b></div>
                        <div style="font-size:0.78rem; color:#0f172a; margin-top:4px;">📧 {safe_sb_email}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                with st.expander("⚙️ Account Settings", expanded=False):
                    sb_lang = st.radio("Language (భాష):", ["Telugu", "English"], index=(0 if sb_lang_cur == "Telugu" else 1), horizontal=True, key="sb_set_lang")
                    sb_cls = st.selectbox("Class (తరగతి):", cc_sb.ALL_CLASSES, index=cc_sb.ALL_CLASSES.index(sb_cls_cur), key="sb_set_cls")
                    if st.button("Apply & Open Dashboard ➜", key="sb_set_apply", type="primary", use_container_width=True):
                        _activate_class_and_open_dashboard(sb_cls, sb_lang, "class_dashboard")

            if st.button("🚪 Sign Out", key="sb_drawer_sign_out", use_container_width=True):
                try:
                    if "guest" in st.query_params:
                        del st.query_params["guest"]
                except Exception:
                    pass
                st.session_state["left_menu_open"] = False
                auth_guard.clear_authenticated_session()
                st.rerun()

        st.markdown("---")
        st.markdown("#### ℹ️ About AksharaMitra")
        st.caption(
            "**AksharaMitra (అక్షరమిత్ర)** is a student-focused bilingual reading and learning companion by **SHR Trinity**, "
            "designed for Pre-Primary through Class 10.\n\n"
            "*ప్రతి చిన్నారి స్వరం వినిపించాలి • ప్రతి చదువు మెరుగుపడాలి*"
        )


def render_class_picker_page():
    """Render clean, responsive Class & Language Selection screen opened from Hamburger -> Class."""
    import akshara_class_content as cc

    active_student = get_active_authenticated_student()
    curr_cls = str(st.session_state.get("selected_grade") or active_student.get("grade") or "Class 4")
    if curr_cls not in cc.ALL_CLASSES:
        curr_cls = "Class 4"
    curr_lang = str(st.session_state.get("selected_language") or "Telugu")
    if curr_lang not in ("Telugu", "English"):
        curr_lang = "Telugu"

    ds.render_module_hero(
        "🎓 Select Your Class (తరగతి ఎంచుకోండి)",
        "Choose your language and class to open your personalized dashboard, passages, stories, rhymes, and spelling.",
        badge_text="CLASS & LANGUAGE SELECTOR",
        icon="🎓",
    )

    sel_lang = st.radio(
        "Preferred Reading Language (భాష):",
        ["Telugu", "English"],
        index=(0 if curr_lang == "Telugu" else 1),
        horizontal=True,
        key="cp_page_lang",
    )
    if sel_lang != curr_lang:
        st.session_state["selected_language"] = sel_lang
        st.session_state["selected_lang"] = sel_lang

    for grp in cc.CLASS_GROUPS:
        st.markdown(
            f"""
            <div style="background:{grp['bg']}; border-left:5px solid {grp['accent']}; border-radius:14px; padding:12px 16px; margin:12px 0 8px 0;">
                <div style="font-weight:800; font-size:1.05rem; color:#0f172a;">{_html.escape(grp['title'])}</div>
                <div style="font-size:0.84rem; color:#475569;">{_html.escape(grp['subtitle'])}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        grp_classes = grp["classes"]
        per_row = 3 if len(grp_classes) > 4 else 2
        for r_i in range(0, len(grp_classes), per_row):
            chunk = grp_classes[r_i : r_i + per_row]
            cols = st.columns(len(chunk), gap="medium")
            for c_j, c_name in enumerate(chunk):
                with cols[c_j]:
                    if st.button(
                        f"🎓 {c_name}",
                        key=f"cp_btn_{c_name}",
                        type="primary" if curr_cls == c_name else "secondary",
                        use_container_width=True,
                    ):
                        _activate_class_and_open_dashboard(c_name, sel_lang, "class_dashboard")


def render_my_account_page():
    """Render My Account & User Profile screen opened cleanly from the left Hamburger Menu."""
    import akshara_class_content as cc

    student = get_active_authenticated_student()
    summary = student["summary"]
    wallet = learn_engine.get_star_wallet(student["student_id"])
    curr_cls = str(st.session_state.get("selected_grade") or student.get("grade") or "Class 4")
    if curr_cls not in cc.ALL_CLASSES:
        curr_cls = "Class 4"
    curr_lang = str(st.session_state.get("selected_language") or "Telugu")
    if curr_lang not in ("Telugu", "English"):
        curr_lang = "Telugu"

    ds.render_module_hero(
        f"👤 My Account — {student['name']}",
        "Your registered profile details, reading progress, and quick study tools.",
        badge_text="USER PROFILE & ACCOUNT",
        icon="👤",
    )

    p1, p2 = st.columns([1.2, 1.0], gap="large")
    with p1:
        safe_name = _html.escape(str(student.get("name") or "Learner"))
        safe_email = _html.escape(str(student.get("email") or "Not provided"))
        safe_id = _html.escape(str(student.get("student_id") or "USR-GUEST"))
        safe_lvl = _html.escape(str(student.get("reading_level") or "New Learner"))
        st.markdown(
            f"""
            <div style="background:#ffffff; border:2px solid #bae6fd; border-radius:20px; padding:20px 24px; box-shadow:0 8px 20px rgba(0,153,229,0.08);">
                <h3 style="margin:0 0 12px 0; color:#1e3a8a;">🪪 User Profile</h3>
                <div style="font-size:0.95rem; line-height:1.9; color:#0f172a;">
                    <div><b>Full Name:</b> {safe_name}</div>
                    <div><b>Registered Email:</b> {safe_email}</div>
                    <div><b>Account ID:</b> <code>{safe_id}</code></div>
                    <div><b>Active Class:</b> {_html.escape(curr_cls)}</div>
                    <div><b>Language:</b> {_html.escape(curr_lang)}</div>
                    <div><b>Reading Level:</b> {safe_lvl}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with p2:
        st.markdown(
            f"""
            <div style="background:#ffffff; border:2px solid #a7f3d0; border-radius:20px; padding:20px 24px; box-shadow:0 8px 20px rgba(32,201,151,0.10);">
                <h3 style="margin:0 0 12px 0; color:#0f172a;">🌟 Learning Summary</h3>
                <div style="display:grid; grid-template-columns:repeat(2,minmax(110px,1fr)); gap:10px;">
                    <div style="background:#f0f9ff; border-radius:14px; padding:12px; text-align:center;"><div style="font-size:1.35rem; font-weight:800; color:#0099e5;">{summary['sessions_started']}</div><div style="font-size:0.78rem; color:#475569;">Sessions</div></div>
                    <div style="background:#fef9c3; border-radius:14px; padding:12px; text-align:center;"><div style="font-size:1.35rem; font-weight:800; color:#d97706;">{wallet['available_stars']}</div><div style="font-size:0.78rem; color:#475569;">Available Stars</div></div>
                    <div style="background:#ecfdf5; border-radius:14px; padding:12px; text-align:center;"><div style="font-size:1.35rem; font-weight:800; color:#059669;">{summary['completed_assessments']}</div><div style="font-size:0.78rem; color:#475569;">Assessments</div></div>
                    <div style="background:#fdf2f8; border-radius:14px; padding:12px; text-align:center;"><div style="font-size:1.35rem; font-weight:800; color:#db2777;">{summary['streak_days']}d</div><div style="font-size:0.78rem; color:#475569;">Streak</div></div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("#### 🧰 Extra Study & Progress Tools")
    extra_tools = [
        ("🎙️ Reading Assessment", "reading_assessment"),
        ("✏️ Spelling Studio", "spelling_practice"),
        ("📅 Daily Challenges", "daily_challenges"),
        ("🛍️ Robot Reward Shop", "reward_shop"),
        ("🗂️ Bilingual Library", "bilingual_library"),
        ("🔍 AI Reading Analysis", "reading_analysis"),
        ("📊 Results & Remedial", "assessment_results"),
    ]
    for r_i in range(0, len(extra_tools), 4):
        chunk = extra_tools[r_i : r_i + 4]
        t_cols = st.columns(len(chunk), gap="medium")
        for c_j, (tlbl, tscr) in enumerate(chunk):
            with t_cols[c_j]:
                if st.button(tlbl, key=f"acct_tool_{tscr}", use_container_width=True):
                    st.session_state["active_screen"] = tscr
                    st.rerun()


# ============================================================================
# 4. SCREEN 1: STUDENT DASHBOARD
# ============================================================================
def render_student_dashboard():
    """Render personalized Student Dashboard strictly from the authenticated user's real DB records."""
    student = get_active_authenticated_student()
    summary = student["summary"]
    safe_name = _html.escape(student["name"])
    safe_email = _html.escape(student["email"] or "Not provided")
    initial_char = _html.escape(student["name"][0].upper() if student["name"] else "L")
    is_new_user = (summary["sessions_started"] == 0 and summary["completed_records"] == 0)

    robot_uri = get_aksharamitra_robot_logo_b64()
    robot_img_html = (
        f'<img src="{robot_uri}" alt="AksharaMitra Robot Buddy" style="width: 145px; height: 145px; border-radius: 28px; object-fit: contain; background: #ffffff; padding: 8px; box-shadow: 0 10px 24px rgba(0,0,0,0.2);" />'
        if robot_uri
        else '<div style="font-size: 4.5rem; line-height: 1;">🤖</div>'
    )

    wallet = learn_engine.get_star_wallet(student["student_id"])
    outfit_icons = {"default": "", "outfit_space": "👨‍🚀", "outfit_scholar": "🎓", "outfit_hero": "🦸"}
    sticker_icons = {"none": "", "sticker_star": "🌟", "sticker_lotus": "🪷", "sticker_rocket": "🚀"}
    buddy_badge = f"{outfit_icons.get(wallet['equipped']['outfit'], '')} {sticker_icons.get(wallet['equipped']['sticker'], '')}".strip()

    # Helper to load cropped reference homescreen assets cleanly as base64 data URIs
    import base64 as _b64
    def _hs_uri(fname: str) -> str:
        fp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", "homescreen", fname)
        if os.path.exists(fp):
            with open(fp, "rb") as _f:
                return "data:image/png;base64," + _b64.b64encode(_f.read()).decode("utf-8")
        return ""

    hero_full_uri = _hs_uri("island_hero_full.png") or _hs_uri("island_hero_scene.png") or _hs_uri("hero_scene.png")

    import akshara_class_content as cc
    curr_lang = st.session_state.get("selected_language", "Telugu")
    if curr_lang not in ("Telugu", "English"):
        curr_lang = "Telugu"
    curr_cls = str(st.session_state.get("selected_grade") or student.get("grade") or "Class 4")
    if curr_cls not in cc.ALL_CLASSES:
        curr_cls = "Class 4"

    age_band = ds.get_age_group(curr_cls)
    theme_t = ds.get_age_theme_tokens(curr_cls)
    if age_band in ("group_c_middle", "group_d_senior"):
        is_senior = (age_band == "group_d_senior")
        hero_title = (
            "Precision Reading, Fluency &amp; Analytical Mastery"
            if is_senior
            else "Master Bilingual Reading, Vocabulary &amp; Comprehension"
        )
        hero_sub = (
            "Structured Telugu &amp; English reading assessments, WCPM pace benchmarks, and class-aligned literary passages."
            if is_senior
            else "Build strong reading fluency, word clarity, and comprehension across structured Telugu &amp; English passages."
        )
        st.markdown(
            f"""
            <div style="background:{theme_t['hero_grad']}; color:#ffffff; border-radius:{theme_t['radius']}; padding:24px 28px; margin-bottom:14px; box-shadow:{theme_t['hero_shadow']}; border-bottom:{theme_t['border_bottom']};">
                <span style="background:{theme_t['badge_bg']}; color:{theme_t['badge_fg']}; padding:4px 12px; border-radius:999px; font-size:0.78rem; font-weight:800;">
                    🎓 Welcome back, {safe_name} &bull; {_html.escape(curr_cls)} &bull; {_html.escape(curr_lang)}
                </span>
                <h1 style="margin:12px 0 8px 0; color:#ffffff; font-size:1.85rem; line-height:1.2;">{hero_title}</h1>
                <p style="margin:0 0 14px 0; color:{theme_t['sub_fg']}; font-size:0.95rem; line-height:1.5;">{hero_sub}</p>
                <div style="display:grid; grid-template-columns:repeat(auto-fit,minmax(130px,1fr)); gap:10px;">
                    <div style="background:rgba(255,255,255,0.12); border-radius:10px; padding:10px 12px;"><div style="font-size:1.25rem; font-weight:800;">{summary['completed_assessments']}</div><div style="font-size:0.76rem; color:{theme_t['sub_fg']};">Assessments</div></div>
                    <div style="background:rgba(255,255,255,0.12); border-radius:10px; padding:10px 12px;"><div style="font-size:1.25rem; font-weight:800;">{int(round(summary['reading_progress_pct']))}%</div><div style="font-size:0.76rem; color:{theme_t['sub_fg']};">Reading Progress</div></div>
                    <div style="background:rgba(255,255,255,0.12); border-radius:10px; padding:10px 12px;"><div style="font-size:1.25rem; font-weight:800;">{summary['streak_days']}d</div><div style="font-size:0.76rem; color:{theme_t['sub_fg']};">Active Streak</div></div>
                    <div style="background:rgba(255,255,255,0.12); border-radius:10px; padding:10px 12px;"><div style="font-size:1.25rem; font-weight:800;">{wallet['available_stars']}</div><div style="font-size:0.76rem; color:{theme_t['sub_fg']};">Stars Earned</div></div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        hc1, hc2, hc3 = st.columns(3, gap="medium")
        with hc1:
            if st.button(f"🎯 Open {curr_cls} Dashboard ➜", key="c1_hero_adv_btn", type="primary", use_container_width=True):
                st.session_state["active_screen"] = "class_dashboard"
                st.rerun()
        with hc2:
            if st.button("🎙️ Start Reading Assessment", key="c1_hero_read_btn", use_container_width=True):
                st.session_state["active_screen"] = "reading_assessment"
                st.rerun()
        with hc3:
            if st.button("📚 Browse Class Topics", key="c1_hero_shop_btn", use_container_width=True):
                st.session_state["active_screen"] = "reading_topics"
                st.rerun()
    else:
        import akshara_home_exact
        logo_uri = get_aksharamitra_robot_logo_b64() or get_shr_trinity_logo_b64()
        akshara_home_exact.render_exact_student_home(
            curr_cls=curr_cls,
            curr_lang=curr_lang,
            safe_name=safe_name,
            is_new_user=is_new_user,
            logo_uri=logo_uri,
            reading_progress_pct=float(summary.get("reading_progress_pct", 0.0)),
            streak_days=int(summary.get("streak_days", 0)),
            available_stars=int(wallet.get("available_stars", 0)),
            completed_assessments=int(summary.get("completed_assessments", 0)),
        )
        return

    if is_new_user and not st.session_state.get("is_guest_preview", False):
        st.info(
            "Your reading journey starts here! Complete your first reading activity to see your progress and achievements."
        )
    elif is_new_user:
        st.markdown(
            '<span style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0,0,0,0);">Your reading journey starts here!</span>',
            unsafe_allow_html=True,
        )

    # READING ISLANDS — Select Your Class + Exact Mini Floating Palm Island & Dotted Trail Decoration
    mini_deco_u = _hs_uri("mini_island_deco.png")
    mini_deco_html = (
        f'<img src="{mini_deco_u}" alt="" style="height:44px; width:auto; vertical-align:middle; margin-left:10px; display:inline-block;" />'
        if mini_deco_u
        else ""
    )
    st.markdown(
        f"""
        <div style="text-align:center; margin:10px 0 2px 0;">
            <span style="background:#f87171; color:#ffffff; padding:4px 14px; border-radius:999px; font-size:0.7rem; font-weight:800; letter-spacing:0.06em;">READING ISLANDS</span>
        </div>
        <div style="text-align:center; margin:2px 0 16px 0; display:flex; align-items:center; justify-content:center;">
            <h2 style='color:#0f172a; font-family:Fredoka,sans-serif; font-size:1.75rem; margin:0; display:inline-block;'>Select Your Class</h2>
            {mini_deco_html}
        </div>
        """,
        unsafe_allow_html=True,
    )

    programs = [
        ("Pre-Primary – UKG", _hs_uri("island_prog_1.png") or _hs_uri("prog_1.png"), ["Pre-Primary", "Nursery", "LKG", "UKG"]),
        ("Classes 1 – 2", _hs_uri("island_prog_2.png") or _hs_uri("prog_2.png"), ["Class 1", "Class 2"]),
        ("Classes 3 – 5", _hs_uri("island_prog_3.png") or _hs_uri("prog_3.png"), ["Class 3", "Class 4", "Class 5"]),
        ("Classes 6 – 10", _hs_uri("island_prog_4.png") or _hs_uri("prog_4.png"), ["Class 6", "Class 7", "Class 8", "Class 9", "Class 10"]),
    ]
    active_band_idx = next((i for i, (_, _, cls_l) in enumerate(programs) if curr_cls in cls_l), -1)
    if active_band_idx >= 0:
        st.markdown(
            f"""<style>
            .st-key-c1_island_card_{active_band_idx} {{ border: 2.5px solid #f59e0b !important; background: #fffdf5 !important; box-shadow: 0 8px 22px rgba(245, 158, 11, 0.16) !important; }}
            .st-key-c1_island_card_{active_band_idx} button {{ background: #fef3c7 !important; color: #78350f !important; border-color: #fde68a !important; }}
            .st-key-c1_island_card_{active_band_idx} .st-key-c1_island_exp_{active_band_idx} button {{ background: #fde68a !important; color: #0f172a !important; border-color: #f59e0b !important; }}
            </style>""",
            unsafe_allow_html=True,
        )
    prog_cols = st.columns(4, gap="medium")
    for idx_p, (p_title, p_img, p_classes) in enumerate(programs):
        with prog_cols[idx_p]:
            with st.container(key=f"c1_island_card_{idx_p}"):
                p_img_html = (
                    f'<img src="{p_img}" alt="{p_title}" style="width:100%; aspect-ratio:16/11; object-fit:cover; border-radius:12px; margin-bottom:8px; display:block;" />'
                    if p_img
                    else '<div style="font-size:2.8rem; text-align:center;">🏝️</div>'
                )
                st.markdown(
                    f"""
                    <div style="text-align:center; margin-bottom:6px;">
                        {p_img_html}
                        <div style="font-weight:800; font-size:0.95rem; color:#0f172a;">{p_title}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                per_btn_row = 3 if len(p_classes) == 3 else (2 if len(p_classes) >= 4 else len(p_classes))
                for pair_i in range(0, len(p_classes), per_btn_row):
                    row_cls = p_classes[pair_i : pair_i + per_btn_row]
                    sub_cols = st.columns(len(row_cls), gap="small")
                    for sub_j, c_name in enumerate(row_cls):
                        with sub_cols[sub_j]:
                            if st.button(
                                c_name,
                                key=f"home_cls_{c_name}",
                                type="primary" if curr_cls == c_name else "secondary",
                                use_container_width=True,
                            ):
                                _activate_class_and_open_dashboard(c_name, curr_lang, "class_dashboard")
                with st.container(key=f"c1_island_exp_{idx_p}"):
                    default_band_cls = curr_cls if curr_cls in p_classes else p_classes[0]
                    if st.button("Explore →", key=f"home_band_exp_{idx_p}", use_container_width=True):
                        _activate_class_and_open_dashboard(default_band_cls, curr_lang, "class_dashboard")

    # Sculpted Organic Bright Vibrant Orange Wave Cap with translucent wave highlight (1-to-1 with mockup!)
    st.markdown(
        """
        <div style="width:100%; line-height:0; margin-top:24px; overflow:hidden; border-radius:24px 24px 0 0;">
            <svg viewBox="0 0 1200 64" preserveAspectRatio="none" style="width:100%; height:48px; display:block;">
                <path d="M0,22 C240,-8 480,48 760,22 C960,4 1100,32 1200,12 L1200,64 L0,64 Z" fill="#fb923c" opacity="0.65"></path>
                <path d="M0,30 C260,2 500,54 780,26 C980,8 1110,36 1200,18 L1200,64 L0,64 Z" fill="#ea580c"></path>
            </svg>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Bright Vibrant Orange "Fun Activities" Wave Section (matching finalized image 1-to-1!)
    with st.container(key="tks_edu_section"):
        st.markdown(
            """
            <div style="text-align:center; color:#ffffff; padding:0 0 16px 0;">
                <h2 style="margin:0 0 4px 0; color:#ffffff; font-family:Fredoka,sans-serif; font-size:1.85rem; line-height:1.2;">
                    Fun Activities
                </h2>
                <p style="color:#ffedd5; font-size:0.94rem; margin:0;">
                    Discover learning through games, stories, and songs
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        act_cols = st.columns(4, gap="medium")
        circ_acts = [
            (_hs_uri("island_act_1.png") or _hs_uri("act_1.png"), "Letters & Phonics", "akshara_phonics_lab"),
            (_hs_uri("island_act_2.png") or _hs_uri("act_4.png"), "Stories", "stories_world"),
            (_hs_uri("island_act_3.png") or _hs_uri("act_3.png"), "Games", "learning_games"),
            (_hs_uri("island_act_4.png") or _hs_uri("act_2.png"), "Music & Rhymes", "music_rhymes"),
        ]
        for a_idx, (a_img, a_lbl, a_scr) in enumerate(circ_acts):
            with act_cols[a_idx]:
                with st.container(key=f"tks_edu_card_{a_idx}"):
                    a_inner = (
                        f'<img src="{a_img}" alt="{a_lbl}" style="width:100%; aspect-ratio:16/11; border-radius:12px; object-fit:cover; display:block;" />'
                        if a_img
                        else '<div style="height:100px; border-radius:12px; background:#fff7ed;"></div>'
                    )
                    st.markdown(a_inner, unsafe_allow_html=True)
                    with st.container(key=f"tks_edu_btn_{a_idx}"):
                        if st.button(a_lbl, key=f"tks_edu_go_{a_idx}", use_container_width=True):
                            st.session_state["active_screen"] = a_scr
                            st.rerun()

    # Unified Warm Golden-Sand Bottom Adventure CTA Card using exact cropped palm-tree & smiling-sun artwork!
    bottom_cta_u = _hs_uri("bottom_cta_bg.png")
    if bottom_cta_u:
        st.markdown(
            f"""<style>.st-key-c1_bottom_cta {{ background-image: url("{bottom_cta_u}") !important; }}</style>""",
            unsafe_allow_html=True,
        )
    with st.container(key="c1_bottom_cta"):
        st.markdown(
            f"""
            <div style="text-align:center; padding:4px 48px 10px 48px;">
                <h2 style="margin:0 0 6px 0; color:#0f172a; font-family:Fredoka,sans-serif; font-size:1.52rem;">
                    Ready for your next Reading Island Adventure?
                </h2>
                <p style="margin:0; color:#334155; font-size:0.9rem; font-weight:600;">
                    Explore bilingual Telugu &amp; English stories, phonics, and fun language games for <b>{_html.escape(curr_cls)}</b>.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        _, cta_mid, _ = st.columns([1.45, 0.72, 1.45])
        with cta_mid:
            if st.button("Start Reading →", key="hs_qs_go", type="primary", use_container_width=True):
                _activate_class_and_open_dashboard(curr_cls, curr_lang, "reading_assessment")

    if summary["completed_assessments"] > 0 and summary.get("recent_assessments"):
        st.markdown("<br>", unsafe_allow_html=True)
        with st.expander(f"📜 Recent Progress for {safe_name} ({summary['completed_assessments']} assessments)", expanded=False):
            recent_history = []
            for row in summary["recent_assessments"]:
                raw_acc = row.get("accuracy_pct")
                acc_val = float(raw_acc) if raw_acc is not None else None
                st_lbl = (
                    "Unassessable"
                    if acc_val is None
                    else ("Advanced" if acc_val >= 90 else ("Proficient" if acc_val >= 75 else "Developing"))
                )
                recent_history.append({
                    "Date": str(row.get("created_at", ""))[:16],
                    "Language": row.get("language", "Telugu"),
                    "Passage": row.get("passage_title", ""),
                    "Grade": row.get("grade", student["grade"]),
                    "Score": f"{round(acc_val)}/100" if acc_val is not None else "—",
                    "WPM": row.get("wpm") if row.get("wpm") is not None else "—",
                    "Accuracy": f"{acc_val}%" if acc_val is not None else "Unassessable",
                    "Status": st_lbl,
                })
            st.dataframe(pd.DataFrame(recent_history), use_container_width=True, hide_index=True)

# ============================================================================
# 5. SCREEN 2: READING ASSESSMENT & LISTEN-AND-FOLLOW SCREEN
# ============================================================================
def render_reading_assessment():
    """Render Reading Assessment: Listen-and-Follow Karaoke Player, Real Audio Capture, STT & Live Word Alignment."""
    import akshara_topic_catalog as catalog

    student = get_active_authenticated_student()
    lang = st.session_state.get("selected_language", "Telugu")
    if lang not in ("Telugu", "English"):
        lang = "Telugu"
    diff = st.session_state.get("selected_difficulty", "Intermediate")
    active_cls = str(st.session_state.get("selected_grade") or student.get("grade") or "Class 4")
    if active_cls not in catalog.ALL_CLASSES:
        active_cls = "Class 4"

    cls_topics = catalog.get_topics_for_class(active_cls, lang)
    custom_p = st.session_state.get("custom_passage")
    if custom_p and isinstance(custom_p, dict) and custom_p.get("reference_text"):
        passage = custom_p
    elif cls_topics:
        first_t = cls_topics[0]
        base_p = data.get_passage(lang, diff)
        passage = {
            **base_p,
            "topic_id": first_t.get("topic_id"),
            "title": first_t["title"],
            "subtitle": f"{first_t.get('concept', 'Reading')} • {active_cls} • {first_t.get('difficulty_level', 'Adaptive')}",
            "concept": first_t.get("concept", "Lessons (పాఠాలు)"),
            "grade_band": active_cls,
            "target_wpm": first_t.get("target_wpm", base_p.get("target_wpm", 45)),
            "reference_text": first_t["reference_text"],
            "student_recognized_text": first_t["reference_text"],
            "source": first_t.get("source", "AksharaMitra Class Library"),
            "topic_svg": ds.get_topic_illustration_svg(first_t["title"], first_t.get("concept", ""), size=74),
        }
        st.session_state["custom_passage"] = passage
        st.session_state["active_topic_id"] = first_t.get("topic_id")
    else:
        passage = data.get_passage(lang, diff)

    # Clean 4-button navigation header (no giant expander or duplicate class selector)
    nav_b1, nav_b2, nav_b3, nav_b4 = st.columns([1.05, 1.05, 1.05, 1.05])
    with nav_b1:
        if st.button("← Class Dashboard", key="btn_back_to_cd", use_container_width=True):
            st.session_state["active_screen"] = "class_dashboard"
            st.rerun()
    with nav_b2:
        if st.button("📚 Browse Topics", key="btn_ra_topics", use_container_width=True):
            st.session_state["active_screen"] = "reading_topics"
            st.rerun()
    with nav_b3:
        if st.button("✏️ Practice Spelling", key="btn_ra_spell", use_container_width=True):
            st.session_state["active_screen"] = "spelling_practice"
            st.rerun()
    with nav_b4:
        if st.button("⏭ Next Topic", key="btn_ra_next_topic", type="primary", use_container_width=True):
            if cls_topics:
                cur_id = st.session_state.get("active_topic_id") or passage.get("topic_id")
                cur_idx = 0
                for idx_t, t_item in enumerate(cls_topics):
                    if (cur_id and t_item.get("topic_id") == cur_id) or t_item.get("title") == passage.get("title"):
                        cur_idx = idx_t
                        break
                next_t = cls_topics[(cur_idx + 1) % len(cls_topics)]
                ui_comp._activate_topic_for_reading(next_t, navigate_to_reader=False)

    st.caption(f"Active Student: **{student['name']}** | Class: **{active_cls}** | Language: **{lang}**")

    ds.render_module_hero(
        f"🎙️ AI Reading Assessment: {passage['title']}",
        f"{passage.get('grade_band', passage.get('grade', 'Nursery–Class 10'))} • Target Pace: {passage['target_wpm']} Words/Min • Voice: Manideep",
        badge_text="READING STUDIO",
        icon="🎙️",
    )
    f_col1, f_col2 = st.columns([3, 1])
    with f_col1:
        _active_cls = str(st.session_state.get("selected_grade") or student.get("grade") or "Class 4")
        _young = ds.is_young_class(_active_cls)
        _concept = str(passage.get("concept") or "Lessons (పాఠాలు)")
        _pal = ds.get_concept_card_palette(_concept, young=_young)
        _svg = passage.get("topic_svg") or ds.get_topic_illustration_svg(passage.get("title", ""), _concept, size=64)
        st.markdown(
            f"""
            <div style="background:{_pal['bg']}; border:1.8px solid {_pal['border']}; border-radius:{'20px' if _young else '12px'}; padding:12px 16px; display:flex; align-items:center; gap:14px; box-shadow:0 6px 18px rgba(15,23,42,0.06);">
                <div style="flex-shrink:0;">{_svg}</div>
                <div>
                    <span style="background:{_pal['pill_bg']}; color:{_pal['pill_fg']}; padding:3px 10px; border-radius:999px; font-size:0.74rem; font-weight:800;">
                        {_html.escape(_concept)} • {_html.escape(passage.get('grade_band', _active_cls))}
                    </span>
                    <div style="font-weight:800; font-size:1.08rem; color:#0f172a; margin-top:4px;">{_html.escape(passage.get('title', 'Reading Passage'))}</div>
                    <div style="font-size:0.8rem; color:#475569;">{_html.escape(passage.get('subtitle', ''))}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with f_col2:
        font_choice = st.selectbox(
            "🔠 Text Size (అక్షర పరిమాణం):",
            ["Standard (1.35rem)", "Large - Child Friendly (1.6rem)", "Extra Large - Dyslexia Friendly (1.9rem)"],
            index=1,
            key="assess_font_size_sel",
        )
    font_px = "1.35rem" if "Standard" in font_choice else ("1.9rem" if "Extra" in font_choice else "1.6rem")

    # Interactive Listen-and-Follow Karaoke Component (Instant Pipelined Manideep + Word-by-Word Click & Highlighting)
    st.markdown("#### 🔊 Listen-and-Follow Guided Reading (వినండి మరియు అనుసరించండి)")
    ui_comp.render_voice_badge("reading_assessment")
    vb_lang = "te" if lang == "Telugu" else "en"
    vb_js = voice_cfg.get_voicebox_client_js_snippet()
    words_list = passage["reference_text"].split()
    words_spans_html = " ".join(
        f'<span id="karaoke-w-{i}" class="kr-w-span" data-idx="{i}" data-word="{_html.escape(w, quote=True)}" style="padding: 2px 5px; border-radius: 6px; transition: all 0.16s ease; cursor: pointer; display:inline-block;">{_html.escape(w)}</span>'
        for i, w in enumerate(words_list)
    )
    passage_json = json.dumps(passage["reference_text"]).replace("</", "<\\/")
    words_json = json.dumps(words_list).replace("</", "<\\/")

    karaoke_html = f"""
    <div style="font-family: 'Plus Jakarta Sans', 'Noto Sans Telugu', sans-serif; background: #fffbeb; border: 2px solid #fde68a; border-radius: 16px; padding: 20px 24px;">
        <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px; margin-bottom: 10px; padding-bottom: 10px; border-bottom: 1px solid #fde68a;">
            <div style="display: flex; gap: 8px; flex-wrap: wrap;">
                <button id="kr-btn-normal" type="button" style="background: #1e40af; color: white; border: none; border-radius: 8px; padding: 8px 14px; font-weight: 700; cursor: pointer;">▶️ Listen Normal Pace</button>
                <button id="kr-btn-slow" type="button" style="background: #0d9488; color: white; border: none; border-radius: 8px; padding: 8px 14px; font-weight: 700; cursor: pointer;">🐢 Slow Pace (మెల్లగా)</button>
                <button id="kr-pause-btn" type="button" style="background: #f59e0b; color: white; border: none; border-radius: 8px; padding: 8px 12px; font-weight: 700; cursor: pointer; display: none;">⏸ Pause</button>
                <button id="kr-replay-btn" type="button" style="background: #7c3aed; color: white; border: none; border-radius: 8px; padding: 8px 12px; font-weight: 700; cursor: pointer; display: none;">🔁 Replay</button>
                <button id="kr-stop-btn" type="button" style="background: #dc2626; color: white; border: none; border-radius: 8px; padding: 8px 14px; font-weight: 700; cursor: pointer;">⏹ Stop</button>
            </div>
            <div style="font-size: 0.84rem; color: #92400e; font-weight: 600;">
                💡 Tap ANY word below to hear Manideep pronounce only that word!
            </div>
        </div>
        <div id="karaoke-status" style="font-size: 0.84rem; font-weight: 700; color: #1e3a8a; margin-bottom: 10px;">
            🎙️ Manideep Ready — Press Listen for instant sentence-by-sentence reading, or click any word.
        </div>
        <div id="karaoke-passage-box" style="font-size: {font_px}; line-height: 2.15; color: #0f172a; font-weight: 500; font-family: 'Noto Sans Telugu', 'Plus Jakarta Sans', sans-serif; background: #fffdf7; border: 1.5px solid #e2e8f0; border-left: 5px solid #0284c7; border-radius: 16px; padding: 18px 22px; overflow-wrap: break-word;">
            {words_spans_html}
        </div>
    </div>
    <script>
        (function() {{
            {vb_js}
            const PASSAGE_WORDS = {words_json};
            const FULL_PASSAGE_TEXT = {passage_json};
            const VB_LANG = "{vb_lang}";
            const PASSAGE_SENTENCES = splitIntoSentences(FULL_PASSAGE_TEXT);
            const SENTENCE_WORD_RANGES = (() => {{
                const ranges = [];
                let cursor = 0;
                for (let s = 0; s < PASSAGE_SENTENCES.length; s++) {{
                    const cnt = Math.max(1, PASSAGE_SENTENCES[s].trim().split(/\\s+/).length);
                    const start = cursor;
                    const end = (s === PASSAGE_SENTENCES.length - 1) ? PASSAGE_WORDS.length : Math.min(PASSAGE_WORDS.length, start + cnt);
                    ranges.push([start, Math.max(start + 1, end)]);
                    cursor = end;
                }}
                return ranges;
            }})();

            const statusEl = document.getElementById("karaoke-status");
            const btnNormal = document.getElementById("kr-btn-normal");
            const btnSlow = document.getElementById("kr-btn-slow");
            const pauseBtn = document.getElementById("kr-pause-btn");
            const replayBtn = document.getElementById("kr-replay-btn");
            const stopBtn = document.getElementById("kr-stop-btn");

            let _playRunId = 0;
            let _lastMode = "passage";
            let _lastText = FULL_PASSAGE_TEXT;
            let _lastRate = "normal";
            let _lastWordIdx = -1;

            function clearHighlights() {{
                for (let i = 0; i < PASSAGE_WORDS.length; i++) {{
                    const el = document.getElementById("karaoke-w-" + i);
                    if (el) {{
                        el.style.background = "transparent";
                        el.style.color = "#0f172a";
                        el.style.fontWeight = "500";
                    }}
                }}
            }}

            function highlightWord(idx) {{
                clearHighlights();
                const el = document.getElementById("karaoke-w-" + idx);
                if (el) {{
                    el.style.background = "#fde047";
                    el.style.color = "#1e3a8a";
                    el.style.fontWeight = "800";
                }}
            }}

            function cleanWordToken(raw) {{
                return (raw || "").replace(/^[\\s"'.,!?;:()\\[\\]“”‘’]+|[\\s"'.,!?;:()\\[\\]“”‘’]+$/g, "");
            }}

            function appendActionBtn(label, bg, onClick) {{
                const b = document.createElement("button");
                b.type = "button";
                b.textContent = label;
                b.style.cssText = "margin-left:8px;background:" + bg + ";color:#fff;border:none;border-radius:6px;padding:2px 9px;cursor:pointer;font-weight:700;";
                b.addEventListener("click", onClick);
                statusEl.appendChild(b);
            }}

            function stopKaraokeReading(quiet) {{
                _playRunId++;
                stopAksharaAudio();
                pauseBtn.innerText = "⏸ Pause";
                clearHighlights();
                if (!quiet) {{
                    statusEl.style.color = "#475569";
                    statusEl.textContent = "⏹ Stopped. Press Listen or Replay anytime.";
                }}
            }}

            async function playSingleWord(cleaned, rateMode, wordIdx) {{
                stopKaraokeReading(true);
                const myRun = ++_playRunId;
                _lastMode = "word";
                _lastText = cleaned;
                _lastRate = rateMode || "normal";
                _lastWordIdx = typeof wordIdx === "number" ? wordIdx : -1;

                statusEl.style.color = "#0369a1";
                statusEl.textContent = "⏳ Manideep speaking word: '" + cleaned + "'...";

                try {{
                    const item = await fetchVoiceboxWavUrl("reading_assessment", cleaned, VB_LANG, _lastRate);
                    if (myRun !== _playRunId) return;
                    const aud = new Audio(item.url);
                    _vbActiveAudio = aud;
                    pauseBtn.style.display = "inline-block";
                    replayBtn.style.display = "inline-block";
                    pauseBtn.innerText = "⏸ Pause";
                    if (_lastWordIdx >= 0) highlightWord(_lastWordIdx);

                    aud.onplay = () => {{
                        _notifyBus("speech_start");
                        statusEl.style.color = "#047857";
                        statusEl.textContent = "🔊 Manideep: '" + cleaned + "' (" + _lastRate + ")";
                    }};
                    aud.onpause = () => {{
                        if (!aud.ended && aud.currentTime > 0 && aud.currentTime < (aud.duration || 1e9)) {{
                            _notifyBus("speech_end");
                            pauseBtn.innerText = "▶️ Resume";
                        }}
                    }};
                    aud.onended = () => {{
                        _notifyBus("speech_end");
                        pauseBtn.innerText = "⏸ Pause";
                        if (myRun !== _playRunId) return;
                        statusEl.style.color = "#1e3a8a";
                        statusEl.textContent = "✅ Pronounced '" + cleaned + "' — Replay or try recording it!";
                        appendActionBtn("🐢 Hear Slow", "#0d9488", () => playSingleWord(cleaned, "slow", _lastWordIdx));
                    }};
                    aud.onerror = () => {{
                        _notifyBus("speech_end");
                        statusEl.style.color = "#b91c1c";
                        statusEl.textContent = "⚠️ Word audio failed.";
                        appendActionBtn("Retry", "#b91c1c", () => playSingleWord(cleaned, _lastRate, _lastWordIdx));
                    }};
                    await aud.play();
                }} catch (err) {{
                    _notifyBus("speech_end");
                    if (myRun !== _playRunId) return;
                    statusEl.style.color = "#b91c1c";
                    statusEl.textContent = "⚠️ Voicebox error: " + (err && err.message ? err.message : err);
                    appendActionBtn("Retry", "#b91c1c", () => playSingleWord(cleaned, _lastRate, _lastWordIdx));
                }}
            }}

            async function playPassagePipelined(rateMode) {{
                stopKaraokeReading(true);
                const myRun = ++_playRunId;
                _lastMode = "passage";
                _lastText = FULL_PASSAGE_TEXT;
                _lastRate = rateMode || "normal";
                _lastWordIdx = -1;

                const sents = PASSAGE_SENTENCES.length ? PASSAGE_SENTENCES : [FULL_PASSAGE_TEXT];
                statusEl.style.color = "#0369a1";
                statusEl.textContent = "⚡ Starting Manideep (" + _lastRate + ")...";

                prefetchVoiceboxSentences("reading_assessment", sents.slice(0, 3), VB_LANG, _lastRate);
                pauseBtn.style.display = "inline-block";
                replayBtn.style.display = "inline-block";
                pauseBtn.innerText = "⏸ Pause";

                try {{
                    for (let i = 0; i < sents.length; i++) {{
                        if (myRun !== _playRunId) return;
                        if (i + 1 < sents.length && _getVoiceboxApiBase().indexOf("127.0.0.1:17493") === -1) {{
                            fetchVoiceboxWavUrl("reading_assessment", sents[i + 1], VB_LANG, _lastRate).catch(() => null);
                        }}
                        const item = await fetchVoiceboxWavUrl("reading_assessment", sents[i], VB_LANG, _lastRate);
                        if (myRun !== _playRunId) return;

                        const [wStart, wEnd] = SENTENCE_WORD_RANGES[i] || [0, PASSAGE_WORDS.length];
                        await new Promise((resolve, reject) => {{
                            const aud = new Audio(item.url);
                            _vbActiveAudio = aud;
                            aud.onplay = () => {{
                                _notifyBus("speech_start");
                                statusEl.style.color = "#047857";
                                statusEl.textContent = "🔊 Manideep reading sentence " + (i + 1) + " of " + sents.length + " (" + _lastRate + ")";
                            }};
                            aud.ontimeupdate = () => {{
                                if (myRun !== _playRunId || !aud.duration || aud.duration <= 0) return;
                                const frac = Math.min(0.999, aud.currentTime / aud.duration);
                                const spanLen = Math.max(1, wEnd - wStart);
                                const idx = Math.min(PASSAGE_WORDS.length - 1, wStart + Math.floor(frac * spanLen));
                                highlightWord(idx);
                            }};
                            aud.onpause = () => {{
                                if (!aud.ended && aud.currentTime > 0 && aud.currentTime < (aud.duration || 1e9)) {{
                                    _notifyBus("speech_end");
                                    pauseBtn.innerText = "▶️ Resume";
                                    statusEl.style.color = "#92400e";
                                    statusEl.textContent = "⏸ Paused — Click Resume to continue.";
                                }}
                            }};
                            aud.onended = () => {{
                                _notifyBus("speech_end");
                                pauseBtn.innerText = "⏸ Pause";
                                resolve();
                            }};
                            aud.onerror = () => {{
                                _notifyBus("speech_end");
                                reject(new Error("Audio playback failed on sentence " + (i + 1)));
                            }};
                            aud.play().catch(reject);
                        }});
                    }}
                    if (myRun !== _playRunId) return;
                    clearHighlights();
                    statusEl.style.color = "#1e3a8a";
                    statusEl.textContent = "✅ Finished reading passage! Click Replay anytime, or tap Record below.";
                }} catch (err) {{
                    _notifyBus("speech_end");
                    if (myRun !== _playRunId) return;
                    statusEl.style.color = "#b91c1c";
                    statusEl.textContent = "⚠️ Voicebox unavailable: " + (err && err.message ? err.message : err);
                    appendActionBtn("Retry", "#b91c1c", () => playPassagePipelined(_lastRate));
                }}
            }}

            btnNormal.addEventListener("click", () => playPassagePipelined("normal"));
            btnSlow.addEventListener("click", () => playPassagePipelined("slow"));
            stopBtn.addEventListener("click", () => stopKaraokeReading(false));
            pauseBtn.addEventListener("click", () => {{
                if (!_vbActiveAudio) return;
                if (_vbActiveAudio.paused) {{
                    _vbActiveAudio.play();
                    pauseBtn.innerText = "⏸ Pause";
                    _notifyBus("speech_start");
                }} else {{
                    _vbActiveAudio.pause();
                }}
            }});
            replayBtn.addEventListener("click", () => {{
                if (_lastMode === "word" && _lastText) {{
                    playSingleWord(_lastText, _lastRate, _lastWordIdx);
                }} else {{
                    playPassagePipelined(_lastRate);
                }}
            }});
            document.querySelectorAll(".kr-w-span").forEach((el) => {{
                el.addEventListener("click", () => {{
                    const cleaned = cleanWordToken(el.dataset.word || el.innerText);
                    if (!cleaned) return;
                    const idx = parseInt(el.dataset.idx || "-1", 10);
                    playSingleWord(cleaned, "normal", isNaN(idx) ? -1 : idx);
                }});
            }});

            // Pre-warm initial sentence(s) immediately so Listen plays right away
            if (PASSAGE_SENTENCES.length > 0) {{
                prefetchVoiceboxSentences("reading_assessment", PASSAGE_SENTENCES.slice(0, 2), VB_LANG, "normal");
            }}
        }})();
    </script>
    """
    components.html(karaoke_html, height=340, scrolling=True)

    st.caption("💡 Student Instruction: Record your voice reading the passage aloud using the live microphone below, or test with your spoken transcript for instant AI word-by-word diagnosis.")

    # Real Audio Capture & AI Speech Evaluation Console
    col_mic, col_controls = st.columns([1.15, 1], gap="large")

    with col_mic:
        st.markdown("#### 🎤 Live Student Voice Recording (విద్యార్థి స్వర రికార్డింగ్)")
        ws_mic_data = _capture_audio_input(
            "Click Start Recording to read aloud:",
            key="akshara_live_mic",
            language=lang,
            sample_rate=8000,
        )
        uploaded_wav = st.file_uploader(
            "Or upload a recorded reading audio file (.wav / .mp3 / .m4a / .ogg / .webm):",
            type=["wav", "mp3", "m4a", "ogg", "webm"],
            key="akshara_audio_upload",
        )
        st.caption("Tip: Read clearly for up to 60 seconds per recording turn, or upload an audio file.")

        active_audio_bytes, active_audio_mime, browser_live_txt, mic_dur_sec = _extract_captured_audio(ws_mic_data)
        active_filename = "student_reading.wav"
        capture_method = "microphone"
        if not active_audio_bytes and uploaded_wav is not None:
            active_audio_bytes = uploaded_wav.read()
            active_filename = uploaded_wav.name or "student_reading.wav"
            capture_method = "file_upload"
            ext = active_filename.lower()
            active_audio_mime = (
                "audio/mpeg" if ext.endswith(".mp3")
                else ("audio/mp4" if ext.endswith(".m4a")
                else ("audio/ogg" if ext.endswith(".ogg")
                else ("audio/webm" if ext.endswith(".webm") else "audio/wav")))
            )

        if st.session_state.get("akshara_stt_error"):
            st.error(st.session_state["akshara_stt_error"])

        if active_audio_bytes and len(active_audio_bytes) > 400:
            st.session_state["recorded_student_audio_bytes"] = active_audio_bytes
            st.session_state["recorded_student_audio_mime"] = active_audio_mime
            st.success(f"✅ Captured {round(len(active_audio_bytes)/1024.0, 1)} KB student audio! Ready for AI transcription & alignment.")
            if browser_live_txt:
                st.caption(f"🎙️ **Live Recognized Preview:** {browser_live_txt}")
            if st.button("🧠 Transcribe & Analyze Recorded Audio Now", key="btn_run_real_stt", type="primary", use_container_width=True):
                with st.spinner("Transcribing student speech and aligning with reference passage..."):
                    stt_meta = engine.transcribe_reading_audio(
                        active_audio_bytes,
                        language=lang,
                        filename_hint=active_filename,
                        browser_transcript=browser_live_txt,
                    )
                    recognized_txt = (stt_meta.get("text") or "").strip()
                    if not recognized_txt:
                        reason = stt_meta.get("rejected_reason") or stt_meta.get("error") or "No speech detected in the recording."
                        st.session_state["akshara_stt_error"] = (
                            f"⚠️ Could not transcribe recording ({reason}). "
                            "Please speak clearly closer to the microphone, or test manually on the right."
                        )
                        st.rerun()

                    st.session_state["akshara_stt_error"] = ""
                    measured_dur = stt_meta.get("audio_metrics", {}).get("duration_sec") or mic_dur_sec or 0.0
                    dur_s = float(measured_dur)
                    eval_res = engine.align_and_evaluate_reading(
                        reference_text=passage["reference_text"],
                        spoken_transcript=recognized_txt,
                        duration_sec=dur_s,
                        target_wpm=passage.get("target_wpm", 65),
                        language=lang,
                        class_level=student["grade"],
                    )
                    st.session_state["live_eval_result"] = eval_res
                    st.session_state["live_eval_timestamp"] = datetime.utcnow().strftime("%d %b %Y")
                    st.session_state["last_assessment_used_mic"] = (capture_method == "microphone")
                    engine.save_reading_assessment_to_db(
                        student_id=student["student_id"],
                        student_name=student["name"],
                        grade=student["grade"],
                        language=lang,
                        difficulty=diff,
                        passage_title=passage["title"],
                        reference_text=passage["reference_text"],
                        eval_result=eval_res,
                        user_email=student["email"],
                        assessment_method=capture_method,
                    )
                    st.session_state["active_screen"] = "reading_analysis"
                    st.rerun()

    with col_controls:
        if os.environ.get("AKSHARA_ALLOW_MANUAL_TEST_MODE") == "1":
            st.markdown("#### ✍️ Live Speech Transcript & QA Simulation Mode")
            default_sim_text = passage.get("student_recognized_text") or passage["reference_text"]
            spoken_text_input = st.text_area(
                "Student Spoken Transcript (QA test override — never counts toward Mastery Certificates):",
                value=default_sim_text,
                height=115,
                key="manual_transcript_override",
            )
            reading_dur_input = st.slider(
                "Reading Duration (Seconds):",
                min_value=10,
                max_value=120,
                value=int(passage.get("expected_duration_sec", 42)),
                key="reading_dur_slider",
            )

            if st.button(
                "✅ Run QA Transcript Alignment Test ➔",
                key="btn_submit_reading",
                type="primary",
                use_container_width=True,
            ):
                eval_res = engine.align_and_evaluate_reading(
                    reference_text=passage["reference_text"],
                    spoken_transcript=spoken_text_input,
                    duration_sec=float(reading_dur_input),
                    target_wpm=passage.get("target_wpm", 65),
                    language=lang,
                    class_level=student["grade"],
                )
                st.session_state["live_eval_result"] = eval_res
                st.session_state["live_eval_timestamp"] = datetime.utcnow().strftime("%d %b %Y")
                st.session_state["last_assessment_used_mic"] = False
                engine.save_reading_assessment_to_db(
                    student_id=student["student_id"],
                    student_name=student["name"],
                    grade=student["grade"],
                    language=lang,
                    difficulty=diff,
                    passage_title=passage["title"],
                    reference_text=passage["reference_text"],
                    eval_result=eval_res,
                    user_email=student["email"],
                    assessment_method="manual_test",
                )
                st.session_state["is_recording"] = False
                st.session_state["assessment_submitted"] = True
                st.session_state["active_screen"] = "reading_analysis"
                st.rerun()
        else:
            st.markdown("#### 🎯 How Microphone Reading Assessment Works")
            st.markdown(
                """
                <div class="ecr-card" style="border-left: 4px solid #0099e5; background: #f0f9ff;">
                    <div class="ecr-card-header">🎙️ Authentic Voice Reading Required</div>
                    <ol style="font-size: 0.92rem; color: #334155; line-height: 1.7; padding-left: 18px; margin-bottom: 8px;">
                        <li>Tap <b>Listen to Passage</b> first to hear the correct pronunciation.</li>
                        <li>Tap <b>Start Recording</b> on the left and read the passage aloud clearly.</li>
                        <li>Press <b>Stop &amp; Save</b>, then click <b>Transcribe &amp; Analyze Recorded Audio Now</b>.</li>
                    </ol>
                    <p style="font-size: 0.84rem; color: #475569; margin: 0;">
                        🔒 Only verified microphone reading recordings count toward Reading Accuracy, WCPM Fluency, and Class Mastery Certificates.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )


_AKSHARA_MIC_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", "akshara_mic")
_akshara_mic_component = (
    components.declare_component("akshara_mic", path=_AKSHARA_MIC_DIR)
    if os.path.isdir(_AKSHARA_MIC_DIR)
    else None
)


def _capture_audio_input(label: str, key: str, language: str = "Telugu", sample_rate: int = 16000):
    """Capture browser microphone audio via WebSocket custom component (browser WebSpeech disabled unless explicitly approved)."""
    lang_code = "te-IN" if (language or "").strip().lower().startswith("te") else "en-IN"
    allow_browser_sr = os.environ.get("AKSHARA_ALLOW_BROWSER_WEBSPEECH") == "1"
    if _akshara_mic_component is not None:
        try:
            st.caption(label)
            return _akshara_mic_component(lang=lang_code, enable_browser_sr=allow_browser_sr, key=key, default=None)
        except Exception:
            pass
    if not hasattr(st, "audio_input"):
        return None
    try:
        return st.audio_input(label, sample_rate=sample_rate, key=f"{key}_native")
    except TypeError:
        return st.audio_input(label, key=f"{key}_native")


def _extract_captured_audio(mic_val):
    """Decode `(audio_bytes, mime, live_transcript, duration_sec)` from custom mic or st.audio_input."""
    if isinstance(mic_val, dict):
        b64 = mic_val.get("audio_b64")
        if not b64:
            return None, "audio/wav", "", None
        try:
            return (
                base64.b64decode(b64),
                mic_val.get("mime") or "audio/wav",
                (mic_val.get("live_transcript") or "").strip(),
                mic_val.get("duration_sec"),
            )
        except Exception:
            return None, "audio/wav", "", None
    if mic_val is not None and hasattr(mic_val, "getvalue"):
        return (
            mic_val.getvalue(),
            getattr(mic_val, "type", None) or "audio/wav",
            "",
            None,
        )
    return None, "audio/wav", "", None


# ============================================================================
# 6. SCREEN 3: READING ANALYSIS SCREEN
# ============================================================================
def render_reading_analysis():
    """Render Reading Analysis strictly from the logged-in user's live or persisted assessment."""
    ds.render_module_hero(
        "🔍 AI Word-Level Reading Analysis",
        "Inspect word-by-word pronunciation accuracy, skipped words, and audio comparison.",
        badge_text="READING DIAGNOSTICS",
        icon="🔍",
    )
    student = get_active_authenticated_student()
    lang = st.session_state["selected_language"]
    diff = st.session_state["selected_difficulty"]
    base_passage = st.session_state.get("custom_passage") or data.get_passage(lang, diff)
    live_res = st.session_state.get("live_eval_result")

    if not live_res:
        user_hist = engine.get_student_assessment_history(student["student_id"], limit=1)
        if not user_hist:
            ds.render_branded_empty_state(
                f"Welcome, {student['name']}!",
                "Complete your first reading assessment to view your personal word-by-word AI analysis.",
                button_label="Go to Reading Assessment ➔",
                target_screen="reading_assessment",
                key="btn_analysis_start_assess",
            )
            return
        latest = user_hist[0]
        try:
            stored_words = json.loads(latest.get("word_alignment_json") or "[]")
        except Exception:
            stored_words = []
        live_res = engine.align_and_evaluate_reading(
            reference_text=latest.get("reference_text") or base_passage["reference_text"],
            spoken_transcript=latest.get("spoken_transcript") or "",
            duration_sec=max(5.0, float(latest.get("duration_sec") or 30.0)),
            target_wpm=base_passage.get("target_wpm", 65),
            language=latest.get("language") or lang,
        ) if not stored_words else {
            "accuracy_pct": float(latest.get("accuracy_pct") or 0.0),
            "wpm": int(latest.get("wpm") or 0),
            "fluency_score": float(latest.get("fluency_score") or 0.0),
            "pronunciation_score": float(latest.get("pronunciation_score") or 0.0),
            "overall_score": round(float(latest.get("accuracy_pct") or 0.0)),
            "total_words": int(latest.get("total_words") or len(stored_words)),
            "correct_words": int(latest.get("correct_words") or 0),
            "mispronounced_words": len(json.loads(latest.get("mispronounced_words") or "[]")),
            "skipped_words": len(json.loads(latest.get("skipped_words") or "[]")),
            "word_analysis": stored_words,
            "student_transcript": latest.get("spoken_transcript") or "",
        }
        base_passage = {
            **base_passage,
            "title": latest.get("passage_title") or base_passage["title"],
            "reference_text": latest.get("reference_text") or base_passage["reference_text"],
        }

    if live_res:
        metrics = live_res
        word_tokens = [
            {
                "word": w["word"],
                "status": "mispronounced" if w["status"] == "needs_work" else w["status"],
                "spoken": w.get("spoken", w["word"]),
                "note": w.get("issue", ""),
            }
            for w in live_res.get("word_analysis", [])
        ]
        student_rec_text = live_res.get("student_transcript") or base_passage.get("student_recognized_text", "")
        obs_list = live_res.get("ai_observations", base_passage.get("observations", []))
        rec_list = live_res.get("recommendations", base_passage.get("recommendations", []))
        passage = {
            **base_passage,
            "metrics": metrics,
            "word_tokens": word_tokens,
            "student_recognized_text": student_rec_text,
            "observations": obs_list,
            "recommendations": rec_list,
        }
    else:
        passage = base_passage
        metrics = passage["metrics"]

    # Top Context bar
    col_nav, col_jump = st.columns([1, 1])
    with col_nav:
        if st.button("← Back to Assessment", key="btn_back_to_assess"):
            st.session_state["active_screen"] = "reading_assessment"
            st.rerun()
    with col_jump:
        if st.button("📊 View Full Scorecard & Report ➔", key="btn_goto_results", type="primary"):
            st.session_state["active_screen"] = "assessment_results"
            st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)

    # Title Banner
    acc_display = f"{metrics['accuracy_pct']}%" if metrics.get("accuracy_pct") is not None else "Unassessable"
    wpm_display = f"{metrics['wpm']} WPM" if metrics.get("wpm") is not None else "—"
    st.markdown(
        f"""
        <div style="background: linear-gradient(90deg, #1e3a8a 0%, #0d9488 100%); color: white; padding: 18px 24px; border-radius: 14px; margin-bottom: 22px;">
            <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
                <div>
                    <h2 style="margin: 0; font-size: 1.4rem; color: #ffffff;">🔍 AI Reading Analysis (కృత్రిమ మేధ స్వర విశ్లేషణ)</h2>
                    <p style="margin: 4px 0 0 0; color: #e0f2fe; font-size: 0.9rem;">
                        Student: <b>{student['name']}</b> ({student['name_te']}) • Passage: <b>{passage['title']}</b>
                    </p>
                </div>
                <div style="text-align: right;">
                    <span class="gov-badge" style="background: rgba(255, 255, 255, 0.25); font-size: 0.95rem;">
                        Accuracy: {acc_display} • Speed: {wpm_display}
                    </span>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if metrics.get("audio_reliable") is False:
        st.warning(
            f"⚠️ **Recording Unassessable:** {metrics.get('audio_status_reason', 'Audio did not meet minimum reliability criteria.')} "
            "No reading errors were counted and no scores were awarded. Please record again clearly."
        )

    # Legend Card
    st.markdown(
        """
        <div class="ecr-card" style="padding: 14px 20px; background: #ffffff;">
            <div style="font-size: 0.88rem; font-weight: 700; color: #475569; margin-bottom: 8px;">
                COLOR-CODED READING LEGEND (పదాల విశ్లేషణ రంగుల సూచిక):
            </div>
            <div style="display: flex; flex-wrap: wrap; gap: 8px;">
                <span class="legend-pill" style="background: #dcfce7; color: #15803d; border: 1px solid #86efac;">
                    🟢 Correctly Read (సరిగ్గా చదివినవి)
                </span>
                <span class="legend-pill" style="background: #fee2e2; color: #b91c1c; border: 1px solid #fca5a5;">
                    🔴 Mispronounced (ఉచ్చారణ లోపం)
                </span>
                <span class="legend-pill" style="background: #ffedd5; color: #c2410c; border: 1px dashed #fdba74;">
                    🟠 Skipped (వదిలివేసినవి)
                </span>
                <span class="legend-pill" style="background: #dbeafe; color: #1d4ed8; border: 1px solid #93c5fd;">
                    🔵 Repeated (పునరావృతం)
                </span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Word-by-Word Annotated Reading Viewer
    st.markdown("#### 📑 Word-by-Word Annotated Speech Evaluation")

    word_badges_html = []
    for token in passage["word_tokens"]:
        status = token["status"]
        word = token["word"]
        spoken = token.get("spoken", word)
        note = token.get("note", "")

        css_class = f"word-token word-{status}"
        title_attr = f"{status.capitalize()}: '{word}'"
        if note:
            title_attr += f" ({note})"

        badge_html = f'<span class="{css_class}" title="{title_attr}">{word}</span>'
        word_badges_html.append(badge_html)

    passage_html = " ".join(word_badges_html)

    st.markdown(
        f"""
        <div class="ecr-card" style="background: #ffffff; border: 2px solid #bae6fd; padding: 24px 28px; line-height: 2.3;">
            <div class="telugu-text" style="font-size: 1.35rem;">
                {passage_html}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Detailed Error Token Inspection Cards + Student Voice Replay & Comparison Studio (AM-6)
    st.markdown("##### 🔎 Identified Phonetic & Fluency Deviations (లోపాల విశ్లేషణ & స్వర పోలిక)")
    deviations = [t for t in passage["word_tokens"] if t["status"] != "correct"]
    recorded_audio_bytes = st.session_state.get("recorded_student_audio_bytes")
    recorded_audio_mime = st.session_state.get("recorded_student_audio_mime", "audio/wav")
    tts_lang_code = "te-IN" if lang == "Telugu" else "en-IN"

    if deviations:
        dev_cols = st.columns(min(4, len(deviations)))
        for idx, dev in enumerate(deviations):
            with dev_cols[idx % len(dev_cols)]:
                status_color = {
                    "mispronounced": "#fee2e2",
                    "skipped": "#ffedd5",
                    "repeated": "#dbeafe",
                }.get(dev["status"], "#f1f5f9")
                border_color = {
                    "mispronounced": "#fca5a5",
                    "skipped": "#fdba74",
                    "repeated": "#93c5fd",
                }.get(dev["status"], "#cbd5e1")
                text_color = {
                    "mispronounced": "#b91c1c",
                    "skipped": "#c2410c",
                    "repeated": "#1d4ed8",
                }.get(dev["status"], "#334155")

                clean_w = dev["word"].strip(".,!?;:\"'()")
                if lang == "Telugu" and any(0x0C00 <= ord(c) <= 0x0C7F for c in clean_w):
                    w_breakdown = " + ".join(s["akshara"] for s in engine.segment_telugu_aksharas(clean_w))
                else:
                    w_breakdown = engine.decode_english_word_phonics(clean_w)["blend_guide"]

                st.markdown(
                    f"""
                    <div style="background: {status_color}; border: 1.5px solid {border_color}; border-radius: 12px; padding: 12px 14px; min-height: 140px; margin-bottom: 8px;">
                        <span class="status-pill" style="background: white; color: {text_color}; font-size: 0.72rem;">
                            {dev['status'].upper()}
                        </span>
                        <div style="font-size: 1.2rem; font-weight: 800; color: #0f172a; margin: 6px 0 2px 0;">
                            {dev['word']}
                        </div>
                        <div style="font-size: 0.82rem; color: #475569;">
                            <b>Spoken:</b> <span style="color: {text_color};">{dev.get('spoken', '(omitted)')}</span>
                        </div>
                        <div style="font-size: 0.78rem; color: #1e3a8a; margin-top: 3px;">
                            <b>Breakdown:</b> <code>{w_breakdown}</code>
                        </div>
                        <div style="font-size: 0.76rem; color: #64748b; margin-top: 4px;">
                            {dev.get('note', '')}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

        # Interactive Voice Comparison & Word Re-Practice Panel (AM-6)
        st.markdown(
            """
            <div class="ecr-card" style="background: #f8fafc; border: 1.5px solid #93c5fd; margin-top: 12px;">
                <div class="ecr-card-header">🎧 Compare Expected Pronunciation vs. Your Recorded Voice &amp; Practise Again</div>
            """,
            unsafe_allow_html=True,
        )
        comp_c1, comp_c2, comp_c3 = st.columns([1.15, 1.15, 1.3], gap="medium")

        with comp_c1:
            st.markdown("**1️⃣ Hear Expected Pronunciation**")
            dev_words_clean = [d["word"].strip(".,!?;:\"'()") for d in deviations]
            import html as _h
            vb_lang = "te" if lang == "Telugu" else "en"
            vb_js = voice_cfg.get_voicebox_client_js_snippet()
            word_buttons_html = " ".join(
                f"""<button data-word="{_h.escape(w, quote=True)}" onclick="speakExpectedWord(this.dataset.word, 'normal')" style="background:#1e40af; color:#fff; border:none; border-radius:8px; padding:7px 12px; margin:3px; font-weight:700; cursor:pointer; font-family:'Plus Jakarta Sans','Noto Sans Telugu',sans-serif;">🔊 {_h.escape(w)}</button>"""
                f"""<button data-word="{_h.escape(w, quote=True)}" onclick="speakExpectedWord(this.dataset.word, 'slow')" style="background:#0d9488; color:#fff; border:none; border-radius:8px; padding:7px 10px; margin:3px; font-weight:600; cursor:pointer; font-family:'Plus Jakarta Sans','Noto Sans Telugu',sans-serif;">🐢 Slow</button>"""
                for w in dev_words_clean
            )
            tts_compare_html = f"""
            <div style="font-family:'Plus Jakarta Sans','Noto Sans Telugu',sans-serif; padding:4px 0;">
                <div style="font-size:0.8rem; color:#475569; margin-bottom:6px;">Click a flagged word below to hear Manideep's Voicebox teacher pronunciation:</div>
                <div>{word_buttons_html}</div>
                <div id="cmp-vb-status" style="font-size:0.78rem; color:#1e3a8a; font-weight:700; margin-top:6px;"></div>
            </div>
            <script>
                {vb_js}
                const cmpStatus = document.getElementById("cmp-vb-status");
                async function speakExpectedWord(txt, rateMode) {{
                    const cleaned = (txt || "").trim();
                    if (!cleaned) return;
                    stopAksharaAudio();
                    cmpStatus.style.color = "#0369a1";
                    cmpStatus.innerText = "⏳ Manideep pronouncing '" + cleaned + "'...";
                    try {{
                        const item = await fetchVoiceboxWavUrl("reading_assessment", cleaned, "{vb_lang}", rateMode || "normal");
                        const aud = new Audio(item.url);
                        _vbActiveAudio = aud;
                        aud.onplay = () => {{ _notifyBus("speech_start"); cmpStatus.style.color = "#047857"; cmpStatus.innerText = "🔊 Playing Manideep: '" + cleaned + "'"; }};
                        aud.onended = () => {{ _notifyBus("speech_end"); }};
                        aud.onerror = () => {{ _notifyBus("speech_end"); cmpStatus.style.color = "#b91c1c"; cmpStatus.innerText = "⚠️ Audio playback failed."; }};
                        await aud.play();
                    }} catch (err) {{
                        _notifyBus("speech_end");
                        cmpStatus.style.color = "#b91c1c";
                        cmpStatus.innerText = "⚠️ Voicebox unavailable: " + (err && err.message ? err.message : err);
                    }}
                }}
            </script>
            """
            components.html(tts_compare_html, height=130, scrolling=True)

        with comp_c2:
            st.markdown("**2️⃣ Replay Your Recorded Reading**")
            if recorded_audio_bytes and len(recorded_audio_bytes) > 400:
                st.caption("Listen to your own actual microphone/uploaded recording to compare:")
                st.audio(recorded_audio_bytes, format=recorded_audio_mime)
            else:
                st.info(
                    "🎙️ No live microphone audio was recorded in this session (transcript evaluation mode was used). "
                    "Record your voice on Screen 2 or use the Word Re-Practice mic on the right to hear your own voice replay!"
                )

        with comp_c3:
            st.markdown("**3️⃣ Practise Flagged Word Again**")
            practice_target = st.selectbox(
                "Select word to practise:",
                options=[d["word"].strip(".,!?;:\"'()") for d in deviations],
                key="analysis_repractice_word_sel",
            )
            repractice_mic = _capture_audio_input(
                f"Record yourself saying '{practice_target}':",
                key="analysis_word_retry_mic",
                language=lang,
                sample_rate=8000,
            )
            retry_bytes, _, retry_live_txt, _ = _extract_captured_audio(repractice_mic)

            if retry_bytes and len(retry_bytes) > 300:
                st.caption("🎧 Replay your word practice attempt:")
                st.audio(retry_bytes, format="audio/wav")
                if st.button("✅ Check My Word Pronunciation", key="btn_check_retry_word_mic", type="primary"):
                    stt_retry = engine.transcribe_reading_audio(
                        retry_bytes,
                        language=lang,
                        filename_hint="word_retry.wav",
                        browser_transcript=retry_live_txt,
                    )
                    spoken_retry = (stt_retry.get("text") or "").strip()
                    if not spoken_retry:
                        reason = stt_retry.get("rejected_reason") or stt_retry.get("error") or "No speech detected."
                        st.warning(f"⚠️ Could not hear a clear spoken attempt ({reason}). Please speak clearly and try again.")
                    else:
                        res_retry = engine.align_and_evaluate_reading(practice_target, spoken_retry, duration_sec=2.5, language=lang)
                        sc = res_retry["pronunciation_score"]
                        if sc >= 85:
                            st.success(f"🌟 Great job! You pronounced '{practice_target}' with {sc}% accuracy!")
                        else:
                            st.warning(f"🟠 Recognized: '{spoken_retry}' ({sc}% match). Listen to the Slow model and try once more!")
            else:
                retry_text_in = st.text_input(
                    f"Or test pronunciation match for '{practice_target}':",
                    value=practice_target,
                    key="analysis_word_retry_text",
                )
                if st.button("🎯 Verify Word Practice", key="btn_verify_word_retry_txt"):
                    res_retry = engine.align_and_evaluate_reading(practice_target, retry_text_in, duration_sec=2.5, language=lang)
                    sc = res_retry["pronunciation_score"]
                    if sc >= 85:
                        st.success(f"🌟 Excellent! '{practice_target}' matched at {sc}% accuracy!")
                    else:
                        st.warning(f"🟠 Match score: {sc}%. Keep practising the syllable breakdown!")
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Side-by-Side: Reference Text vs Student-Recognized Text
    st.markdown("#### ⚖️ Reference Text vs. Student-Recognized Text")
    col_ref, col_rec = st.columns(2, gap="medium")

    with col_ref:
        st.markdown(
            f"""
            <div class="ecr-card" style="border-left: 4px solid #10b981; height: 100%;">
                <div style="display: flex; align-items: center; gap: 8px; font-weight: 700; color: #15803d; margin-bottom: 8px;">
                    <span>📖 Reference Passage (ఆదర్శ పాఠం)</span>
                </div>
                <div class="telugu-text" style="font-size: 1.12rem; line-height: 1.9; color: #1e293b; background: #f8fafc; padding: 14px 18px; border-radius: 8px;">
                    {passage['reference_text']}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col_rec:
        st.markdown(
            f"""
            <div class="ecr-card" style="border-left: 4px solid #3b82f6; height: 100%;">
                <div style="display: flex; align-items: center; gap: 8px; font-weight: 700; color: #1d4ed8; margin-bottom: 8px;">
                    <span>🎙️ Recognized Speech Output (విద్యార్థి పలికిన తీరు)</span>
                </div>
                <div class="telugu-text" style="font-size: 1.12rem; line-height: 1.9; color: #1e293b; background: #f8fafc; padding: 14px 18px; border-radius: 8px;">
                    {passage['student_recognized_text']}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # Observations Panel
    st.markdown("#### 🧠 AI Pronunciation & Fluency Diagnostic Observations")
    obs_cols = st.columns(2)
    with obs_cols[0]:
        st.markdown(
            """
            <div class="ecr-card">
                <div class="ecr-card-header">🎯 Phonological & Akshara Insights</div>
            """,
            unsafe_allow_html=True,
        )
        for obs in passage["observations"]:
            st.markdown(f"- {obs}")
        st.markdown("</div>", unsafe_allow_html=True)

    with obs_cols[1]:
        st.markdown(
            """
            <div class="ecr-card">
                <div class="ecr-card-header">💡 Targeted Teaching Recommendations</div>
            """,
            unsafe_allow_html=True,
        )
        for rec in passage["recommendations"]:
            st.markdown(f"- {rec}")
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("📊 View Complete Assessment Results & Scorecard ➔", key="btn_next_results", type="primary", use_container_width=True):
        st.session_state["active_screen"] = "assessment_results"
        st.rerun()


# ============================================================================
# 7. SCREEN 4: ASSESSMENT RESULTS SCREEN
# ============================================================================
def render_assessment_results():
    """Render Assessment Results strictly from the logged-in user's real assessment records."""
    ds.render_module_hero(
        "📊 Reading Results, Remedial Plan & Certificate",
        "View your AI reading score, WPM pace, personalized practice drills, and official certificate.",
        badge_text="ASSESSMENT RESULTS",
        icon="🏆",
    )
    student = get_active_authenticated_student()
    lang = st.session_state["selected_language"]
    diff = st.session_state["selected_difficulty"]
    base_passage = st.session_state.get("custom_passage") or data.get_passage(lang, diff)
    live_res = st.session_state.get("live_eval_result")
    eval_date_display = st.session_state.get("live_eval_timestamp") or datetime.utcnow().strftime("%d %b %Y")

    if not live_res:
        user_hist = engine.get_student_assessment_history(student["student_id"], limit=1)
        if not user_hist:
            ds.render_branded_empty_state(
                f"No results for {student['name']} yet",
                "Complete a reading assessment first to unlock your scorecard, remedial plan, and certificate!",
                button_label="Start Reading Assessment ➔",
                target_screen="reading_assessment",
                key="btn_results_start_assess",
            )
            return
        latest = user_hist[0]
        eval_date_display = str(latest.get("created_at") or eval_date_display)[:10]
        live_res = engine.align_and_evaluate_reading(
            reference_text=latest.get("reference_text") or base_passage["reference_text"],
            spoken_transcript=latest.get("spoken_transcript") or "",
            duration_sec=max(5.0, float(latest.get("duration_sec") or 30.0)),
            target_wpm=base_passage.get("target_wpm", 65),
            language=latest.get("language") or lang,
        )
        base_passage = {
            **base_passage,
            "title": latest.get("passage_title") or base_passage["title"],
        }

    metrics = {
        **base_passage.get("metrics", {}),
        **live_res,
        "repeated_words": live_res.get("inserted_words", 0),
    }
    passage = {**base_passage, "metrics": metrics}
    prof_tier = (
        "LEVEL 4: ADVANCED READER"
        if float(metrics.get("accuracy_pct", 0)) >= 90
        else ("LEVEL 3: PROFICIENT READER" if float(metrics.get("accuracy_pct", 0)) >= 75 else "LEVEL 2: DEVELOPING READER")
    )

    # Navigation buttons
    col_nav1, col_nav2 = st.columns([1, 1])
    with col_nav1:
        if st.button("← Back to Word Analysis", key="btn_back_to_analysis"):
            st.session_state["active_screen"] = "reading_analysis"
            st.rerun()
    with col_nav2:
        if st.button("👩‍🏫 Open Teacher Dashboard ➔", key="btn_goto_teacher", type="primary"):
            st.session_state["active_screen"] = "teacher_dashboard"
            st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)

    # Hero Assessment Certificate Header
    st.markdown(
        f"""
        <div style="background: linear-gradient(135deg, #1e3a8a 0%, #1e40af 60%, #047857 100%); color: white; border-radius: 16px; padding: 26px 32px; box-shadow: 0 8px 24px rgba(30, 58, 138, 0.15); margin-bottom: 24px;">
            <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
                <div>
                    <div style="display: flex; align-items: center; gap: 10px;">
                        <span style="font-size: 2.2rem;">🏅</span>
                        <div>
                            <span class="gov-badge" style="background: rgba(255, 255, 255, 0.2);">AKSHARAMITRA EVALUATION REPORT</span>
                            <h1 style="margin: 4px 0 0 0; font-size: 1.8rem; color: #ffffff;">{_html.escape(student['name'])}</h1>
                        </div>
                    </div>
                    <p style="margin: 8px 0 0 0; color: #e0e7ff; font-size: 0.92rem;">
                        <b>{_html.escape(student['email'] or student['student_id'])}</b> • Grade: <b>{_html.escape(student['grade'])}</b> | Date: <b>{eval_date_display}</b>
                    </p>
                </div>
                <div style="text-align: center; background: rgba(255, 255, 255, 0.15); border: 1.5px solid rgba(255, 255, 255, 0.35); border-radius: 16px; padding: 14px 28px;">
                    <div style="font-size: 0.82rem; font-weight: 700; letter-spacing: 0.8px; color: #e0f2fe;">OVERALL PROFICIENCY</div>
                    <div style="font-size: 3.2rem; font-weight: 800; line-height: 1.0; margin: 4px 0; color: #ffffff;">{metrics['overall_score']}</div>
                    <div style="font-size: 0.82rem; color: #bbf7d0; font-weight: 700;">{prof_tier}</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # 4 Core Diagnostic Cards
    st.markdown("### 📊 Diagnostic Reading Metrics")
    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.markdown(
            f"""
            <div class="metric-card green-top">
                <div class="metric-lbl">Reading Accuracy</div>
                <div class="metric-val">{metrics['accuracy_pct']}%</div>
                <div class="metric-sub">Class Benchmark: 85%</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-lbl">Pronunciation Score</div>
                <div class="metric-val">{metrics['pronunciation_score']}<span style="font-size: 1.1rem; color: #64748b;">/100</span></div>
                <div class="metric-sub">Phoneme Match: High</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c3:
        st.markdown(
            f"""
            <div class="metric-card purple-top">
                <div class="metric-lbl">Fluency Score</div>
                <div class="metric-val">{metrics['fluency_score']}<span style="font-size: 1.1rem; color: #64748b;">/100</span></div>
                <div class="metric-sub">Expression & Cadence</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c4:
        st.markdown(
            f"""
            <div class="metric-card amber-top">
                <div class="metric-lbl">Reading Speed (WPM)</div>
                <div class="metric-val">{metrics['wpm']}</div>
                <div class="metric-sub">Target: {passage['target_wpm']} WPM</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # Word Breakdown Statistics & Benchmark Charts
    col_breakdown, col_chart = st.columns([1, 1], gap="large")

    with col_breakdown:
        st.markdown("#### 📑 Word-Level Performance Breakdown")
        total = metrics["total_words"]
        cor = metrics["correct_words"]
        mis = metrics["mispronounced_words"]
        skp = metrics["skipped_words"]
        rep = metrics["repeated_words"]

        render_html(
            f"""
            <div class="ecr-card">
                <div style="margin-bottom: 14px;">
                    <div style="display: flex; justify-content: space-between; font-weight: 600; font-size: 0.9rem;">
                        <span style="color: #15803d;">🟢 Correctly Read Words</span>
                        <span><b>{cor}</b> / {total} ({round(cor/total*100, 1)}%)</span>
                    </div>
                    <div style="background: #e2e8f0; height: 10px; border-radius: 6px; overflow: hidden; margin-top: 4px;">
                        <div style="background: #10b981; width: {cor/total*100}%; height: 100%;"></div>
                    </div>
                </div>

                <div style="margin-bottom: 14px;">
                    <div style="display: flex; justify-content: space-between; font-weight: 600; font-size: 0.9rem;">
                        <span style="color: #b91c1c;">🔴 Mispronounced Words</span>
                        <span><b>{mis}</b> / {total} ({round(mis/total*100, 1)}%)</span>
                    </div>
                    <div style="background: #e2e8f0; height: 10px; border-radius: 6px; overflow: hidden; margin-top: 4px;">
                        <div style="background: #ef4444; width: {mis/total*100}%; height: 100%;"></div>
                    </div>
                </div>

                <div style="margin-bottom: 14px;">
                    <div style="display: flex; justify-content: space-between; font-weight: 600; font-size: 0.9rem;">
                        <span style="color: #c2410c;">🟠 Skipped Words</span>
                        <span><b>{skp}</b> / {total} ({round(skp/total*100, 1)}%)</span>
                    </div>
                    <div style="background: #e2e8f0; height: 10px; border-radius: 6px; overflow: hidden; margin-top: 4px;">
                        <div style="background: #f97316; width: {skp/total*100}%; height: 100%;"></div>
                    </div>
                </div>

                <div style="margin-bottom: 10px;">
                    <div style="display: flex; justify-content: space-between; font-weight: 600; font-size: 0.9rem;">
                        <span style="color: #1d4ed8;">🔵 Extra / Repeated Words (అదనపు పదాలు)</span>
                        <span><b>+{rep}</b> insertion(s)</span>
                    </div>
                    <div style="font-size: 0.78rem; color: #64748b; margin-top: 2px;">
                        Extra spoken words beyond the {total} reference words (counted separately from the 100% reference breakdown).
                    </div>
                </div>
            </div>
            """
        )

    with col_chart:
        st.markdown("#### 📈 Benchmark Comparison (Student vs Benchmarks)")
        # Split percentage metrics and WPM into separate charts to avoid mixing units on one axis
        pct_df = pd.DataFrame({
            "Metric": ["Accuracy (%)", "Pronunciation", "Fluency"],
            "Student Score": [metrics["accuracy_pct"], metrics["pronunciation_score"], metrics["fluency_score"]],
            "State Benchmark": [85.0, 80.0, 82.0],
            "Class Average": [82.5, 78.0, 80.0],
        }).set_index("Metric")
        st.bar_chart(pct_df, height=200)

        wpm_df = pd.DataFrame({
            "Metric": ["Speed (WPM)"],
            "Student": [metrics["wpm"]],
            "Target": [passage["target_wpm"]],
            "Class Avg": [68.0],
        }).set_index("Metric")
        st.bar_chart(wpm_df, height=140)

    # Personalized Improvement Suggestions + Automated Remedial Drill Generator
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### 🎯 Personalized Remedial Learning Plan (వ్యక్తిగత అభ్యసన ప్రణాళిక)")
    remedial_plan = engine.generate_personalized_remedial_plan(metrics, language=lang)
    st.info(
        f"**Assigned Remedial Tier:** `{remedial_plan['assigned_tier']}`  |  "
        f"**Target Focus Words:** `{', '.join(remedial_plan['target_words'])}`  |  "
        f"**Recommended Daily Practice:** `{remedial_plan['daily_goal_minutes']} minutes`"
    )

    for drill in remedial_plan["drills"]:
        st.markdown(
            f"""
            <div class="ecr-card" style="border-left: 4px solid #6366f1; padding: 12px 18px; margin-bottom: 10px;">
                <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
                    <div style="font-size: 1.15rem; font-weight: 800; color: #1e3a8a;">🔤 Practice Word: {drill['word']}</div>
                    <span class="status-pill status-proficient">{drill['focus_skill']}</span>
                </div>
                <div style="font-size: 0.92rem; color: #0f172a; margin: 4px 0;"><b>Linguistic Breakdown:</b> <code>{drill['breakdown']}</code></div>
                <div style="font-size: 0.86rem; color: #475569;">🎯 <b>Remedial Drill:</b> {drill['exercise']}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # Genuine Printable Student Achievement Certificate (AM-7)
    # Only show certificate when the assessment used real microphone audio (not pre-filled transcript)
    _mic_was_used = bool(
        st.session_state.get("last_assessment_used_mic")
        or st.session_state.get("recorded_student_audio_bytes")
    )
    _has_real_assessment = _mic_was_used
    gam_cert = student["summary"]
    completion_date_str = eval_date_display
    earned_badges_list = gam_cert.get("badges", [])
    badges_pills_html = (
        " ".join(
            f'<span style="display:inline-block; background:#fef3c7; color:#92400e; border:1px solid #f59e0b; border-radius:999px; padding:4px 12px; margin:3px; font-size:0.78rem; font-weight:700;">🏅 {_html.escape(b)}</span>'
            for b in earned_badges_list
        )
        if earned_badges_list
        else '<span style="font-size:0.82rem; color:#64748b;">Complete more activities to earn achievement badges.</span>'
    )
    proficiency_tier_str = (
        "LEVEL 4: ADVANCED BILINGUAL READER"
        if float(metrics.get("accuracy_pct", 0)) >= 92
        else ("LEVEL 3: PROFICIENT READER" if float(metrics.get("accuracy_pct", 0)) >= 78 else "LEVEL 2: DEVELOPING READER")
    )

    st.markdown("### 🏆 Official Printable Student Achievement Certificate (ప్రశంసా పత్రం)")
    if not _has_real_assessment:
        st.info("🎙️ **Certificate available after completing a live microphone reading assessment.** Use the **Record & Assess** button above to record your voice — the certificate is issued based on your actual spoken reading performance.")
    else:
     with st.expander("📜 View & Print Official AksharaMitra Reading Achievement Certificate", expanded=True):
        cert_preview_html = f"""
        <div id="akshara-certificate-card" style="background: linear-gradient(135deg, #fffbeb 0%, #ffffff 50%, #f0fdf4 100%); border: 4px double #1e40af; border-radius: 18px; padding: 28px 34px; text-align: center; box-shadow: 0 10px 28px rgba(30, 64, 175, 0.10); position: relative;">
            <div style="font-size: 0.8rem; font-weight: 800; color: #0d9488; letter-spacing: 0.14em; text-transform: uppercase;">
                SHR TRINITY EDUCATION TECHNOLOGY &bull; AKSHARAMITRA (అక్షరమిత్ర)
            </div>
            <h2 style="font-size: 1.75rem; font-weight: 800; color: #1e3a8a; margin: 8px 0 4px 0;">
                Certificate of Reading Achievement
            </h2>
            <div style="font-size: 0.92rem; color: #475569; margin-bottom: 14px;">
                <i>Every Child Heard. Every Reader Empowered. • ప్రతి చిన్నారి స్వరం వినిపించాలి</i>
            </div>
            <div style="font-size: 0.9rem; color: #64748b;">This certificate is proudly presented to</div>
            <div style="font-size: 1.65rem; font-weight: 800; color: #0f172a; margin: 6px 0 4px 0; border-bottom: 2px solid #93c5fd; display: inline-block; padding: 0 24px 4px 24px;">
                {_html.escape(student['name'])}
            </div>
            <div style="font-size: 0.92rem; color: #334155; margin-top: 6px;">
                <b>Email:</b> {_html.escape(student['email'] or 'Registered Learner')} &nbsp;&bull;&nbsp; <b>Grade / Class:</b> {_html.escape(student['grade'])} &nbsp;&bull;&nbsp; <b>Account ID:</b> {_html.escape(student['student_id'])}
            </div>
            <div style="background: #ffffff; border: 1.5px solid #bae6fd; border-radius: 12px; padding: 14px 20px; margin: 16px auto; max-width: 680px;">
                <div style="font-size: 0.84rem; font-weight: 700; color: #1e40af; text-transform: uppercase; letter-spacing: 0.05em;">
                    Verified Reading Assessment Milestone — {proficiency_tier_str}
                </div>
                <div style="font-size: 0.92rem; color: #1e293b; margin-top: 6px;">
                    Successfully completed the <b>{lang} ({diff})</b> reading assessment on passage <b>"{passage['title']}"</b>
                    with <b>{metrics['accuracy_pct']}% Reading Accuracy</b>, <b>{metrics['pronunciation_score']}/100 Pronunciation Score</b>,
                    <b>{metrics['fluency_score']}/100 Fluency Score</b>, and <b>{metrics['wpm']} WPM</b> reading speed.
                </div>
                <div style="font-size: 0.84rem; color: #047857; font-weight: 700; margin-top: 6px;">
                    🔥 Active Reading Streak: {gam_cert['streak_days']} Days &nbsp;|&nbsp; 🌟 Total XP: {gam_cert['points']} Points &nbsp;|&nbsp; 📖 Completed Assessments: {gam_cert['completed_assessments']}
                </div>
            </div>
            <div style="margin: 10px 0 14px 0;">
                <div style="font-size: 0.78rem; font-weight: 700; color: #64748b; text-transform: uppercase; margin-bottom: 4px;">Earned Achievement Badges ({len(earned_badges_list)})</div>
                {badges_pills_html}
            </div>
            <div style="display: flex; justify-content: space-between; align-items: center; border-top: 1px dashed #cbd5e1; padding-top: 12px; margin-top: 12px; font-size: 0.82rem; color: #475569;">
                <div><b>Completion Date:</b> {completion_date_str}</div>
                <div><b>Verified By:</b> AksharaMitra AI Reading Intelligence Engine</div>
                <div><b>Organization:</b> SHR Trinity</div>
            </div>
        </div>
        """
        st.markdown(cert_preview_html, unsafe_allow_html=True)

        printable_cert_file_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>AksharaMitra Achievement Certificate - {student['name']}</title>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700;800&family=Noto+Sans+Telugu:wght@500;700&display=swap" rel="stylesheet">
<style>
  body {{ font-family: 'Plus Jakarta Sans', 'Noto Sans Telugu', sans-serif; background: #f8fafc; padding: 30px; margin: 0; }}
  .print-btn {{ display: block; margin: 0 auto 20px auto; background: #1e40af; color: #fff; border: none; border-radius: 8px; padding: 10px 24px; font-size: 15px; font-weight: 700; cursor: pointer; }}
  @media print {{ .print-btn {{ display: none; }} body {{ background: #fff; padding: 0; }} }}
</style>
</head>
<body>
  <button class="print-btn" onclick="window.print()">🖨️ Print Official Certificate / Save as PDF</button>
  {cert_preview_html}
</body>
</html>"""

        cert_btn_c1, cert_btn_c2 = st.columns(2)
        with cert_btn_c1:
            st.download_button(
                label="🖨️ Download Printable Achievement Certificate (.html / Print-to-PDF)",
                data=printable_cert_file_html.encode("utf-8"),
                file_name=f"AksharaMitra_Certificate_{student['student_id']}.html",
                mime="text/html",
                type="primary",
                use_container_width=True,
                key="btn_download_printable_certificate",
            )
        with cert_btn_c2:
            cert_summary_txt = (
                f"AKSHARAMITRA (SHR TRINITY) - OFFICIAL READING ACHIEVEMENT CERTIFICATE\n"
                f"=====================================================================\n"
                f"Student Name: {student['name']}\n"
                f"Account Email:{student['email'] or 'Registered Learner'}\n"
                f"Student ID:   {student['student_id']}\n"
                f"Grade/Class:  {student['grade']}\n"
                f"Date:         {completion_date_str}\n"
                f"Passage:      {passage['title']} ({lang} - {diff})\n"
                f"Achievement:  {proficiency_tier_str} (Overall Score: {metrics['overall_score']}/100)\n"
                f"Accuracy:     {metrics['accuracy_pct']}% | Pronunciation: {metrics['pronunciation_score']}/100 | Fluency: {metrics['fluency_score']}/100 | Speed: {metrics['wpm']} WPM\n"
                f"Streak:       {gam_cert['streak_days']} Days | Total XP: {gam_cert['points']} Points\n"
                f"Earned Badges ({len(earned_badges_list)}): {', '.join(earned_badges_list)}\n"
            )
            st.download_button(
                label="📥 Download Assessment Report Summary (.txt)",
                data=cert_summary_txt.encode("utf-8"),
                file_name=f"AksharaMitra_Report_{student['student_id']}.txt",
                mime="text/plain",
                use_container_width=True,
                key="btn_download_report_txt",
            )

    act_c1, act_c2 = st.columns(2)
    with act_c1:
        if st.button("🔄 Retake Assessment", key="btn_retake", use_container_width=True):
            st.session_state["active_screen"] = "reading_assessment"
            st.rerun()
    with act_c2:
        if st.button("👩‍🏫 Go to Teacher Dashboard ➔", key="btn_goto_teacher_sub", type="primary", use_container_width=True):
            st.session_state["active_screen"] = "teacher_dashboard"
            st.rerun()


# ============================================================================
# 8. SCREEN 5: TEACHER DASHBOARD
# ============================================================================
def render_teacher_dashboard():
    """Render Teacher Dashboard strictly scoped to verified teacher's own enrolled classes & students."""
    active_user = get_active_authenticated_student()
    import akshara_relationships as rel
    t_uid = active_user["student_id"]

    ds.render_module_hero(
        "👩‍🏫 Teacher & Educator Reading Intelligence",
        f"Signed in as {active_user['name']} ({active_user['email'] or t_uid}) • Authorized Classroom Analytics",
        badge_text="EDUCATOR PORTAL",
        icon="👩‍🏫",
    )

    if not rel.is_verified_teacher(t_uid):
        st.warning(
            "🔒 **Verified Educator Role Required:** Student assessments and classroom analytics are strictly restricted "
            "to verified teachers and ONLY display students enrolled in your classes."
        )
        vc1, vc2, vc3 = st.columns(3)
        with vc1:
            v_sch = st.text_input("School Name:", value="", placeholder="e.g., SHR Model School", key="t_verify_sch_gate")
        with vc2:
            v_city = st.text_input("City:", value="", placeholder="e.g., Hyderabad", key="t_verify_city_gate")
        with vc3:
            v_code = st.text_input("Educator Verification Code:", type="password", key="t_verify_code_gate")
        if st.button("✅ Verify Educator Account", key="btn_verify_teacher_gate", type="primary"):
            vr = rel.verify_teacher_account(t_uid, v_sch, city=v_city, educator_code=v_code.strip())
            if vr.get("ok"):
                st.success(vr["message"])
                st.rerun()
            else:
                st.error(vr["message"])
        return

    my_classes = rel.get_teacher_classes(t_uid)
    sel_cid = ""
    if my_classes:
        class_opts = [""] + [c["class_id"] for c in my_classes]
        sel_cid = st.selectbox(
            "Scope Analytics to Class:",
            class_opts,
            format_func=lambda cid: "All My Enrolled Classes" if not cid else next(
                f"{c['class_name']} ({c['section']} • {c['language']})" for c in my_classes if c["class_id"] == cid
            ),
            key="t_scope_cid",
        )

    real_stats = rel.get_authorized_teacher_analytics(t_uid, class_id=sel_cid)
    enrolled_ids = real_stats.get("enrolled_student_ids", [])

    st.markdown("### 📌 Classroom Reading Overview (Enrolled Students Only)")
    k1, k2, k3, k4 = st.columns(4)

    with k1:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-lbl">Enrolled / Assessed</div>
                <div class="metric-val">{real_stats['enrolled_students']} / {real_stats['assessed_students']}</div>
                <div class="metric-sub">Students actively enrolled in your class(es)</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with k2:
        st.markdown(
            f"""
            <div class="metric-card green-top">
                <div class="metric-lbl">Avg Reading Accuracy</div>
                <div class="metric-val">{real_stats['avg_accuracy']}%</div>
                <div class="metric-sub">Across enrolled student assessments</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with k3:
        st.markdown(
            f"""
            <div class="metric-card purple-top">
                <div class="metric-lbl">Proficient Learners</div>
                <div class="metric-val">{real_stats['benchmark_attainment_pct']}%</div>
                <div class="metric-sub">{real_stats['proficient_students']} / {real_stats['assessed_students']} Assessed (Class-band threshold)</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with k4:
        st.markdown(
            f"""
            <div class="metric-card amber-top">
                <div class="metric-lbl">Total Assessments</div>
                <div class="metric-val">{real_stats['total_assessments']}</div>
                <div class="metric-sub">Scoped database sessions</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # Telugu vs English Performance Comparison
    st.markdown("### ⚖️ Telugu & English Performance Comparison")
    cmp_c1, cmp_c2 = st.columns([1, 1], gap="large")

    with cmp_c1:
        st.markdown(
            f"""
            <div class="ecr-card" style="border-top: 4px solid #1e3a8a;">
                <div class="ecr-card-header">🅰️ Telugu Reading Performance</div>
                <div style="display: flex; justify-content: space-around; margin: 16px 0; text-align: center;">
                    <div>
                        <div style="font-size: 1.8rem; font-weight: 800; color: #1e3a8a;">{real_stats['telugu_avg_accuracy']}%</div>
                        <div style="font-size: 0.78rem; color: #64748b; font-weight: 600;">AVG ACCURACY</div>
                    </div>
                    <div>
                        <div style="font-size: 1.8rem; font-weight: 800; color: #0d9488;">{real_stats['telugu_avg_wpm']}</div>
                        <div style="font-size: 0.78rem; color: #64748b; font-weight: 600;">AVG WPM</div>
                    </div>
                    <div>
                        <div style="font-size: 1.8rem; font-weight: 800; color: #10b981;">{real_stats['telugu_avg_fluency']}</div>
                        <div style="font-size: 0.78rem; color: #64748b; font-weight: 600;">AVG FLUENCY</div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with cmp_c2:
        st.markdown(
            f"""
            <div class="ecr-card" style="border-top: 4px solid #0d9488;">
                <div class="ecr-card-header">🔤 English Reading Performance</div>
                <div style="display: flex; justify-content: space-around; margin: 16px 0; text-align: center;">
                    <div>
                        <div style="font-size: 1.8rem; font-weight: 800; color: #1e3a8a;">{real_stats['english_avg_accuracy']}%</div>
                        <div style="font-size: 0.78rem; color: #64748b; font-weight: 600;">AVG ACCURACY</div>
                    </div>
                    <div>
                        <div style="font-size: 1.8rem; font-weight: 800; color: #0d9488;">{real_stats['english_avg_wpm']}</div>
                        <div style="font-size: 0.78rem; color: #64748b; font-weight: 600;">AVG WPM</div>
                    </div>
                    <div>
                        <div style="font-size: 1.8rem; font-weight: 800; color: #10b981;">{real_stats['english_avg_fluency']}</div>
                        <div style="font-size: 0.78rem; color: #64748b; font-weight: 600;">AVG FLUENCY</div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### 📋 Recorded Reading Assessments (Enrolled Students)")

    db_rows = real_stats["rows"]
    if not db_rows:
        st.info("No reading assessments recorded yet for your enrolled students.")
        student_options = {sid_e: sid_e for sid_e in enrolled_ids}
    else:
        f_col1, f_col2 = st.columns(2)
        with f_col1:
            filter_grade = st.selectbox("Filter by Grade:", ["All"] + [f"Class {i}" for i in range(1, 11)], index=0, key="filter_grade_widget")
        with f_col2:
            filter_lang = st.selectbox("Filter by Language:", ["All", "Telugu", "English"], index=0, key="filter_lang_widget")

        filtered = db_rows
        if filter_grade != "All":
            filtered = [r for r in filtered if r.get("grade") == filter_grade]
        if filter_lang != "All":
            filtered = [r for r in filtered if r.get("language") == filter_lang]

        display_rows = [
            {
                "Student ID": r.get("student_id"),
                "Student Name": r.get("student_name") or "Learner",
                "Grade": r.get("grade", ""),
                "Language": r.get("language", ""),
                "Passage": r.get("passage_title", ""),
                "Accuracy": f"{round(float(r.get('accuracy_pct') or 0.0), 1)}%",
                "Speed (WPM)": int(r.get("wpm") or 0),
                "Fluency": round(float(r.get("fluency_score") or 0.0), 1),
                "Method": r.get("assessment_method") or "microphone",
                "Date": str(r.get("created_at") or "")[:16],
            }
            for r in filtered
        ]
        st.dataframe(pd.DataFrame(display_rows), use_container_width=True, hide_index=True)

        student_options = {
            r["student_id"]: f"{r.get('student_name') or 'Learner'} ({r['student_id']})"
            for r in db_rows if r.get("student_id")
        }

    # Teacher Exercise Assignment Creator (Persisted in SQLite — Role-Gated to Verified Teacher Mode)
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### 📝 Assign Reading & Remedial Exercise to Students (అభ్యాసాల కేటాయింపు)")
    active_role = st.session_state.get("active_user_role", "Student")
    if active_role != "Teacher":
        st.warning(
            f"🔒 **Teacher-Only Operation:** You are currently viewing in **{active_role} Mode**. "
            "Switch to **👩‍🏫 Teacher Mode** in the left sidebar (or click below) to publish classroom assignments."
        )
        if st.button("👩‍🏫 Switch to Teacher Mode to Publish Assignments", key="btn_enable_teacher_mode_assign"):
            st.session_state["active_user_role"] = "Teacher"
            st.rerun()
    else:
        with st.expander("➕ Create New Classroom or Individual Reading Assignment", expanded=True):
            ac1, ac2, ac3 = st.columns(3)
            with ac1:
                assign_grade = st.selectbox("Target Class:", ["All"] + [f"Class {i}" for i in range(1, 11)], key="t_assign_grade")
                assign_student = st.selectbox("Target Student:", ["All"] + list(student_options.keys()), format_func=lambda x: "All Enrolled Students" if x == "All" else student_options[x], key="t_assign_stu")
            with ac2:
                assign_lang = st.selectbox("Language:", ["Telugu", "English"], key="t_assign_lang")
                assign_diff = st.selectbox("Difficulty Tier:", ["Beginner", "Intermediate", "Advanced"], key="t_assign_diff")
            with ac3:
                avail_titles = [p["title"] for p in engine.BILINGUAL_LIBRARY_PASSAGES if p["language"] == assign_lang]
                assign_passage = st.selectbox("Select Passage:", avail_titles or ["మన తోటలోని పూలు"], key="t_assign_pass")
                assign_notes = st.text_input("Teacher Focus Note:", value="Practice Ottulu and read aloud twice.", key="t_assign_notes")

            if st.button("📤 Publish Reading Assignment", key="btn_publish_assignment", type="primary"):
                engine.create_teacher_assignment(
                    teacher_username=active_user["email"] or t_uid,
                    target_grade=assign_grade,
                    target_student_id=assign_student,
                    language=assign_lang,
                    difficulty=assign_diff,
                    passage_title=assign_passage,
                    notes=assign_notes,
                )
                st.success(f"Assignment '{assign_passage}' published to {assign_grade}!")

    teacher_ident = active_user["email"] or active_user["name"]
    saved_assigns = [
        a for a in engine.get_teacher_assignments()
        if a.get("teacher_username") in (teacher_ident, t_uid, active_user["email"], active_user["name"])
        or a.get("target_student_id") in enrolled_ids
    ]
    if saved_assigns:
        st.markdown("##### 📌 Your Published Teacher Assignments")
        st.dataframe(
            pd.DataFrame([
                {
                    "ID": a["id"],
                    "Grade": a["target_grade"],
                    "Student": a["target_student_id"],
                    "Language": a["language"],
                    "Tier": a["difficulty"],
                    "Passage": a["passage_title"],
                    "Teacher Notes": a["notes"],
                    "Assigned On": str(a["created_at"])[:16],
                }
                for a in saved_assigns
            ]),
            use_container_width=True,
            hide_index=True,
        )

    # Cross-Module Analytics & Recommended Interventions (Strictly Enrolled Students Only)
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("### 🧠 Class Learning Difficulties & AI Intervention Recommendations")
    st.markdown("---")
    with st.expander("🏫 Class & Student Enrollment Management (Max 100 Active Students)", expanded=False):
        t_cnt = rel.get_teacher_active_student_count(t_uid)
        st.success(f"Verified Educator • Enrolled Active Students: **{t_cnt} / {rel.MAX_TEACHER_ACTIVE_STUDENTS}**")
        cc1, cc2, cc3 = st.columns(3)
        with cc1:
            new_cname = st.text_input("New Class Name:", value="Class 4", key="t_new_cname")
        with cc2:
            new_csec = st.text_input("Section:", value="A", key="t_new_csec")
        with cc3:
            new_clang = st.selectbox("Primary Language:", ["Telugu", "English"], key="t_new_clang")
        if st.button("➕ Create Class", key="btn_create_class"):
            cr = rel.create_teacher_class(t_uid, new_cname, section=new_csec, language=new_clang)
            if cr.get("ok"):
                st.success(f"Created {cr['class_name']} ({cr['section']}) — ID: `{cr['class_id']}`")
                st.rerun()

        if my_classes:
            mgr_cid = st.selectbox("Manage Class:", [c["class_id"] for c in my_classes], format_func=lambda cid: next(f"{c['class_name']} ({c['section']} • {c['language']})" for c in my_classes if c["class_id"] == cid), key="t_mgr_cid")
            ic1, ic2 = st.columns(2)
            with ic1:
                if st.button("🎟️ Generate Class Invite Code", key="btn_gen_cls_invite"):
                    inv = rel.create_class_invitation(t_uid, mgr_cid)
                    if inv.get("ok"):
                        st.info(f"Share Class Code: `{inv['code']}` (Expires in 72h)")
            with ic2:
                req_sid = st.text_input("Invite by Existing Student ID:", placeholder="e.g., USR-00001", key="t_req_sid")
                if st.button("📩 Request Student Confirmation", key="btn_req_stu_id") and req_sid.strip():
                    rr = rel.request_student_enrollment_by_id(t_uid, mgr_cid, req_sid.strip())
                    st.info(rr["message"])

    enh_stats = learn_engine.get_authorized_enhanced_teacher_analytics(enrolled_ids)
    ic1, ic2 = st.columns(2, gap="large")
    with ic1:
        st.markdown("##### 📊 Interactive Module Engagement (Enrolled Students)")
        if enh_stats["module_stats"]:
            st.dataframe(pd.DataFrame(enh_stats["module_stats"]), use_container_width=True, hide_index=True)
        else:
            st.caption("No interactive Aksharamala, Phonics, Music, or Game activities recorded for enrolled students yet.")
        st.metric("📅 Total Daily Challenges Completed", enh_stats["total_daily_challenges"])
    with ic2:
        st.markdown("##### 🎯 Recommended Student Interventions (Enrolled Students)")
        if enh_stats["interventions"]:
            st.dataframe(pd.DataFrame(enh_stats["interventions"]), use_container_width=True, hide_index=True)
        else:
            st.caption("No reading difficulties flagged yet for enrolled students.")


# ============================================================================
# 8B. SCREEN 6: TELUGU AKSHARA INTELLIGENCE, PHONICS, PRONUNCIATION COACH & VIRTUAL KEYBOARD
# ============================================================================
def render_akshara_phonics_lab():
    """Render Modules 2, 3, 7, 9: Class-scoped Telugu Akshara & English Phonics Lab."""
    import akshara_class_content as cc
    student = get_active_authenticated_student()
    active_cls = str(st.session_state.get("selected_grade") or student.get("grade") or "Class 4")
    if active_cls not in cc.ALL_CLASSES:
        active_cls = "Class 4"
    lcfg = cc.get_letters_config_for_class(active_cls)

    active_lang = str(st.session_state.get("selected_language") or st.session_state.get("selected_lang") or "Telugu")
    if active_lang not in ("Telugu", "English"):
        active_lang = "Telugu"

    top_l, top_r = st.columns([1.05, 3])
    with top_l:
        if st.button("← Class Dashboard", key="ph_back_cd", use_container_width=True):
            st.session_state["active_screen"] = "class_dashboard"
            st.rerun()
    with top_r:
        st.caption(f"Class: **{active_cls}** • Language: **{active_lang}** • {lcfg['title']}")

    if active_lang == "Telugu":
        ds.render_module_hero(
            f"🅰️ {active_cls} Telugu Akshara & Pronunciation Studio",
            "Explore all 52 Telugu letters, Achulu, Hallulu, Guninthalu, Ottulu, Virtual Keyboard & Sunna Pronunciation Coach.",
            badge_text=f"{active_cls.upper()} • TELUGU AKSHARAMALA",
            icon="🅰️",
        )
        tab_te, tab_kb, tab_coach = st.tabs([
            "🅰️ 1. Telugu Akshara Intelligence",
            "⌨️ 2. Telugu Virtual Akshara Keyboard",
            "🎙️ 3. Telugu Pronunciation Coach",
        ])
        tab_en = None
    else:
        ds.render_module_hero(
            f"🔤 {active_cls} English Alphabet & Phonics Studio",
            "Explore A–Z letters, vowel/consonant sounds, CVC & digraph blending, syllable decoding, and English pronunciation.",
            badge_text=f"{active_cls.upper()} • ENGLISH PHONICS",
            icon="🔤",
        )
        tab_en, tab_coach = st.tabs([
            "🔤 1. English Alphabet, Phonics & Word Decoding",
            "🎙️ 2. English Pronunciation Coach",
        ])
        tab_te = None
        tab_kb = None

    ui_comp.render_voice_badge("aksharamala_phonics")
    voice_cfg.render_akshara_audio_bus_and_music_widget(
        "aksharamala_phonics",
        theme="aksharamala",
        label="🎵 Soft Aksharamala & Phonics Music",
    )

    ach_end = int(lcfg["achulu_slice"][1])
    hal_start, hal_end = int(lcfg["hallulu_slice"][0]), int(lcfg["hallulu_slice"][1])
    class_achulu = engine.TELUGU_ACHULU[lcfg["achulu_slice"][0]:ach_end]
    class_hallulu = engine.TELUGU_HALLULU[hal_start:hal_end]

    if tab_te is not None:
      with tab_te:
        st.markdown(f"#### 🅰️ {active_cls} Telugu Letters — Tap Any Letter to Hear Sushma!")
        st.caption(
            "School-Primer Chart Inventory (**52 positions**): **14 Pure Vowels** (`అ–ఔ`) + "
            "**2 Vowel-Row Markers** (`అం, అః`) + **35 Atomic Consonants** + **1 Conjunct (`క్ష`)**."
        )
        te_options = ["🌟 పూర్తి వర్ణమాల (All 52 Letters)", f"అచ్చులు (Vowel Chart - {len(class_achulu)})"]
        if class_hallulu:
            te_options.append(f"హల్లులు (Varga Consonants - {len(class_hallulu)})")
        te_options.append("🎧 Listening Quiz & Confusables")
        te_options.append("🎴 Flashcard Carousel")
        if lcfg.get("show_ottulu"):
            te_options.append("అల్పప్రాణ vs మహాప్రాణ (Pronunciation Pairs)")
        te_options.append("✍️ Telugu Writing Pad")
        te_mode = st.radio(
            "Explore Telugu Letters:",
            te_options,
            horizontal=True,
            key="te_lab_mode",
        )
        if te_mode.startswith("🌟 పూర్తి వర్ణమాల"):
            ui_comp.render_telugu_all_52_letters_grid()
        elif te_mode == "🎴 Flashcard Carousel":
            fc_cards = [
                {"letter": a["letter"], "sub": a["trans"], "example": a["example"], "speak": a["letter"]}
                for a in (class_achulu + class_hallulu)
            ]
            ui_comp.render_flashcard_carousel(fc_cards, tts_lang="te-IN", key_prefix="te_fc")
        elif te_mode.startswith("అచ్చులు"):
            ui_comp.render_telugu_aksharamala_poster_grid(max_items=ach_end)
            if st.button("✅ Mark Achulu Practiced (+XP & Stars)", key="btn_te_ach_done", type="primary"):
                res = learn_engine.record_learning_activity(
                    student_id=student["student_id"],
                    module_name="Aksharamala",
                    activity_type="Telugu Achulu Cards",
                    language="Telugu",
                    score_pct=100.0,
                    student_name=student["name"],
                    grade=student["grade"],
                    user_email=student["email"],
                )
                ui_comp._celebrate_reward(res, "Telugu Achulu Practice")
        elif te_mode.startswith("హల్లులు"):
            only_maha = st.checkbox("Show only Mahapranalu in this class set", value=False)
            ui_comp.render_telugu_hallulu_varga_grid(class_hallulu, only_mahaprana=only_maha)
        elif te_mode.startswith("🎧 Listening Quiz"):
            ui_comp.render_telugu_listening_quiz_and_confusables(student, class_achulu, class_hallulu, active_cls)
        elif te_mode == "అల్పప్రాణ vs మహాప్రాణ (Pronunciation Pairs)":
            st.dataframe(pd.DataFrame(curr_data.TELUGU_PRANA_PAIRS), use_container_width=True, hide_index=True)
        else:
            te_trace_choices = [a["letter"] for a in class_achulu] + [h["letter"] for h in class_hallulu]
            if not te_trace_choices:
                te_trace_choices = [a["letter"] for a in engine.TELUGU_ACHULU]
            chosen_te_l = st.selectbox(f"Select Telugu letter to trace ({len(te_trace_choices)} available):", te_trace_choices, key="te_trace_sel")
            ui_comp.render_tracing_pad_with_scoring(student, chosen_te_l, "Telugu", "Trace slowly along the curves and top Talakattu (తలకట్టు).", pad_id="te_pad")

        if lcfg.get("show_classical_ref"):
            cl_inv = engine.TELUGU_CLASSICAL_INVENTORY
            with st.expander("📜 Optional Classical 56-Character Reference (Bala Vyakaranam — Class 5+)"):
                st.caption(f"Source: {cl_inv['source']}")
                st.markdown(
                    f"- **16 Classical Vowels (`అచ్చులు`):** {', '.join(cl_inv['vowels'])}\n"
                    f"- **37 Classical Consonants (`హల్లులు`):** {cl_inv['consonants_note']}\n"
                    f"- **3 Dual-Role Markers (`ఉభయాక్షరాలు`):** " + ", ".join(f"`{u['symbol']}` ({u['name']})" for u in cl_inv["ubhayaksharalu"])
                )
                st.dataframe(pd.DataFrame(cl_inv["historic_variants"]), use_container_width=True, hide_index=True)
                st.dataframe(pd.DataFrame(cl_inv["ubhayaksharalu"]), use_container_width=True, hide_index=True)

        if lcfg.get("show_guninthalu") or lcfg.get("show_ottulu"):
            st.markdown("---")
            if lcfg.get("show_guninthalu") and lcfg.get("show_ottulu"):
                g_col1, g_col2 = st.columns([1, 1], gap="large")
            elif lcfg.get("show_guninthalu"):
                g_col1 = st.container()
                g_col2 = None
            else:
                g_col1 = None
                g_col2 = st.container()
        else:
            g_col1 = None
            g_col2 = None
        if g_col1 is not None:
            with g_col1:
                st.markdown("#### 🔡 గుణింతాల పట్టిక (Interactive Guninthalu Generator)")
                consonant_choices = [h["letter"] for h in engine.TELUGU_HALLULU if h["letter"] != "క్ష"]
                chosen_c = st.selectbox("Select Hallu (Consonant) to build full 16-step Gunintham:", consonant_choices, index=0)
                import html as _h
                g_series = engine.generate_gunintham_chart(chosen_c)
                vb_js_g = voice_cfg.get_voicebox_client_js_snippet()
                pills_html = " ".join(
                    f'<button data-syl="{_h.escape(item["akshara"], quote=True)}" onclick="speakGunintham(this.dataset.syl)" style="background:#eff6ff; border:1.5px solid #93c5fd; border-radius:10px; padding:7px 12px; margin:4px; font-size:1.25rem; font-weight:700; color:#1e3a8a; cursor:pointer;" title="{_h.escape(item["marker_name"])} ({_h.escape(item["sound"])})">🔊 {_h.escape(item["akshara"])}</button>'
                    for item in g_series
                )
                components.html(
                    f"""
                    <div style="font-family:'Noto Sans Telugu','Plus Jakarta Sans',sans-serif;">
                      <div>{pills_html}</div>
                      <div id="g-status" style="font-size:0.8rem; color:#0f766e; font-weight:700; margin-top:6px;">💡 Tap any Gunintham syllable to hear Sushma!</div>
                    </div>
                    <script>
                      {vb_js_g}
                      const gSt = document.getElementById("g-status");
                      async function speakGunintham(syl) {{
                        stopAksharaAudio();
                        gSt.style.color = "#0369a1";
                        gSt.innerText = "⏳ Sushma speaking '" + syl + "'...";
                        try {{
                          const item = await fetchVoiceboxWavUrl("aksharamala_phonics", syl, "te", "slow");
                          const aud = new Audio(item.url);
                          _vbActiveAudio = aud;
                          aud.onplay = () => {{ _notifyBus("speech_start"); gSt.style.color = "#047857"; gSt.innerText = "🔊 Sushma: " + syl; }};
                          aud.onended = () => {{ _notifyBus("speech_end"); }};
                          await aud.play();
                        }} catch (e) {{
                          _notifyBus("speech_end");
                          gSt.style.color = "#b91c1c";
                          gSt.innerText = "⚠️ Voicebox unavailable: " + (e && e.message ? e.message : e);
                        }}
                      }}
                    </script>
                    """,
                    height=165,
                    scrolling=True,
                )
                st.dataframe(pd.DataFrame(g_series), use_container_width=True, hide_index=True, height=210)
                ui_comp.render_guninthalu_quiz_widget(student, active_cls)

        if g_col2 is not None:
            with g_col2:
                st.markdown("#### 🔗 ఒత్తులు / సంయుక్తాక్షరాలు (Ottulu & Vattulu)")
                ottu_df = pd.DataFrame(engine.generate_ottulu_examples())
                st.dataframe(ottu_df, use_container_width=True, hide_index=True, height=240)
                ui_comp.render_ottulu_practice_widget(student, active_cls)

                st.markdown("##### 🔍 Live Telugu Akshara Word Analyzer (అక్షర విభజన)")
                sample_te_word = st.text_input("Enter any Telugu word to segment into Aksharas:", value="సీతాకోకచిలుకలు", key="te_seg_input")
                if sample_te_word:
                    seg_res = engine.segment_telugu_aksharas(sample_te_word)
                    seg_pills = " + ".join(
                        f'<span style="background:#f0fdf4; border:1.5px solid #86efac; padding:6px 12px; border-radius:8px; font-size:1.25rem; font-weight:700; color:#166534;">{s["akshara"]} <small style="font-size:0.72rem; color:#475569;">({s["category"].split()[0]})</small></span>'
                        for s in seg_res
                    )
                    st.markdown(f'<div style="margin: 10px 0;">{seg_pills}</div>', unsafe_allow_html=True)
                    st.dataframe(pd.DataFrame(seg_res), use_container_width=True, hide_index=True)
    if tab_en is not None:
      with tab_en:
        ui_comp.render_english_alphabet_module(student, max_letters=int(lcfg["en_slice"][1]))
        if lcfg.get("show_blending"):
            st.markdown("---")
            ui_comp.render_phonics_blending_and_quiz(student, locked_language="English")
        if lcfg.get("show_blending") or lcfg.get("show_grammar"):
            st.markdown("---")
            st.markdown("#### 🔤 English Phonics Reference & Syllable Decoder")
            p_col1, p_col2 = st.columns([1.1, 1], gap="large")
            with p_col1:
                for cat_name, items in engine.ENGLISH_PHONICS_CATEGORIES.items():
                    st.markdown(f"##### 📌 {cat_name}")
                    st.dataframe(pd.DataFrame(items), use_container_width=True, hide_index=True)
            with p_col2:
                st.markdown("##### 🔬 Interactive Word Decoder & Sound Blender")
                en_word_in = st.text_input("Type any English word to decode phonemes & syllables:", value="environment", key="en_decode_in")
                if en_word_in:
                    dec = engine.decode_english_word_phonics(en_word_in)
                    st.markdown(
                        f"""
                        <div class="ecr-card" style="background: #f8fafc; border-left: 4px solid #0d9488;">
                            <div style="font-size: 1.35rem; font-weight: 800; color: #1e3a8a; margin-bottom: 8px;">
                                {dec['word'].upper()} ({dec['syllable_count']} Syllables)
                            </div>
                            <div style="font-size: 1.1rem; color: #0f766e; font-weight: 700; margin-bottom: 10px;">
                                🔊 Sound Blending: <code>{dec['blend_guide']}</code>
                            </div>
                            <div style="font-size: 0.9rem; color: #334155; line-height: 1.8;">
                                <b>Onset:</b> <code>{dec['onset']}</code> &nbsp;|&nbsp; <b>Rime:</b> <code>{dec['rime']}</code><br>
                                <b>Vowels:</b> {dec['vowel_count']} &nbsp;|&nbsp; <b>Consonants:</b> {dec['consonant_count']}<br>
                                <b>Detected Digraphs / Clusters:</b> <code>{', '.join(dec['digraphs']) if dec['digraphs'] else 'None (Direct Phonetic)'}</code>
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

    if tab_kb is not None:
      with tab_kb:
        st.markdown("#### ⌨️ Telugu Virtual Akshara Keyboard & Phonetic Transliteration")
        st.caption("Click Achulu, Hallulu, Guninthalu markers, or Virama (్) below to construct Telugu words, or type in English to transliterate.")

        kb_c1, kb_c2 = st.columns([2, 1])
        with kb_c1:
            curr_buf = st.text_input("📝 Constructed Telugu Word / Sentence:", value=st.session_state["virtual_kb_buffer"], key="kb_text_display")
            st.session_state["virtual_kb_buffer"] = curr_buf
        with kb_c2:
            roman_in = st.text_input("🔤 English-to-Telugu Transliteration (e.g. 'aksharamitra pustakam'):", value="", key="kb_roman_in")
            if roman_in:
                trans_out = engine.transliterate_english_to_telugu(roman_in)
                st.success(f"Transliterated: **{trans_out}**")
                if st.button("➕ Append Transliterated Text", key="btn_append_trans"):
                    st.session_state["virtual_kb_buffer"] = (st.session_state["virtual_kb_buffer"] + " " + trans_out).strip()
                    st.rerun()

        act_b1, act_b2, act_b3 = st.columns([1, 1, 2])
        with act_b1:
            if st.button("⌫ Backspace", key="kb_backspace", use_container_width=True):
                st.session_state["virtual_kb_buffer"] = st.session_state["virtual_kb_buffer"][:-1]
                st.rerun()
        with act_b2:
            if st.button("🗑️ Clear All", key="kb_clear", use_container_width=True):
                st.session_state["virtual_kb_buffer"] = ""
                st.rerun()
        with act_b3:
            if st.button("➕ Spacebar (ఖాళీ)", key="kb_space", use_container_width=True):
                st.session_state["virtual_kb_buffer"] += " "
                st.rerun()

        st.markdown("**అచ్చులు (Achulu):**")
        achu_cols = st.columns(8)
        for idx, item in enumerate(engine.TELUGU_ACHULU):
            with achu_cols[idx % 8]:
                if st.button(item["letter"], key=f"kb_achu_{idx}", use_container_width=True):
                    st.session_state["virtual_kb_buffer"] += item["letter"]
                    st.rerun()

        st.markdown("**గుణింతపు గుర్తులు & ఒత్తు పొల్లు (Guninthalu Matras & Virama '్'):**")
        matra_list = [m for m in engine.TELUGU_GUNINTHALU_SIGNS if m["sign"]] + [{"name": "Pollu / Ottu Joiner", "sign": engine.TELUGU_VIRAMA}]
        m_cols = st.columns(8)
        for idx, m_item in enumerate(matra_list):
            with m_cols[idx % 8]:
                lbl = f"{m_item['sign']} ({m_item['name'].split()[0]})"
                if st.button(lbl, key=f"kb_matra_{idx}", use_container_width=True):
                    st.session_state["virtual_kb_buffer"] += m_item["sign"]
                    st.rerun()

        st.markdown("**హల్లులు (Hallulu - Click Virama '్' between two Hallulu to create an Ottu):**")
        h_cols = st.columns(9)
        for idx, h_item in enumerate(engine.TELUGU_HALLULU):
            with h_cols[idx % 9]:
                if st.button(h_item["letter"], key=f"kb_hallu_{idx}", use_container_width=True):
                    st.session_state["virtual_kb_buffer"] += h_item["letter"]
                    st.rerun()

        if st.session_state["virtual_kb_buffer"]:
            st.markdown("##### 🔍 Live Unicode Akshara Breakdown of Your Constructed Word:")
            kb_seg = engine.segment_telugu_aksharas(st.session_state["virtual_kb_buffer"])
            st.dataframe(pd.DataFrame(kb_seg), use_container_width=True, hide_index=True)

    with tab_coach:
        if active_lang == "Telugu":
            st.markdown("#### 🎙️ Telugu Word Spelling & Pronunciation Coach (ఉచ్చారణ & వర్ణక్రమ శిక్షకుడు)")
            st.markdown("##### 💡 Key Telugu Sound Difference: `గంప` vs `గంట` (సున్నా `ం` Rule)")
            sc1, sc2 = st.columns(2, gap="medium")
            with sc1:
                st.info("**గంప (gum-pa):** `ం` before **ప** (`పవర్గం`) sounds like **మ్ (`m` — lips close)**.")
                if st.button("🔊 Hear గంప (gum-pa)", key="coach_gampa_btn", use_container_width=True):
                    st.session_state["coach_diff_vb"] = ("గంప", "గంప — gum-pa (మ్ sound)")
            with sc2:
                st.info("**గంట (gun-ta):** `ం` before **ట** (`టవర్గం`) sounds like **ణ్ (`ṇ` — tongue curls up)**.")
                if st.button("🔊 Hear గంట (gun-ta)", key="coach_ghanta_btn", use_container_width=True):
                    st.session_state["coach_diff_vb"] = ("గంట", "గంట — gun-ta (ణ్ sound)")
            if st.session_state.get("coach_diff_vb"):
                cd_t, cd_l = st.session_state["coach_diff_vb"]
                ui_comp._play_akshara_voicebox_clip(cd_t, cd_l, language="te", key_suffix="coach_diff")

            st.markdown("---")
            drill_levels = list(engine.TELUGU_PRONUNCIATION_DRILLS.keys())
            sel_level = st.selectbox("Choose Practice Level (Basic → Intermediate → Advanced):", drill_levels, key="coach_drill_lvl")
            drill_rows = engine.TELUGU_PRONUNCIATION_DRILLS[sel_level]
            practice_words = [d["word"] for d in drill_rows]
            drill_note_map = {d["word"]: f"**{d['pronunciation']}** — {d['focus']}" for d in drill_rows}

            target_p_word = st.selectbox("Select a Telugu word to spell & pronounce:", practice_words, key="coach_target_word")
            if target_p_word in drill_note_map:
                st.caption(f"🎯 Coaching Focus: {drill_note_map[target_p_word]}")
            custom_p_word = st.text_input("Or type any custom Telugu word to practice:", value=target_p_word, key="coach_custom_word")

            p_info = engine.analyze_telugu_word_pronunciation(custom_p_word)
            guide_str = "  +  ".join(p_info["syllables"])
            st.info(f"**Syllables (`అక్షరాలు` - {p_info['syllable_count']}):** `{guide_str}`")
            st.success(f"**Exact Letter Spelling (`వర్ణక్రమం`):** `{p_info['exact_spelling']}`")
            for sn in p_info["sunna_notes"]:
                st.markdown(f"- 🔔 {sn}")
            for pt in p_info["pronunciation_tips"]:
                st.markdown(f"- 🗣️ {pt}")

            if st.button(f"🔊 Listen to '{custom_p_word}' (Sushma Voicebox)", key="btn_coach_listen_vb"):
                ui_comp._play_akshara_voicebox_clip(custom_p_word, custom_p_word, language="te", key_suffix="coach_w")
            spoken_attempt = st.text_input("Speak or enter your Telugu pronunciation attempt:", value=custom_p_word, key="coach_attempt_in")
            if st.button("🎯 Evaluate My Pronunciation", key="btn_eval_coach", type="primary"):
                res = engine.align_and_evaluate_reading(custom_p_word, spoken_attempt, duration_sec=3.0, language="Telugu")
                score = res["pronunciation_score"]
                if score >= 85:
                    st.success(f"🌟 **Excellent Pronunciation ({score}%)!** You articulated '{custom_p_word}' accurately.")
                else:
                    st.warning(f"🟠 **Keep Practicing ({score}%)!** Focus on blending each syllable slowly: `{guide_str}`")
        else:
            st.markdown("#### 🎙️ English Word Spelling & Pronunciation Coach")
            en_words = ["harvesting", "environment", "transforming", "pronunciation", "responsibility", "education", "butterfly"]
            target_en_w = st.selectbox("Select an English word to decode & pronounce:", en_words, key="coach_en_target")
            custom_en_w = st.text_input("Or type any custom English word:", value=target_en_w, key="coach_en_custom")
            dec = engine.decode_english_word_phonics(custom_en_w)
            guide_str = dec["blend_guide"]
            st.info(f"**Syllable & Phonetic Breakdown ({dec['syllable_count']} Syllables):** `{guide_str}`")
            if st.button(f"🔊 Listen to '{custom_en_w}' (Sushma Voicebox)", key="btn_coach_en_vb"):
                ui_comp._play_akshara_voicebox_clip(custom_en_w, custom_en_w, language="en", key_suffix="coach_en")
            spoken_en = st.text_input("Speak or enter your English pronunciation attempt:", value=custom_en_w, key="coach_en_attempt")
            if st.button("🎯 Evaluate English Pronunciation", key="btn_eval_coach_en", type="primary"):
                res = engine.align_and_evaluate_reading(custom_en_w, spoken_en, duration_sec=3.0, language="English")
                score = res["pronunciation_score"]
                if score >= 85:
                    st.success(f"🌟 **Excellent Pronunciation ({score}%)!** You articulated '{custom_en_w}' accurately.")
                else:
                    st.warning(f"🟠 **Keep Practicing ({score}%)!** Blend slowly: `{guide_str}`")


# ============================================================================
# 8C. SCREEN 7: BILINGUAL READING LIBRARY (CLASSES 1-10), COMPREHENSION & AI COMPANION
# ============================================================================
def render_bilingual_library():
    """Render Modules 6, 8, 15: 14-Class Adaptive Learning Library, RAG+AI Topic Explorer, Quiz & Companion."""
    student = get_active_authenticated_student()

    tab_adaptive, tab_lib, tab_quiz, tab_comp = st.tabs([
        "🌟 1. My Adaptive Class Library & Topic Search",
        "📖 2. Bilingual Passage Bank",
        "🧠 3. AI Reading Comprehension Quiz",
        "🤖 4. AI Reading Companion (అక్షరమిత్ర నేస్తం)",
    ])

    with tab_adaptive:
        ui_comp.render_learning_library_world(student)

    with tab_lib:
        f1, f2, f3 = st.columns(3)
        with f1:
            lib_lang = st.selectbox("Filter Language:", ["All", "Telugu", "English"], key="lib_f_lang")
        with f2:
            lib_diff = st.selectbox("Filter Difficulty:", ["All", "Beginner", "Intermediate", "Advanced"], key="lib_f_diff")
        with f3:
            lib_search = st.text_input("🔍 Search Title, Grade, or Genre:", value="", key="lib_f_search")

        filtered_passages = engine.BILINGUAL_LIBRARY_PASSAGES
        if lib_lang != "All":
            filtered_passages = [p for p in filtered_passages if p["language"] == lib_lang]
        if lib_diff != "All":
            filtered_passages = [p for p in filtered_passages if p["difficulty"] == lib_diff]
        if lib_search.strip():
            q_s = lib_search.strip().lower()
            filtered_passages = [
                p for p in filtered_passages
                if q_s in p["title"].lower() or q_s in p["grade"].lower() or q_s in p["genre"].lower() or q_s in p["reference_text"].lower()
            ]

        for p_item in filtered_passages:
            st.markdown(
                f"""
                <div class="ecr-card" style="border-left: 4px solid #2563eb; margin-bottom: 14px;">
                    <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
                        <div>
                            <span class="status-pill status-proficient">{p_item['grade']} • {p_item['language']}</span>
                            <span class="status-pill status-advanced" style="margin-left: 6px;">{p_item['genre']}</span>
                            <h3 style="margin: 6px 0 2px 0; color: #1e3a8a;">{p_item['title']}</h3>
                            <p style="margin: 0; font-size: 0.85rem; color: #64748b;">{p_item['subtitle']} • Target: {p_item['target_wpm']} WPM</p>
                        </div>
                    </div>
                    <div class="telugu-text" style="background: #f8fafc; padding: 12px 16px; border-radius: 8px; margin-top: 10px; font-size: 1.08rem; color: #1e293b; line-height: 1.85;">
                        {p_item['reference_text']}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            b_col1, b_col2 = st.columns([1.05, 1.95])
            with b_col1:
                if st.button("🎙️ Practice & Assess This Passage ➜", key=f"lib_open_{p_item['id']}", type="primary", use_container_width=True):
                    st.session_state["selected_language"] = p_item["language"]
                    st.session_state["selected_difficulty"] = p_item["difficulty"]
                    st.session_state["custom_passage"] = {
                        **data.get_passage(p_item["language"], p_item["difficulty"]),
                        "title": p_item["title"],
                        "subtitle": p_item["subtitle"],
                        "grade_band": p_item["grade"],
                        "target_wpm": p_item["target_wpm"],
                        "reference_text": p_item["reference_text"],
                        "student_recognized_text": p_item["reference_text"],
                    }
                    st.session_state["active_screen"] = "reading_assessment"
                    st.rerun()
            with b_col2:
                vocab_items = [f"**{k}**: {v}" for k, v in p_item.get("vocabulary", {}).items()]
                if vocab_items:
                    st.caption("📘 **Key Vocabulary:** " + "  |  ".join(vocab_items))

    with tab_quiz:
        st.markdown("#### 🧠 AI Reading Comprehension Assessment (MCQ, Fill-in-the-Blank & True/False)")
        quiz_passage_titles = {p["id"]: f"{p['title']} ({p['grade']} - {p['language']})" for p in engine.BILINGUAL_LIBRARY_PASSAGES}
        selected_pid = st.selectbox("Select Passage for Comprehension Check:", list(quiz_passage_titles.keys()), format_func=lambda x: quiz_passage_titles[x], key="quiz_pid_sel")
        chosen_p = next(p for p in engine.BILINGUAL_LIBRARY_PASSAGES if p["id"] == selected_pid)

        st.info(f"📖 **Passage Reference:** {chosen_p['reference_text']}")
        questions = chosen_p.get("comprehension", [])
        user_answers = {}
        for idx, q_obj in enumerate(questions):
            q_type_badge = {"MCQ": "Multiple Choice", "TF": "True / False", "FIB": "Fill in the Blank"}.get(q_obj["type"], "Question")
            st.markdown(f"**Q{idx + 1} [{q_type_badge}]: {q_obj['q']}**")
            user_answers[idx] = st.radio(
                f"Select answer for Q{idx + 1}:",
                q_obj["options"],
                key=f"quiz_ans_{selected_pid}_{idx}",
                label_visibility="collapsed",
                horizontal=True,
            )

        if st.button("✅ Submit Comprehension Answers", key="btn_submit_quiz", type="primary"):
            correct_c = 0
            for idx, q_obj in enumerate(questions):
                if user_answers.get(idx) == q_obj["answer"]:
                    correct_c += 1
                    st.success(f"✔ Q{idx + 1}: Correct! ({q_obj['answer']})")
                else:
                    st.error(f"✘ Q{idx + 1}: Your answer '{user_answers.get(idx)}' — Expected: **{q_obj['answer']}**")
            pct = engine.save_comprehension_attempt(
                student_id=student["student_id"],
                passage_title=chosen_p["title"],
                language=chosen_p["language"],
                total_questions=len(questions),
                correct_answers=correct_c,
                student_name=student["name"],
                grade=student["grade"],
                user_email=student["email"],
            )
            st.metric("🎯 Comprehension Score", f"{pct}%", f"{correct_c} / {len(questions)} Correct")

    with tab_comp:
        st.markdown("#### 🤖 AI Reading Companion (అక్షరమిత్ర నేస్తం - Word & Sentence Explainer)")
        st.caption("Ask about any difficult Telugu or English word, sentence meaning, or pronunciation tip!")
        q_col1, q_col2 = st.columns([3, 1])
        with q_col1:
            comp_query = st.text_input("Ask AksharaMitra Companion:", placeholder="e.g., గ్రంథాలయం అంటే ఏమిటి? or Explain 'harvesting'", key="comp_query_in")
        with q_col2:
            st.markdown("<br>", unsafe_allow_html=True)
            ask_clicked = st.button("💬 Ask Companion", key="btn_ask_comp", type="primary", use_container_width=True)

        if ask_clicked and comp_query:
            curr_p = st.session_state.get("custom_passage") or data.get_passage(st.session_state["selected_language"], st.session_state["selected_difficulty"])
            ans_text = engine.ask_reading_companion(
                query=comp_query,
                passage_context=curr_p["reference_text"],
                language=st.session_state["selected_language"],
                grade=student["grade"],
            )
            st.session_state["companion_chat_history"].insert(0, {"q": comp_query, "a": ans_text})

        for turn in st.session_state["companion_chat_history"][:5]:
            st.markdown(
                f"""
                <div class="ecr-card" style="border-left: 4px solid #10b981; background: #f0fdf4; margin-bottom: 10px;">
                    <div style="font-weight: 700; color: #1e3a8a; margin-bottom: 6px;">🧒 Student Asked: "{turn['q']}"</div>
                    <div style="color: #0f172a; font-size: 0.95rem; line-height: 1.7;">{turn['a']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )


# ============================================================================
# 8D. SCREEN 8: PARENT PROGRESS DASHBOARD & OFFLINE READING MODE
# ============================================================================
def render_parent_dashboard():
    """Render Modules 12 & 13: Parent Progress Dashboard strictly scoped to authorized linked children."""
    student = get_active_authenticated_student()

    ds.render_module_hero(
        "👪 Parent Progress Portal & Offline Reading Mode (తల్లిదండ్రుల వేదిక)",
        f"Guardian Account: {student['name']} ({student['email'] or student['student_id']})",
        badge_text="PARENT PORTAL",
        icon="👪",
    )

    import akshara_relationships as rel
    p_uid = student["student_id"]
    linked_kids = rel.get_authorized_children_for_parent(p_uid)
    with st.expander(f"👨‍👩‍👧‍👦 Linked Children ({len(linked_kids)} / {rel.MAX_PARENT_ACTIVE_CHILDREN} Max) & Guardian Verification", expanded=(len(linked_kids) == 0)):
        lc1, lc2, lc3 = st.columns(3)
        with lc1:
            link_sid = st.text_input("Child Student ID:", placeholder="e.g., USR-00001", key="p_link_sid")
        with lc2:
            link_code = st.text_input("Guardian Verification Code:", placeholder="e.g., PR-XXXXXX", key="p_link_code")
        with lc3:
            link_rel = st.selectbox("Relationship:", ["mother", "father", "guardian"], key="p_link_rel")
        if st.button("🔗 Link Child Account", key="btn_link_child") and link_sid.strip() and link_code.strip():
            lres = rel.link_parent_to_child(p_uid, link_sid.strip(), link_code.strip(), relationship_type=link_rel)
            if lres.get("ok"):
                st.success(f"Linked child {link_sid.strip()} ({link_rel})!")
                st.rerun()
            else:
                st.error(lres.get("message", "Could not verify guardian code."))
        if st.button("🔑 Generate Guardian Invite Code for Current Student", key="btn_gen_p_code"):
            g = rel.generate_parent_link_code(p_uid, actor_user_id=p_uid)
            st.info(f"Guardian Link Code for `{p_uid}`: `{g['code']}` (Single-use, expires in 72h)")

    if not linked_kids:
        st.info(
            "👨‍👩‍👧‍👦 No child account is linked yet. Link your child above using their **Student ID** and single-use "
            "**Guardian Verification Code** to view their authorized reading assessments, weak words, and certificates."
        )
        return

    kid_map = {k["student_id"]: k for k in linked_kids}
    sel_child_id = st.selectbox(
        "👧👦 Select Linked Child:",
        list(kid_map.keys()),
        format_func=lambda cid: f"{kid_map[cid].get('student_name') or cid} ({kid_map[cid].get('grade') or 'Student'} • {kid_map[cid].get('relationship_type') or 'child'})",
        key="parent_selected_child_id",
    )
    if not rel.authorize_student_access(p_uid, sel_child_id, "parent"):
        st.error("🔒 Unauthorized child access blocked.")
        return

    with st.expander("🔓 Manage / Revoke Child Access"):
        st.caption(f"Revoking access immediately removes `{sel_child_id}` from your Parent Portal.")
        if st.button(f"🚫 Unlink Child ({sel_child_id})", key=f"btn_unlink_{sel_child_id}"):
            ures = rel.unlink_parent_child(p_uid, sel_child_id)
            if ures.get("ok"):
                st.session_state.pop("parent_selected_child_id", None)
                st.success(ures.get("message", "Child access revoked."))
                st.rerun()
            else:
                st.error(ures.get("message", "Could not unlink child."))

    child_rec = kid_map[sel_child_id]
    child_name = child_rec.get("student_name") or sel_child_id
    child_grade = child_rec.get("grade") or student["grade"]
    gam = engine.get_student_dashboard_summary(sel_child_id)
    assignments = engine.get_teacher_assignments(grade=child_grade, student_id=sel_child_id)
    safe_name = _html.escape(str(child_name))

    import akshara_mastery_engine as mastery_eng
    p_elig_te = mastery_eng.check_class_mastery_eligibility(sel_child_id, child_grade, "Telugu")
    p_elig_en = mastery_eng.check_class_mastery_eligibility(sel_child_id, child_grade, "English")
    p_certs = mastery_eng.get_student_certificates(sel_child_id)
    st.caption(
        f"👤 Viewing Child: **{child_name}** (`{sel_child_id}`) • "
        f"🎓 Mastery ({child_grade}): Telugu **{p_elig_te['progress_pct']}%** | English **{p_elig_en['progress_pct']}%** • "
        f"Earned Certificates: **{len(p_certs)}**"
    )

    p1, p2, p3, p4 = st.columns(4)
    with p1:
        st.metric("📖 Completed Assessments", f"{gam['completed_assessments']}")
    with p2:
        st.metric("🎯 Average Accuracy", f"{gam['avg_accuracy']}%")
    with p3:
        st.metric("🔥 Daily Reading Streak", f"{gam['streak_days']} Days")
    with p4:
        st.metric("🌟 Earned Points", f"{gam['points']} XP", f"Level {gam['level']}")

    st.markdown("---")
    c_left, c_right = st.columns(2, gap="large")

    with c_left:
        st.markdown("#### 🏡 Recommended Home Practice for Parents (ఇంటి వద్ద అభ్యాస సూచనలు)")
        weak_list = gam.get("weak_words") or []
        focus_html = (
            f"<b>Words to Practice Together at Home:</b> <code>{_html.escape(', '.join(weak_list))}</code>"
            if weak_list
            else "<i>Complete a reading assessment to identify specific words to practice at home.</i>"
        )
        st.markdown(
            f"""
            <div class="ecr-card" style="border-left: 4px solid #f59e0b;">
                <div class="ecr-card-header">🎯 Focus Areas Identified</div>
                <p style="font-size: 0.92rem; color: #334155;">
                    {focus_html}
                </p>
                <ul style="font-size: 0.9rem; color: #475569; line-height: 1.8;">
                    <li><b>10-Minute Evening Read-Aloud:</b> Practice together with {safe_name} using the <i>Listen-and-Follow Slow Pace</i> player.</li>
                    <li><b>Finger-Pointing Technique:</b> Point at each Telugu Gunintham / Ottu word while reading aloud.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if assignments:
            st.markdown("##### 📬 Teacher Assigned Homework")
            for a in assignments[:3]:
                st.info(f"📌 **{a['passage_title']}** ({a['language']} - {a['difficulty']})\n\nTeacher Note: *{a['notes']}*")

        st.markdown("##### 🚀 Quick Parent Guided Practice (1-Click Launch)")
        pg1, pg2 = st.columns(2)
        with pg1:
            if st.button("🎙️ Read Together (Slow Pace)", key="parent_go_read", use_container_width=True, type="primary"):
                st.session_state["active_user_role"] = "Student"
                st.session_state["active_screen"] = "reading_assessment"
                st.rerun()
            if st.button("📚 Read Picture Book", key="parent_go_story", use_container_width=True):
                st.session_state["active_user_role"] = "Student"
                st.session_state["active_screen"] = "stories_world"
                st.rerun()
        with pg2:
            if st.button("🔤 Practice Weak Letters", key="parent_go_letters", use_container_width=True):
                st.session_state["active_user_role"] = "Student"
                st.session_state["active_screen"] = "akshara_phonics_lab"
                st.rerun()
            if st.button("❓ Parent Help Guide", key="parent_go_help", use_container_width=True):
                st.session_state["active_screen"] = "help_guide"
                st.rerun()

    with c_right:
        st.markdown("#### 📴 Offline Reading Mode (ఇంటర్నెట్ లేకుండా చదువుకునే సదుపాయం)")
        st.caption("Download bilingual lesson packs to practice offline on any phone or tablet, and sync progress when internet returns.")

        offline_pack = {
            "platform": "SHR Trinity - AksharaMitra Offline Lesson Pack",
            "student_id": sel_child_id,
            "student_name": child_name,
            "grade": child_grade,
            "downloaded_at": datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC"),
            "lessons": engine.BILINGUAL_LIBRARY_PASSAGES,
            "guninthalu_reference": engine.generate_gunintham_chart("క"),
            "ottulu_reference": engine.generate_ottulu_examples(),
        }
        offline_json_str = json.dumps(offline_pack, ensure_ascii=False, indent=2)

        st.download_button(
            label="📥 Download Complete Offline Bilingual Lesson Pack (.json)",
            data=offline_json_str.encode("utf-8"),
            file_name=f"AksharaMitra_Offline_Pack_{sel_child_id}.json",
            mime="application/json",
            use_container_width=True,
            type="primary",
        )
        rep_html = learn_engine.generate_printable_student_report_html(sel_child_id, child_name, child_grade)
        st.download_button(
            label="🖨️ Download Printable Progress Report (.html)",
            data=rep_html.encode("utf-8"),
            file_name=f"AksharaMitra_Progress_Report_{sel_child_id}.html",
            mime="text/html",
            use_container_width=True,
        )
        with st.expander("🔑 Configure Parent/Teacher 4-Digit PIN"):
            new_pin_val = st.text_input("Set 4-Digit Parent PIN:", type="password", max_chars=8, key="set_parent_pin_in")
            if st.button("💾 Save Parent PIN", key="btn_save_parent_pin"):
                if learn_engine.set_parent_pin(p_uid, new_pin_val):
                    st.success("Parent PIN saved securely!")
                else:
                    st.error("Please enter at least 4 digits (numbers only).")

        if os.environ.get("AKSHARA_ENABLE_OFFLINE_BETA") == "1":
            st.caption("Offline sync is currently in beta and requires explicit backend validation.")


# ============================================================================
# 9. FOOTER & MAIN ORCHESTRATOR
# ============================================================================
def render_footer():
    """Render clean, age-adaptive AksharaMitra footer preserving aksharamitra.shrtrinity.io without placeholder links."""
    active_cls = str(st.session_state.get("selected_grade") or "Class 4")
    t = ds.get_age_theme_tokens(active_cls)
    footer_logo_uri = get_aksharamitra_robot_logo_b64() or get_shr_trinity_logo_b64()
    f_logo_html = (
        f'<img src="{footer_logo_uri}" alt="AksharaMitra Logo" style="width:52px; height:52px; border-radius:14px; object-fit:contain; flex-shrink:0; box-shadow:0 4px 12px rgba(0,0,0,0.28);" />'
        if footer_logo_uri
        else ""
    )

    st.markdown(
        f"""
        <div class="ak-enter ak-default-footer" style="margin-top: 28px; padding: 26px 32px 16px 32px; background: #0b254f; color: #ffffff; border-radius: {t['radius']} {t['radius']} 0 0; box-shadow: 0 -4px 18px rgba(15,23,42,0.16);">
            <div style="display:grid; grid-template-columns: 1.6fr 1fr 1fr 1fr; gap:20px; align-items:start;">
                <div style="display:flex; align-items:center; gap:14px;">
                    {f_logo_html}
                    <div>
                        <div style="font-family:'Lobster Two', 'Noto Sans Telugu', cursive; font-size:1.28rem; font-weight:700; color:#ffffff;">AksharaMitra &bull; <span style="font-family:'Noto Sans Telugu',sans-serif; color:#fb923c;">అక్షరమిత్ర</span></div>
                        <p style="font-size:0.84rem; color:#cbd5e1; line-height:1.45; margin:4px 0 0 0;">
                            Making Every Child's Reading Journey Visible &mdash; Bilingual Telugu &amp; English AI Reading Platform by SHR Trinity.
                        </p>
                    </div>
                </div>
                <div style="font-size:0.84rem; color:#e2e8f0; line-height:1.95;">
                    <div style="color:#fb923c; font-weight:800;">Learning Modules</div>
                    <div>Aksharamala &amp; Phonics</div>
                    <div>Stories, Games &amp; Rhymes</div>
                </div>
                <div style="font-size:0.84rem; color:#e2e8f0; line-height:1.95;">
                    <div style="color:#fb923c; font-weight:800;">Official Portal</div>
                    <div><a href="https://aksharamitra.shrtrinity.io" target="_blank" rel="noopener" style="color:#fde047; text-decoration:none;">aksharamitra.shrtrinity.io</a></div>
                    <div><a href="mailto:contact@shrtrinity.com" style="color:#cbd5e1; text-decoration:none;">contact@shrtrinity.com</a></div>
                </div>
                <div style="font-size:0.84rem; color:#e2e8f0; line-height:1.95;">
                    <div style="color:#fb923c; font-weight:800;">Connect</div>
                    <div><a href="https://www.youtube.com/@SHRTrinity" target="_blank" rel="noopener" style="color:#cbd5e1; text-decoration:none;">YouTube: @SHRTrinity</a></div>
                    <div><a href="https://www.instagram.com/shrtrinity" target="_blank" rel="noopener" style="color:#cbd5e1; text-decoration:none;">Instagram: @shrtrinity</a></div>
                </div>
            </div>
            <div style="border-top:1px solid rgba(255,255,255,0.14); margin-top:16px; padding-top:10px; text-align:center; font-size:0.78rem; color:#94a3b8;">
                &copy; 2026 AksharaMitra &bull; aksharamitra.shrtrinity.io &bull; SHR Trinity. All rights reserved.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_main_app():
    """Main application router handling styles, header, sidebar, all 5 screens, and footer."""
    inject_custom_styles()
    init_session_state()

    # Ensure authenticated session token is always synced to session_state & query_params so <a href> navigation never logs out
    try:
        _au = st.session_state.get("authenticated_user")
        if isinstance(_au, dict) and _au.get("auth_provider") != "guest":
            _tok = str(st.session_state.get("_akshara_session_token") or st.query_params.get("shr_session") or "").strip()
            if not _tok:
                _em = str(_au.get("email") or _au.get("username") or "").strip().lower()
                if _em:
                    import auth_guard as _ag_sync
                    _tok = _ag_sync._create_signed_session_token(_em)
            if _tok:
                st.session_state["_akshara_session_token"] = _tok
                if not st.query_params.get("shr_session"):
                    st.query_params["shr_session"] = _tok
    except Exception:
        pass

    # Handle interactive navigation & state updates from exact Student Main Page links
    try:
        qp = st.query_params
        _q_nav = str(qp.get("ak_nav", "") or "").strip()
        _q_cls = str(qp.get("ak_cls", "") or "").strip()
        _q_lang = str(qp.get("ak_lang", "") or "").strip()
        _q_quick = str(qp.get("ak_quick_read", "") or "").strip()
        _qp_changed = False
        if _q_lang in ("Telugu", "English"):
            st.session_state["selected_language"] = _q_lang
            st.session_state["selected_lang"] = _q_lang
            st.session_state["custom_passage"] = None
            qp.pop("ak_lang", None)
            _qp_changed = True
        if _q_cls:
            import akshara_class_content as _cc_qp
            if _q_cls in _cc_qp.ALL_CLASSES:
                st.session_state["selected_grade"] = _q_cls
                st.session_state["selected_class"] = _q_cls
                st.session_state["custom_passage"] = None
            qp.pop("ak_cls", None)
            _qp_changed = True
        if _q_quick == "1":
            import akshara_topic_catalog as _cat_qp
            _qr_cls = str(st.session_state.get("selected_grade") or "Pre-Primary")
            _qr_lang = str(st.session_state.get("selected_language") or "Telugu")
            _qr_topics = _cat_qp.get_topics_for_class(_qr_cls, _qr_lang)
            if _qr_topics:
                st.session_state["custom_passage"] = _qr_topics[0]
            st.session_state["active_screen"] = "reading_assessment"
            st.session_state["active_user_role"] = "Student"
            qp.pop("ak_quick_read", None)
            qp.pop("ak_nav", None)
            _qp_changed = True
        elif _q_nav:
            _allowed_screens = {
                "student_dashboard", "class_dashboard", "class_picker", "my_account",
                "reading_topics", "spelling_practice", "reading_assessment",
                "reading_analysis", "assessment_results", "akshara_phonics_lab",
                "stories_world", "learning_games", "music_rhymes",
                "teacher_dashboard", "parent_dashboard", "help_guide",
                "daily_challenges", "reward_shop", "bilingual_library",
            }
            if _q_nav in _allowed_screens:
                st.session_state["active_screen"] = _q_nav
                if _q_nav == "teacher_dashboard":
                    st.session_state["active_user_role"] = "Teacher"
                elif _q_nav == "parent_dashboard":
                    st.session_state["active_user_role"] = "Parent"
                else:
                    st.session_state["active_user_role"] = "Student"
            qp.pop("ak_nav", None)
            _qp_changed = True
        if _qp_changed:
            st.rerun()
    except Exception:
        pass

    ds.inject_age_adaptive_theme(
        str(st.session_state.get("selected_grade") or get_active_authenticated_student().get("grade", "Class 4"))
    )
    render_header()
    render_sidebar()

    current_screen = st.session_state["active_screen"]

    if current_screen == "student_dashboard":
        render_student_dashboard()
    elif current_screen == "class_dashboard":
        ui_comp.render_class_dashboard_page(get_active_authenticated_student())
    elif current_screen == "class_picker":
        render_class_picker_page()
    elif current_screen == "my_account":
        render_my_account_page()
    elif current_screen == "reading_topics":
        ui_comp.render_reading_topics_page(get_active_authenticated_student())
    elif current_screen == "spelling_practice":
        ui_comp.render_spelling_practice_page(get_active_authenticated_student())
    elif current_screen == "reading_assessment":
        render_reading_assessment()
    elif current_screen == "reading_analysis":
        render_reading_analysis()
    elif current_screen == "assessment_results":
        render_assessment_results()
    elif current_screen == "akshara_phonics_lab":
        render_akshara_phonics_lab()
    elif current_screen == "stories_world":
        ui_comp.render_stories_world(get_active_authenticated_student())
    elif current_screen == "music_rhymes":
        ui_comp.render_music_rhymes_studio(get_active_authenticated_student())
    elif current_screen == "learning_games":
        ui_comp.render_learning_games_arcade(get_active_authenticated_student())
    elif current_screen == "daily_challenges":
        _dc_tab1, _dc_tab2 = st.tabs(["🏆 Levels, Mastery & Certificates", "🎯 Daily Challenges & Badges"])
        with _dc_tab1:
            ui_comp.render_progressive_mastery_hub(get_active_authenticated_student())
        with _dc_tab2:
            ui_comp.render_daily_challenges_hub(get_active_authenticated_student())
    elif current_screen == "reward_shop":
        ui_comp.render_robot_reward_shop(get_active_authenticated_student())
    elif current_screen == "bilingual_library":
        render_bilingual_library()
    elif current_screen == "help_guide":
        ui_comp.render_help_guide()
    elif current_screen == "teacher_dashboard":
        if ui_comp.render_adult_gate(get_active_authenticated_student(), "Teacher Dashboard"):
            render_teacher_dashboard()
    elif current_screen == "parent_dashboard":
        if ui_comp.render_adult_gate(get_active_authenticated_student(), "Parent Portal"):
            render_parent_dashboard()
    else:
        render_student_dashboard()

    render_footer()

