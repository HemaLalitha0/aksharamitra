"""
AksharaMitra (అక్షరమిత్ర) — Master Release E2E, Security & Deployment Manifest Verification
Executes isolated, non-destructive end-to-end checks across:
1. Full Auth Lifecycle (register, wrong-password reject, login, session verify, logout revocation)
2. All 14 Classes x 2 Languages (Telugu & English) Class Dashboard rendering with 0 exceptions
3. All 19 Application Routes rendering with 0 exceptions
4. Honest Reading Intelligence (perfect, skipped, repeated, substituted, Telugu script)
5. 7,000-Item Curriculum Inventory Verification (14 classes x 500 items each)
6. Exact 4 Canonical Voicebox Profile IDs & Section Assignments
7. Hostinger Deployment Manifest & Secret-Exclusion Hygiene
"""
from __future__ import annotations

import os
import tempfile
import sys

_fd, _tmp_db = tempfile.mkstemp(prefix="akshara_master_e2e_", suffix=".db")
os.close(_fd)
os.environ["SHR_AUTH_DB_PATH"] = _tmp_db

from streamlit.testing.v1 import AppTest
import auth_guard
import akshara_class_content as cc
import akshara_topic_catalog as cat
import aksharamitra_engine as eng
import akshara_voice_config as vcfg
import voicebox_client

REPO = os.path.dirname(os.path.abspath(__file__))


def cleanup() -> None:
    for ext in ("", "-wal", "-shm"):
        p = _tmp_db + ext
        if os.path.exists(p):
            try:
                os.remove(p)
            except Exception:
                pass


