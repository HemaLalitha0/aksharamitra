"""
AksharaMitra — Stage 5 UI/UX Redesign Automated Verification Suite
Tests 4-band age-adaptive theming, single hamburger navigation order, dynamic class indicator,
and zero-exception AppTest rendering across all 4 age groups in an isolated temp SQLite DB.
"""
from __future__ import annotations

import os
import tempfile

_fd, _tmp_db = tempfile.mkstemp(prefix="akshara_stage5_ui_", suffix=".db")
os.close(_fd)
os.environ["SHR_AUTH_DB_PATH"] = _tmp_db

from streamlit.testing.v1 import AppTest
import auth_guard
import akshara_design_system as ds


def cleanup():
    for ext in ("", "-wal", "-shm"):
        p = _tmp_db + ext
        if os.path.exists(p):
            try:
                os.remove(p)
            except Exception:
                pass


def main():
    auth_guard.init_auth_tables()

    # 1. Verify 4 distinct age-group theme bands
    reps = [("Nursery", "group_a_early"), ("Class 4", "group_b_primary"), ("Class 7", "group_c_middle"), ("Class 10", "group_d_senior")]
    seen_grads = set()
    seen_labels = set()
    for cls, expected_band in reps:
        assert ds.get_age_group(cls) == expected_band, f"{cls} -> {ds.get_age_group(cls)}"
        tok = ds.get_age_theme_tokens(cls)
        seen_grads.add(tok["hero_grad"])
        seen_labels.add(tok["band_label"])
    assert len(seen_grads) == 4 and len(seen_labels) == 4, "All 4 age bands must have distinct visual palettes"
    print("[PASS] 1. All 4 age-group bands (Pre-Primary–C2, C3–C5, C6–C8, C9–C10) have distinct palettes & labels")

    user = {
        "id": 901,
        "username": "stage5_student@shrtrinity.com",
        "email": "stage5_student@shrtrinity.com",
        "full_name": "Kavya Rao",
        "user_role": "student",
        "grade_class": "Class 4",
    }

    # 2. Verify AppTest renders Home & Class Dashboard across all 4 age bands with dynamic header & age-appropriate hero
    for cls, expected_band in reps:
        at = AppTest.from_file("pages/AksharaMitra.py", default_timeout=25)
        at.session_state["authenticated_user"] = user
        at.session_state["logged_in"] = True
        at.session_state["selected_grade"] = cls
        at.session_state["selected_language"] = "Telugu"
        at.session_state["active_screen"] = "student_dashboard"
        at.run()
        assert len(at.exception) == 0, f"Exception on Home for {cls}: {at.exception}"
        all_md = "\n".join(str(m.value) for m in at.markdown)
        assert f"Active Class: {cls}" in all_md, f"Header must dynamically display Active Class: {cls}"
        if expected_band == "group_d_senior":
            assert "Precision Reading" in all_md, "Class 10 must show mature Senior Academic hero"
            assert "Where Young Readers" not in all_md, "Class 10 must NOT show early-reader hero"
        elif expected_band == "group_c_middle":
            assert "Master Bilingual Reading" in all_md, "Class 7 must show Middle School Academy hero"
        else:
            assert "Where Young Readers" in all_md, f"{cls} must show playful Young Readers hero"
    print("[PASS] 2. Home screen renders with 0 exceptions across all 4 age bands with dynamic Active Class header")

    # 3. Verify single left-side hamburger drawer order (11 items + Account + Email + Sign Out)
    at_nav = AppTest.from_file("pages/AksharaMitra.py", default_timeout=25)
    at_nav.session_state["authenticated_user"] = user
    at_nav.session_state["logged_in"] = True
    at_nav.session_state["selected_grade"] = "Class 5"
    at_nav.session_state["left_menu_open"] = True
    at_nav.session_state["active_screen"] = "student_dashboard"
    at_nav.run()
    assert len(at_nav.exception) == 0, f"Sidebar drawer exception: {at_nav.exception}"

    expected_order = [
        "sb_drawer_student_dashboard",
        "sb_drawer_class_dashboard",
        "sb_drawer_class_picker",
        "sb_drawer_akshara_phonics_lab",
        "sb_drawer_reading_topics",
        "sb_drawer_stories_world",
        "sb_drawer_learning_games",
        "sb_drawer_music_rhymes",
        "sb_drawer_teacher_dashboard",
        "sb_drawer_parent_dashboard",
        "sb_drawer_help_guide",
        "sb_drawer_my_account",
        "sb_drawer_sign_out",
    ]
    sb_keys = [b.key for b in at_nav.sidebar.button if b.key and b.key.startswith("sb_drawer_")]
    assert sb_keys == expected_order, f"Drawer order mismatch:\n  got: {sb_keys}\n  exp: {expected_order}"
    sb_md = "\n".join(str(m.value) for m in at_nav.sidebar.markdown)
    assert "stage5_student@shrtrinity.com" in sb_md, "Dynamic logged-in email must appear inside hamburger drawer"
    print("[PASS] 3. Single left-side hamburger drawer has exact 11-item order + Account + Email + Sign Out")

    # 4. Verify Class Dashboard renders cleanly for Class 10 and Nursery
    for cls in ("Nursery", "Class 10"):
        at_cd = AppTest.from_file("pages/AksharaMitra.py", default_timeout=25)
        at_cd.session_state["authenticated_user"] = user
        at_cd.session_state["logged_in"] = True
        at_cd.session_state["selected_grade"] = cls
        at_cd.session_state["active_screen"] = "class_dashboard"
        at_cd.run()
        assert len(at_cd.exception) == 0, f"Class Dashboard exception for {cls}: {at_cd.exception}"
    print("[PASS] 4. Class Dashboard renders with 0 exceptions for Nursery and Class 10")

    print("\nALL 4 STAGE 5 UI/UX VERIFICATION CHECKS PASSED!")


if __name__ == "__main__":
    try:
        main()
    finally:
        cleanup()
