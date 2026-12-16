"""
AksharaMitra (అక్షరమిత్ర) – AI-Powered Bilingual Reading Intelligence & Personalized Learning Platform
An Education Technology Innovation by SHR Trinity
Multi-page Entrypoint with Gmail & Email Auth Guard
"""
import os
import sys

# Ensure project root (/app) is on sys.path when pages/AksharaMitra.py is run directly
_ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _ROOT_DIR not in sys.path:
    sys.path.insert(0, _ROOT_DIR)

import streamlit as st

# Configure browser tab title and icon for AksharaMitra
try:
    st.set_page_config(
        page_title="AksharaMitra | అక్షరమిత్ర – SHR Trinity",
        page_icon="📖",
        layout="wide",
        initial_sidebar_state="expanded",
    )
except Exception:
    pass

import importlib
import auth_guard
importlib.reload(auth_guard)
from auth_guard import render_auth_page
from telugu_reading_app import render_main_app

# Support direct open without sign-in ONLY when explicitly enabled for local preview
try:
    _allow_guest = os.environ.get("AKSHARA_ALLOW_GUEST_PREVIEW", "").strip() == "1"
    _is_guest = _allow_guest and str(st.query_params.get("guest", "")).lower() in ("1", "true", "yes")
except Exception:
    _is_guest = False

if _is_guest and not st.session_state.get("logged_in"):
    st.session_state["logged_in"] = True
    st.session_state["authenticated_user"] = {
        "user_id": "USR-GUEST",
        "student_id": "USR-GUEST",
        "email": "guest@aksharamitra.local",
        "full_name": "Explorer",
        "user_role": "student",
        "auth_provider": "guest",
    }

# Check authentication gate
is_logged_in = render_auth_page(
    app_title="AksharaMitra (అక్షరమిత్ర)",
    app_subtitle="Bilingual Telugu & English AI Reading Platform. Sign in or create an account to begin.",
    icon_emoji="📖",
)

if is_logged_in:
    render_main_app()
