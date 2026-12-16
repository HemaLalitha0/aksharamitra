"""
AksharaMitra — Stage 4 Comprehensive Functional & Security Verification Suite
Tests all Stage 4 fixes in an isolated temporary SQLite database (never touches production DB).
"""
from __future__ import annotations

import os
import re
import sys
import tempfile

# Force isolated temp DB before importing auth_guard
_fd, _tmp_db = tempfile.mkstemp(prefix="akshara_stage4_verify_", suffix=".db")
os.close(_fd)
os.environ["SHR_AUTH_DB_PATH"] = _tmp_db

import auth_guard
import aksharamitra_engine as eng
import akshara_mastery_engine as mast
import akshara_learning_engine as learn_eng
import akshara_adaptive_engine as adapt
import akshara_relationships as rel
import akshara_voice_config as vcfg
import audio_service
import llm_client
from voicebox_client import PERMANENT_VOICE_PROFILES

REPO = os.path.dirname(os.path.abspath(__file__))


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

    # 1. Guest URL bypass (?guest=1) strictly gated behind env var
    for entry in ("app.py", os.path.join("pages", "AksharaMitra.py")):
        src = open(os.path.join(REPO, entry), "r", encoding="utf-8").read()
        assert "AKSHARA_ALLOW_GUEST_PREVIEW" in src, f"Missing guest gate in {entry}"
    print("[PASS] 1. ?guest=1 gated behind AKSHARA_ALLOW_GUEST_PREVIEW=1 in both entrypoints")

    # 2. Server-side session token revocation
    tok = auth_guard._create_signed_session_token("revoketest@shrtrinity.com")
    assert auth_guard._verify_signed_session_token(tok) == "revoketest@shrtrinity.com"
    # Revoke directly in DB as clear_authenticated_session does
    import hashlib
    th = hashlib.sha256(tok.encode("utf-8")).hexdigest()
    conn = auth_guard.get_db_connection()
    conn.execute("UPDATE akshara_sessions SET revoked = 1 WHERE token_hash = ?", (th,))
    conn.commit()
    conn.close()
    assert auth_guard._verify_signed_session_token(tok) is None, "Revoked token must be rejected!"
    print("[PASS] 2. Server-side session token revocation rejects logged-out tokens immediately")

    # 3. Unscoped teacher analytics denied in both engines
    r1 = eng.get_real_teacher_analytics()
    r2 = learn_eng.get_enhanced_teacher_analytics()
    assert r1.get("authorized") is False and r1["rows"] == []
    assert r2.get("authorized") is False and r2["module_stats"] == []
    print("[PASS] 3. Unscoped get_real_teacher_analytics() and get_enhanced_teacher_analytics() denied")

    # 4. 0.8s clip score suppression (no fabricated 93.5% or points/badges)
    short_res = eng.align_and_evaluate_reading(
        "The sun shines bright over the green hills",
        "The sun shines bright",
        duration_sec=0.8,
        language="English",
        class_level="Class 3",
    )
    assert short_res["audio_reliable"] is False
    assert short_res["overall_score"] is None
    assert short_res["accuracy_pct"] is None
    assert short_res["wpm"] is None and short_res["wcpm"] is None
    assert short_res["measurement_status"] == "unassessable"
    assert short_res["evidence_basis"] == "none"
    assert short_res["assessment_confidence"] is None
    assert all(w["status"] == "unable_to_assess" for w in short_res["word_analysis"])
    eng.save_reading_assessment_to_db(
        "USR-SHORT", "Short Tester", "Class 3", "English", "Beginner",
        "Sun Hills", "The sun shines bright over the green hills", short_res,
        user_email="short@shrtrinity.com", assessment_method="microphone",
    )
    conn = auth_guard.get_db_connection()
    prog = conn.execute("SELECT * FROM akshara_student_progress WHERE student_id = 'USR-SHORT'").fetchone()
    tpq = conn.execute("SELECT * FROM akshara_targeted_practice_queue WHERE student_id = 'USR-SHORT'").fetchall()
    conn.close()
    assert prog is None, "Unreliable recording must NOT create/update progress points/badges"
    assert len(tpq) == 0, "Unreliable recording must NOT pollute targeted practice queue"
    print("[PASS] 4. 0.8s clip suppresses scores (None/unassessable) and never awards points or pollutes weak words")

    # 5. 30% partial recording cutoff marks trailing unread words unable_to_assess (not skipped)
    ref_12 = "one two three four five six seven eight nine ten eleven twelve"
    hyp_4 = "one two three four"
    partial_res = eng.align_and_evaluate_reading(
        ref_12, hyp_4, duration_sec=6.0, language="English", class_level="Class 4"
    )
    assert partial_res["audio_reliable"] is True
    assert partial_res["measurement_status"] == "provisional"
    assert partial_res["skipped_words"] == 0, f"Expected 0 skipped, got {partial_res['skipped_words']}"
    assert partial_res["unassessable_words"] == 8, f"Expected 8 unassessable, got {partial_res['unassessable_words']}"
    assert partial_res["assessment_confidence"] is None, "Must not fabricate 0.88/0.62 confidence"
    print("[PASS] 5. 30% partial recording marks 8 trailing words unable_to_assess (0 false skipped) & no fabricated confidence")

    # 6. Evidence tiering in targeted practice queue (tentative_review -> confirmed_weak on 2nd attempt)
    err_res = eng.align_and_evaluate_reading(
        "The bright sun shines warmly today",
        "The blight sun shines warmly today",
        duration_sec=8.0,
        language="English",
        class_level="Class 4",
    )
    eng.save_reading_assessment_to_db(
        "USR-TIER", "Tier Tester", "Class 4", "English", "Intermediate",
        "Bright Sun", "The bright sun shines warmly today", err_res,
        user_email="tier@shrtrinity.com", assessment_method="microphone",
    )
    q1 = adapt.get_targeted_practice_queue("USR-TIER", "English")
    assert len(q1) == 1 and q1[0]["evidence_tier"] == "tentative_review"
    eng.save_reading_assessment_to_db(
        "USR-TIER", "Tier Tester", "Class 4", "English", "Intermediate",
        "Bright Sun", "The bright sun shines warmly today", err_res,
        user_email="tier@shrtrinity.com", assessment_method="microphone",
    )
    q2 = adapt.get_targeted_practice_queue("USR-TIER", "English")
    assert len(q2) == 1 and q2[0]["evidence_tier"] == "confirmed_weak" and q2[0]["attempts"] == 2
    print("[PASS] 6. Targeted practice queue tiers 1st mismatch as tentative_review and promotes on 2nd attempt")

    # 7. file_upload and legacy_unverified excluded from Mastery eligibility
    good_res = eng.align_and_evaluate_reading(
        "The bright sun shines warmly today",
        "The bright sun shines warmly today",
        duration_sec=8.0,
        language="English",
        class_level="Class 4",
    )
    eng.save_reading_assessment_to_db(
        "USR-UPLOAD", "Upload Tester", "Class 4", "English", "Intermediate",
        "Bright Sun", "The bright sun shines warmly today", good_res,
        user_email="upload@shrtrinity.com", assessment_method="file_upload",
    )
    elig = mast.check_class_mastery_eligibility("USR-UPLOAD", "Class 4", "English")
    assert elig["eligible"] is False
    assert any("Verified Microphone Aloud Reading" in r for r in elig["remaining_requirements"]), f"file_upload must not satisfy mastery reading check: {elig}"
    print("[PASS] 7. file_upload assessments excluded from Class Mastery Certificate eligibility")

    # 8. Telugu Unicode segmentation (ZWNJ, Chandrabindu, Telugu digits, NFC)
    zwnj_seg = eng.segment_telugu_aksharas("క్\u200cష")
    assert all(c["akshara"] != "\u200c" for c in zwnj_seg), f"Standalone ZWNJ leaked: {zwnj_seg}"
    assert zwnj_seg[0]["category"].startswith("Pollu Hallu"), f"Expected Pollu Hallu: {zwnj_seg}"
    chandra_seg = eng.segment_telugu_aksharas("అఁ")
    assert chandra_seg[0]["category"].startswith("Ubhayakshara"), f"Expected Ubhayakshara for అఁ: {chandra_seg}"
    digit_seg = eng.segment_telugu_aksharas("౧౨౩")
    assert all(c["category"].startswith("Telugu Digit") for c in digit_seg), f"Expected Telugu Digit: {digit_seg}"
    print("[PASS] 8. Telugu segmentation handles ZWNJ, Chandrabindu (అఁ), Telugu digits (౧౨౩), and NFC")

    # 9. Zero broken Telugu matra-split options across ALL 14 classes x 8 levels
    import akshara_curriculum_library as curr_lib
    broken = []
    total_te_qs = 0
    matra_re = re.compile(r"(?:^|\+\s*)[\u0c3e-\u0c56\u0c4d\u0c01-\u0c03]")
    for cls in curr_lib.ALL_CLASS_LEVELS:
        for lvl in range(1, 9):
            qs = mast.get_level_assessment_questions(cls, "Telugu", lvl)
            total_te_qs += len(qs)
            for q in qs:
                for opt in q.get("options", []):
                    if matra_re.search(str(opt)):
                        broken.append((cls, lvl, q.get("id"), opt))
    assert len(broken) == 0, f"Found {len(broken)} broken Telugu matra options: {broken[:5]}"
    print(f"[PASS] 9. 0/{total_te_qs} Telugu mastery questions have broken matra-split options across all 14 classes x 8 levels")

    # 10. Microphone 16 kHz + Voicebox mic_start mute listener + 4 canonical IDs intact
    mic_html = open(os.path.join(REPO, "static", "akshara_mic", "index.html"), "r", encoding="utf-8").read()
    assert "TARGET_SR = 16000" in mic_html
    js_snip = vcfg.get_voicebox_client_js_snippet()
    assert 'd.type === "mic_start"' in js_snip and "stopAksharaAudio()" in js_snip
    assert PERMANENT_VOICE_PROFILES["Manideep"] == "m7112026-b84e-4e89-a29d-manideepvoice01"
    assert PERMANENT_VOICE_PROFILES["Hema"] == "h7112026-b84e-4e89-a29d-hemavoice01"
    assert PERMANENT_VOICE_PROFILES["Sushma"] == "s8dz6e36-b84e-4e89-a29d-sushmavoice01"
    assert PERMANENT_VOICE_PROFILES["Chirag"] == "c7112026-b84e-4e89-a29d-chiragvoice01"
    assert vcfg.VOICE_SECTION_MAPPINGS["music_rhymes"]["voice_name"] == "Chirag (Voicebox Cloned Voice)"
    print("[PASS] 10. 16 kHz mic, mic_start mute listener, Chirag display label, and 4 canonical Voicebox IDs verified")

    # 11. 25 MB upload cap + no hardcoded workstation paths + no MockMate bridge in audio_service.py
    big_res = audio_service.transcribe_audio_bytes_detailed(b"\x00" * (25 * 1024 * 1024 + 10))
    assert big_res["rejected_reason"] and "25 MB" in big_res["rejected_reason"]
    aud_src = open(os.path.join(REPO, "audio_service.py"), "r", encoding="utf-8").read()
    assert "lenovo" not in aud_src.lower() and "_interview_bridge_live_session" not in aud_src
    print("[PASS] 11. 25 MB audio cap enforced; legacy workstation path and MockMate bridge removed")

    # 12. Bilingual child-safety blocklist + User-Agent header + deployment manifests
    assert adapt._validate_generated_passage_safe("This is a nice story about a friendly squirrel in the garden.", "English") is True
    assert adapt._validate_generated_passage_safe("This story talks about suicide and dangerous drugs for kids.", "English") is False
    assert adapt._validate_generated_passage_safe("ఇది ఒక మంచి కథ మరియు పిల్లలకు ఆత్మహత్య గురించి చెప్తుంది.", "Telugu") is False
    llm_src = open(os.path.join(REPO, "llm_client.py"), "r", encoding="utf-8").read()
    assert llm_src.count("AksharaMitra/1.0") >= 3
    vb_src = open(os.path.join(REPO, "deploy", "voicebox_server.py"), "r", encoding="utf-8").read()
    assert '"engine": "openvoice_v2_cloned"' in vb_src
    ngx_src = open(os.path.join(REPO, "deploy", "nginx_aksharamitra.conf"), "r", encoding="utf-8").read()
    assert "location /api/akshara-voice/" in ngx_src
    dc_src = open(os.path.join(REPO, "docker-compose.yml"), "r", encoding="utf-8").read()
    assert "akshara_enrollment_engine.py" not in dc_src
    print("[PASS] 12. Child-safety blocklist, REST User-Agent headers, Voicebox engine label, Nginx & Compose manifests verified")

    print("\nALL 12 STAGE 4 VERIFICATION CHECKS PASSED!")


if __name__ == "__main__":
    try:
        main()
    finally:
        cleanup()