def main() -> None:
    auth_guard.init_auth_tables()

    # 1. Authentication lifecycle (register -> reject wrong pw -> login -> token verify -> logout revoke)
    import hashlib
    ok_reg, msg_reg = auth_guard.register_user_account(
        "release_student@example.com", "StrongPass!2026", "Release Student"
    )
    assert ok_reg, f"Registration failed: {msg_reg}"
    ok_dup, _ = auth_guard.register_user_account(
        "release_student@example.com", "StrongPass!2026", "Duplicate"
    )
    assert not ok_dup, "Duplicate registration must be blocked"
    ok_bad, _, _ = auth_guard.authenticate_credentials("release_student@example.com", "WrongPass!")
    assert not ok_bad, "Wrong password must be rejected"
    ok_login, msg_login, user_obj = auth_guard.authenticate_credentials("release_student@example.com", "StrongPass!2026")
    assert ok_login and isinstance(user_obj, dict), f"Valid login failed: {msg_login} {user_obj}"
    tok = auth_guard._create_signed_session_token("release_student@example.com")
    assert auth_guard._verify_signed_session_token(tok) == "release_student@example.com"
    th = hashlib.sha256(tok.encode("utf-8")).hexdigest()
    conn = auth_guard.get_db_connection()
    conn.execute("UPDATE akshara_sessions SET revoked = 1 WHERE token_hash = ?", (th,))
    conn.commit()
    conn.close()
    assert auth_guard._verify_signed_session_token(tok) is None, "Revoked token must be rejected immediately"
    print("[PASS] 1. Auth lifecycle (register, duplicate block, wrong-pw block, login, session token, logout revoke)")

    user = {
        "id": int(user_obj.get("id") or 1),
        "username": "release_student@example.com",
        "email": "release_student@example.com",
        "full_name": "Release Student",
        "user_role": "student",
        "grade_class": "Class 4",
    }

    # 2. All 14 classes x 2 languages Class Dashboard rendering
    for cls in cc.ALL_CLASSES:
        for lang in ("Telugu", "English"):
            at = AppTest.from_file("pages/AksharaMitra.py", default_timeout=25)
            at.session_state["authenticated_user"] = user
            at.session_state["logged_in"] = True
            at.session_state["selected_grade"] = cls
            at.session_state["selected_language"] = lang
            at.session_state["active_screen"] = "class_dashboard"
            at.run()
            assert len(at.exception) == 0, f"Class Dashboard exception for {cls}/{lang}: {at.exception}"
    print(f"[PASS] 2. All {len(cc.ALL_CLASSES)} classes x 2 languages (28 class dashboard renders) passed with 0 exceptions")

    # 3. All 19 routes render with 0 exceptions
    screens = [
        "student_dashboard", "class_dashboard", "class_picker", "my_account",
        "reading_topics", "spelling_practice", "reading_assessment", "reading_analysis",
        "assessment_results", "akshara_phonics_lab", "stories_world", "learning_games",
        "music_rhymes", "daily_challenges", "reward_shop", "bilingual_library",
        "teacher_dashboard", "parent_dashboard", "help_guide",
    ]
    for scr in screens:
        at = AppTest.from_file("pages/AksharaMitra.py", default_timeout=25)
        at.session_state["authenticated_user"] = user
        at.session_state["logged_in"] = True
        at.session_state["selected_grade"] = "Class 4"
        at.session_state["selected_language"] = "Telugu"
        at.session_state["active_screen"] = scr
        at.run()
        assert len(at.exception) == 0, f"Route {scr} exception: {at.exception}"
    print(f"[PASS] 3. All {len(screens)} application routes rendered with 0 exceptions")

    # 4. Honest reading intelligence checks
    perfect = eng.align_and_evaluate_reading(
        "the sun is bright today", "the sun is bright today", duration_sec=4.5, language="English", class_level="Class 3"
    )
    imperfect = eng.align_and_evaluate_reading(
        "the sun is bright today", "the the sun dark", duration_sec=5.0, language="English", class_level="Class 3"
    )
    assert perfect["accuracy_pct"] > imperfect["accuracy_pct"], "Imperfect read must score lower than exact read"
    assert imperfect["repeated_words"] >= 1, "Repeated word 'the' must be counted"
    assert imperfect["skipped_words"] >= 1, "Skipped words must be counted"
    assert imperfect["mispronounced_words"] >= 1, "Substituted word must be counted"
    te_eval = eng.align_and_evaluate_reading(
        "అమ్మ పాఠశాలకు వెళ్ళింది", "అమ్మ పాఠశాలకు వెళ్ళింది", duration_sec=4.0, language="Telugu", class_level="Class 2"
    )
    assert te_eval["accuracy_pct"] >= 95.0, f"Telugu exact read unexpectedly low: {te_eval['accuracy_pct']}"
    print(
        f"[PASS] 4. Reading intelligence honest scoring verified "
        f"(EN exact={perfect['accuracy_pct']}% vs imperfect={imperfect['accuracy_pct']}%, TE exact={te_eval['accuracy_pct']}%)"
    )

    # 5. 7,000-item curriculum inventory
    total_items = 0
    for cls in cc.ALL_CLASSES:
        p_te = len(cat.get_topics_for_class(cls, "Telugu"))
        p_en = len(cat.get_topics_for_class(cls, "English"))
        s_te = len(cc.get_stories_for_class(cls, "Telugu"))
        s_en = len(cc.get_stories_for_class(cls, "English"))
        r_te = len(cc.get_rhymes_for_class(cls, "Telugu"))
        r_en = len(cc.get_rhymes_for_class(cls, "English"))
        w_te = len(cc.get_spelling_words_for_class(cls, "Telugu"))
        w_en = len(cc.get_spelling_words_for_class(cls, "English"))
        assert (p_te, p_en, s_te, s_en, r_te, r_en, w_te, w_en) == (100, 100, 50, 50, 50, 50, 50, 50), f"Inventory mismatch in {cls}"
        total_items += p_te + p_en + s_te + s_en + r_te + r_en + w_te + w_en
    assert total_items == 7000
    print(f"[PASS] 5. Curriculum inventory exact: {total_items} items across 14 classes")

    # 6. Canonical Voicebox IDs preserved
    vp = voicebox_client.PERMANENT_VOICE_PROFILES
    assert vp["Manideep"] == "m7112026-b84e-4e89-a29d-manideepvoice01"
    assert vp["Hema"] == "h7112026-b84e-4e89-a29d-hemavoice01"
    assert vp["Sushma"] == "s8dz6e36-b84e-4e89-a29d-sushmavoice01"
    assert vp["Chirag"] == "c7112026-b84e-4e89-a29d-chiragvoice01"
    assert set(vcfg.VOICE_SECTION_MAPPINGS.keys()) == {"stories", "aksharamala_phonics", "music_rhymes", "reading_assessment"}
    print("[PASS] 6. All 4 canonical Voicebox profile IDs and section assignments verified intact")

    # 7. Deployment manifest & hygiene checks
    dc = open(os.path.join(REPO, "docker-compose.yml"), "r", encoding="utf-8").read()
    for mod in (
        "akshara_home_exact.py",
        "akshara_animated_scenes.py",
        "akshara_early_years_ui.py",
        "akshara_class_dashboard_ui.py",
        "helps.py",
    ):
        assert mod in dc, f"docker-compose.yml missing bind mount for {mod}"
    assert "127.0.0.1:8510:8501" in dc
    ds_sh = open(os.path.join(REPO, "deploy", "deploy_aksharamitra.sh"), "r", encoding="utf-8").read()
    assert "aksharamitra.shrtrinity.io" in ds_sh
    assert "aksharamitra.shrtrinity.com" not in ds_sh
    assert "data/auth_users.db" in ds_sh
    gi = open(os.path.join(REPO, ".gitignore"), "r", encoding="utf-8").read()
    di = open(os.path.join(REPO, ".dockerignore"), "r", encoding="utf-8").read()
    for pat in ("secrets.yaml", ".streamlit/secrets.toml", ".env"):
        assert pat in gi and pat in di, f"{pat} must be excluded in both .gitignore and .dockerignore"
    assert os.path.exists(os.path.join(REPO, ".env.example"))
    print("[PASS] 7. Deployment manifests, port 8510, .io domain, DB path, and secret exclusions verified")

    print("\nALL 7 MASTER RELEASE E2E VERIFICATION GROUPS PASSED!")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"[FAIL] {exc}")
        sys.exit(1)
    finally:
        cleanup()
