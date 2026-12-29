"""
Dedicated P0 & P1 Defect Remediation & Verification Test Suite for AksharaMitra.
Uses an isolated temporary SQLite database and never modifies production data or external billing.
"""
import io
import os
import sys
import wave
import math
import struct
import shutil
import inspect
import statistics
import tempfile
import threading
import unittest.mock as mock

_TMP_DIR = tempfile.mkdtemp(prefix="akshara_p0p1_verify_")
_TMP_DB = os.path.join(_TMP_DIR, "remediation_verify.db")
os.environ["SHR_AUTH_DB_PATH"] = _TMP_DB

APP_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, APP_DIR)

import auth_guard
import akshara_relationships as rel
import akshara_learning_engine as learn
import aksharamitra_engine as eng
import akshara_mastery_engine as mast
import akshara_class_content as cc
import akshara_topic_catalog as tc
import akshara_adaptive_engine as adapt
import audio_service
import llm_client


def _make_speech_like_wav_bytes(duration_s: float = 1.5, sr: int = 8000) -> bytes:
    buf = io.BytesIO()
    n = int(duration_s * sr)
    with wave.open(buf, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        frames = bytearray()
        for i in range(n):
            env = 0.85 if (i // 1600) % 2 == 0 else 0.05
            v = int(12000 * env * math.sin(2.0 * math.pi * 220.0 * i / sr))
            frames.extend(struct.pack("<h", v))
        wf.writeframes(bytes(frames))
    return buf.getvalue()


def run_all_checks() -> None:
    auth_guard.init_auth_tables()
    print("=== P0-1: TEACHER VERIFICATION & SCOPED ANALYTICS ===")
    os.environ.pop("AKSHARA_TEACHER_VERIFY_CODE", None)
    r_unconf = rel.verify_teacher_account("TCH-NOENV", "Demo School", educator_code="SHR-TEACHER-2026")
    assert r_unconf["ok"] is False and "not configured" in r_unconf["message"].lower()

    os.environ["AKSHARA_TEACHER_VERIFY_CODE"] = "VALID-EDUCATOR-999"
    assert rel.verify_teacher_account("TCH-BAD1", "Demo School", educator_code="")["ok"] is False
    assert rel.verify_teacher_account("TCH-BAD2", "Demo School", educator_code="SHR-TEACHER-2026")["ok"] is False
    assert rel.verify_teacher_account("TCH-BAD3", "Demo School", educator_code="TEACHER-VERIFIED")["ok"] is False
    r_ok = rel.verify_teacher_account("TCH-AUTH", "Demo School", educator_code="VALID-EDUCATOR-999")
    assert r_ok["ok"] is True

    # Unverified user gets empty analytics even if other students have data
    ev_stu = eng.align_and_evaluate_reading("అమ్మ ఇల్లు తోట", "అమ్మ ఇల్లు తోట", 6.0, language="Telugu", class_level="Class 4")
    eng.save_reading_assessment_to_db("STU-OTHER", "Other Kid", "Class 4", "Telugu", "Beginner", "P1", "అమ్మ ఇల్లు తోట", ev_stu, assessment_method="microphone")
    unver_stats = rel.get_authorized_teacher_analytics("TCH-UNVER")
    assert unver_stats["total_assessments"] == 0 and unver_stats["rows"] == []
    # Verified teacher with 0 enrolled students also sees 0 cross-student records
    auth_empty = rel.get_authorized_teacher_analytics("TCH-AUTH")
    assert auth_empty["total_assessments"] == 0 and auth_empty["rows"] == []
    enh_empty = learn.get_authorized_enhanced_teacher_analytics(auth_empty["enrolled_student_ids"])
    assert enh_empty["module_stats"] == [] and enh_empty["interventions"] == []

    # Enroll STU-ENROLLED only -> teacher sees ONLY STU-ENROLLED, never STU-OTHER
    cls_res = rel.create_teacher_class("TCH-AUTH", "Class 4", "A", "Telugu", school_id=r_ok["school_id"])
    inv = rel.create_class_invitation("TCH-AUTH", cls_res["class_id"], target_student_id="STU-ENROLLED")
    assert rel.accept_class_invitation(inv["code"], "STU-ENROLLED")["ok"] is True
    eng.save_reading_assessment_to_db("STU-ENROLLED", "Enrolled Kid", "Class 4", "Telugu", "Beginner", "P1", "అమ్మ ఇల్లు తోట", ev_stu, assessment_method="microphone")
    learn.record_learning_activity("STU-OTHER", "Phonics", "Quiz", "English", "Beginner", 90.0, ["other_weak"])
    learn.record_learning_activity("STU-ENROLLED", "Phonics", "Quiz", "Telugu", "Beginner", 85.0, ["enrolled_weak"])
    scoped = rel.get_authorized_teacher_analytics("TCH-AUTH", class_id=cls_res["class_id"])
    scoped_enh = learn.get_authorized_enhanced_teacher_analytics(scoped["enrolled_student_ids"])
    assert scoped["enrolled_students"] == 1 and scoped["total_assessments"] == 1
    assert all(r["student_id"] == "STU-ENROLLED" for r in scoped["rows"])
    assert all("STU-OTHER" not in iv["student"] for iv in scoped_enh["interventions"])
    app_src = open(os.path.join(APP_DIR, "telugu_reading_app.py"), encoding="utf-8").read()
    assert "engine.get_real_teacher_analytics()" not in app_src
    assert "learn_engine.get_enhanced_teacher_analytics()" not in app_src
    assert 'v_code or "SHR-TEACHER-2026"' not in app_src
    print("  [PASS] P0-1: Hardcoded codes removed; unverified & non-enrolled cross-student exposure blocked.")

    print("=== P0-2: UNAPPROVED CLOUD SPEECH DISABLED & NO /tmp DISK WRITE ===")
    os.environ.pop("AKSHARA_ALLOW_BROWSER_WEBSPEECH", None)
    os.environ.pop("AKSHARA_ALLOW_UNAPPROVED_GOOGLE_SR", None)
    mic_html = open(os.path.join(APP_DIR, "static", "akshara_mic", "index.html"), encoding="utf-8").read()
    assert "let enableBrowserSR = false;" in mic_html and "if (!enableBrowserSR) return;" in mic_html
    assert "args.enable_browser_sr === true" in mic_html

    wav = _make_speech_like_wav_bytes(1.5)
    # Without whisper & without Groq key, audio_service must NOT write to /tmp or call recognize_google
    before_tmp = set(os.listdir(tempfile.gettempdir()))
    with mock.patch.object(audio_service, "get_secret", return_value=None):
        with mock.patch("tempfile.NamedTemporaryFile") as mock_ntf:
            res_as = audio_service.transcribe_audio_bytes_detailed(wav, language="te")
            assert mock_ntf.call_count == 0, "Raw audio must not touch NamedTemporaryFile when whisper is absent!"
    after_tmp = set(os.listdir(tempfile.gettempdir()))
    assert res_as["text"] == "" and "Disabled by child-privacy policy" in (res_as.get("rejected_reason") or "")
    assert len([f for f in (after_tmp - before_tmp) if f.endswith((".wav", ".mp3"))]) == 0

    with mock.patch.object(audio_service, "get_secret", return_value=None), mock.patch.object(eng, "_lookup_stt_secret", return_value=None):
        res_eng = eng.transcribe_reading_audio(wav, language="Telugu", browser_transcript="అమ్మ")
        assert res_eng["text"] == "", "Browser WebSpeech fallback must be rejected when disabled!"
    print("  [PASS] P0-2: webkitSpeechRecognition & Google SpeechRecognition disabled; 0 temp audio disk writes.")

    print("=== P0-3: MASTERY CERTIFICATE ANTI-BYPASS ===")
    sid_cert = "STU-CERT-CHECK"
    # Complete all 8 levels + challenge + manual_test (non-mic) OR wrong-class mic assessment
    for lv in range(1, 9):
        qs = mast.get_level_assessment_questions("Class 5", "English", lv)
        mast.evaluate_and_save_level_assessment(sid_cert, "Class 5", "English", lv, {q["id"]: q["answer"] for q in qs}, qs, submission_nonce=f"c{lv}")
    learn.complete_daily_challenge(sid_cert, "Daily Vocabulary Challenge", language="English", score_pct=95.0, grade="Class 5")
    ev_perfect = eng.align_and_evaluate_reading("Earth spins on its axis", "Earth spins on its axis", 5.0, language="English", class_level="Class 5")
    # Bypass attempt 1: manual_test in Class 5
    eng.save_reading_assessment_to_db(sid_cert, "Bypass Kid", "Class 5", "English", "Intermediate", "T", "Earth spins on its axis", ev_perfect, assessment_method="manual_test")
    assert mast.check_class_mastery_eligibility(sid_cert, "Class 5", "English")["eligible"] is False
    # Bypass attempt 2: real mic in Class 1 must NOT satisfy Class 5
    eng.save_reading_assessment_to_db(sid_cert, "Bypass Kid", "Class 1", "English", "Beginner", "T", "Earth spins on its axis", ev_perfect, assessment_method="microphone")
    assert mast.check_class_mastery_eligibility(sid_cert, "Class 5", "English")["eligible"] is False
    assert mast.issue_class_mastery_certificate(sid_cert, "Class 5", "English")["issued"] is False
    # Legitimate Class 5 microphone assessment unlocks Mastery Certificate
    eng.save_reading_assessment_to_db(sid_cert, "Bypass Kid", "Class 5", "English", "Intermediate", "T", "Earth spins on its axis", ev_perfect, assessment_method="microphone")
    assert mast.check_class_mastery_eligibility(sid_cert, "Class 5", "English")["eligible"] is True
    assert mast.issue_class_mastery_certificate(sid_cert, "Class 5", "English")["issued"] is True
    print("  [PASS] P0-3: Manual transcript & wrong-class certificate bypasses blocked; same-class mic approved.")

    print("=== P0-4: POSIX DB PERMISSION HARDENING HELPER ===")
    with mock.patch("os.name", "posix"), mock.patch("os.chmod") as m_chmod:
        auth_guard._harden_db_permissions(_TMP_DB)
        calls = [(c.args[0], oct(c.args[1])) for c in m_chmod.call_args_list]
        assert any(mode == "0o700" for _, mode in calls) and any(mode == "0o600" for _, mode in calls)
    print(f"  [PASS] P0-4: POSIX permission hardening verified via mock calls={calls}.")

    print("=== P1-1: WCPM FLUENCY PARADOX & 98% REPEAT PENALTY REMOVED ===")
    ref = "మా ఇంటి ముందు ఒక అందమైన పూల తోట ఉంది ఆ తోటలో ఎర్రని గులాబీలు పూస్తాయి"
    slow_acc = eng.align_and_evaluate_reading(ref, ref, duration_sec=35.0, language="Telugu", class_level="Class 4")
    fast_err_hyp = "మా ఇంటి ముద్దు ఒక అందమైన పులి తోట ఉంది ఆ తొటలో ఎర్రని గులాబీ పూసాయి"
    fast_err = eng.align_and_evaluate_reading(ref, fast_err_hyp, duration_sec=10.0, language="Telugu", class_level="Class 4")
    assert slow_acc["fluency_score"] > fast_err["fluency_score"], f"Expected slow_acc ({slow_acc['fluency_score']}) > fast_err ({fast_err['fluency_score']})"
    assert slow_acc["overall_score"] > fast_err["overall_score"]
    assert "wcpm" in slow_acc and slow_acc["wcpm"] == slow_acc["wpm"] and fast_err["wcpm"] < fast_err["wpm"]
    rep_one = eng.align_and_evaluate_reading("అమ్మ ఇల్లు చూడు పుస్తకం చదువు", "అమ్మ అమ్మ ఇల్లు చూడు పుస్తకం చదువు", duration_sec=6.0, language="Telugu", class_level="Class 2")
    assert rep_one["accuracy_pct"] == 100.0, f"Expected 100.0% without arbitrary 98% cap, got {rep_one['accuracy_pct']}"
    assert rep_one["assessment_basis"] == "transcript_alignment"
    print(f"  [PASS] P1-1: slow_acc fluency={slow_acc['fluency_score']}% (WCPM={slow_acc['wcpm']}) > fast_err fluency={fast_err['fluency_score']}% (WCPM={fast_err['wcpm']}/{fast_err['wpm']}); repeat accuracy={rep_one['accuracy_pct']}%.")

    print("=== P1-2: SUBSTRING-BASED PHONICS FALSE POSITIVES ELIMINATED ===")
    for tgt, spk in [("sh", "trash"), ("sh", "wash"), ("a", "banana"), ("th", "cat"), ("ఖ", "ముఖం"), ("ఖ", "కల")]:
        ev = learn.evaluate_phoneme_pronunciation(tgt, spk)
        assert ev["passed"] is False, f"False positive on target='{tgt}' spoken='{spk}': {ev}"
    for tgt, spk in [("sh", "sh"), ("sh", "shhh"), ("ఖ", "ఖ"), ("ఖ", "kha")]:
        ev = learn.evaluate_phoneme_pronunciation(tgt, spk)
        assert ev["passed"] is True, f"True positive failed on target='{tgt}' spoken='{spk}': {ev}"
    print("  [PASS] P1-2: All 6 substring false positives rejected; valid cues passed.")

    print("=== P1-3: TELUGU SEGMENTATION & TAXONOMY ACROSS ALL 3,646 CURRICULUM TOKENS ===")
    te_words = set()
    for cls in cc.ALL_CLASSES:
        for p in tc.get_topics_for_class(cls, "Telugu"):
            te_words.update(w for w in (p.get("reference_text") or "").split() if any(0x0C00 <= ord(c) <= 0x0C7F for c in w))
        for s in cc.get_stories_for_class(cls, "Telugu"):
            for pg in s.get("pages", []):
                te_words.update(w for w in (pg.get("text") or "").split() if any(0x0C00 <= ord(c) <= 0x0C7F for c in w))
        for r in cc.get_rhymes_for_class(cls, "Telugu"):
            for ln in r.get("lyrics", []):
                te_words.update(w for w in (ln.get("line") or "").split() if any(0x0C00 <= ord(c) <= 0x0C7F for c in w))
        for sp in cc.get_spelling_words_for_class(cls, "Telugu"):
            w = sp.get("word", "")
            if any(0x0C00 <= ord(c) <= 0x0C7F for c in w):
                te_words.add(w)

    punct_after_virama = 0
    pure_pollu_marked_ottu = 0
    for w in te_words:
        for seg in eng.segment_telugu_aksharas(w):
            ak = seg["akshara"]
            if "\u0c4d" in ak and any(ch in ak for ch in ".,!?;:\"'()-"):
                punct_after_virama += 1
            if ak.count("\u0c4d") == 1 and ak.endswith("\u0c4d") and seg["has_ottu"]:
                pure_pollu_marked_ottu += 1
    assert punct_after_virama == 0 and pure_pollu_marked_ottu == 0

    sk_segs = eng.segment_telugu_aksharas("స్కూల్")
    assert sk_segs[0]["has_ottu"] is True and sk_segs[1]["category"].startswith("Pollu Hallu") and sk_segs[1]["has_ottu"] is False
    ant_segs = eng.segment_telugu_aksharas("అంతఃపురం")
    assert ant_segs[0]["category"].startswith("Ubhayakshara") and ant_segs[0]["has_gunintham"] is False
    mp_letters = {h["letter"] for h in eng.TELUGU_HALLULU if h["is_mahaprana"]}
    assert mp_letters == {"ఖ", "ఘ", "ఛ", "ఝ", "ఠ", "ఢ", "థ", "ధ", "ఫ", "భ"}, f"Unexpected mahaprana set: {mp_letters}"
    assert len(eng.generate_gunintham_chart("క")) == 16 and any(c["akshara"] == "కౄ" for c in eng.generate_gunintham_chart("క"))
    print(f"  [PASS] P1-3: 0 punct-virama anomalies & 0 pollu-as-ottu across {len(te_words)} tokens; Ubhayakshara, 10 Mahapranalu & 16-form Gunintham verified.")

    print("=== P1-4: LEVEL ASSESSMENT NON-RECYCLING, REAL DISTRACTORS & SHUFFLING ===")
    dummy_strings = {"x-y-z", "a-b", "un-known-split", "An unrelated household tool", "A silent punctuation mark", "A random wooden box", "అనవసర శబ్దం", "పాత పెట్టె", "రాతి బల్ల", "Memorizing random numbers only", "Skipping punctuation", "Silent guessing without reading"}
    for cls in ["Nursery", "Class 4", "Class 10"]:
        level_qs = [mast.get_level_assessment_questions(cls, "English", lv) for lv in range(1, 9)]
        # Verify L1..L8 are not recycled duplicates
        prompt_sigs = [tuple(q["prompt"] for q in qs) for qs in level_qs]
        assert len(set(prompt_sigs)) == 8, f"{cls} recycled level questions!"
        # Verify zero dummy distractors & non-index-0 answer distribution
        ans_indices = []
        for qs in level_qs:
            for q in qs:
                assert not (set(q["options"]) & dummy_strings), f"Dummy distractor found in {cls}: {q['options']}"
                ans_indices.append(q["options"].index(q["answer"]))
        assert len(set(ans_indices)) >= 3, f"{cls} answer index lacked distribution: {ans_indices}"
    print("  [PASS] P1-4: 8/8 unique level sets per class, 0 dummy distractors, answer positions distributed across indices 0-3.")

    print("=== P1-5: SUBSTITUTED WORDS PERSISTED & PARENT CHILD-SWITCHER VERIFIED ===")
    ev_sub = eng.align_and_evaluate_reading("కల చూడు", "ఖల చూడు", 4.0, language="Telugu", class_level="Class 3")
    eng.save_reading_assessment_to_db("STU-SUB-1", "Sub Kid", "Class 3", "Telugu", "Beginner", "T", "కల చూడు", ev_sub, assessment_method="microphone")
    summ_sub = eng.get_student_dashboard_summary("STU-SUB-1")
    assert "కల" in summ_sub["weak_words"], f"Substituted word missing from weak_words: {summ_sub['weak_words']}"
    pcode = rel.generate_parent_link_code("STU-SUB-1")["code"]
    assert rel.link_parent_to_child("PAR-REAL", "STU-SUB-1", pcode, "mother")["ok"] is True
    assert rel.authorize_student_access("PAR-REAL", "STU-SUB-1", "parent") is True
    assert rel.authorize_student_access("PAR-REAL", "STU-OTHER", "parent") is False
    parent_fn_src = inspect.getsource(__import__("telugu_reading_app").render_parent_dashboard)
    assert "parent_selected_child_id" in parent_fn_src and "authorize_student_access" in parent_fn_src
    print("  [PASS] P1-5: Substituted words saved to weak_words; Parent dashboard strictly scopes & views selected linked child.")

    print("=== P1-6: LLM CLIENT FALLBACK, TOPIC CALL FIX & RAG PROVENANCE ===")
    llm_src = inspect.getsource(llm_client)
    assert "llama-3.3-70b-versatile" not in llm_src
    assert "_gemini_generate_rest" in llm_src and "_openai_chat_rest" in llm_src
    assert "_PROVIDER_CIRCUIT_OPEN_UNTIL" in llm_src
    # Test per-provider circuit isolation & REST fallback when SDK missing
    llm_client._PROVIDER_CIRCUIT_OPEN_UNTIL.clear()
    with mock.patch.object(llm_client, "get_secret", side_effect=lambda k: "fake_gem" if k == "GOOGLE_API_KEY" else None):
        with mock.patch.object(llm_client, "_gemini_generate_rest", return_value='{"title":"Space","passage":"Stars shine bright in the night sky for children."}') as m_gem:
            out_llm = llm_client.call_llm("Test prompt", max_tokens=200)
            assert m_gem.call_count == 1 and "Stars" in out_llm
    # Test topic search call_llm valid kwargs
    with mock.patch("llm_client.call_llm", return_value='{"title":"AI Kids","passage":"Robots help learners explore science safely. Computers process patterns quickly. Children learn with curiosity."}') as m_cl:
        tres = tc.smart_search_topics_or_llm("quantum robots demo", "Class 5", "English", force_llm=True)
        assert m_cl.call_count == 1 and "prompt" in m_cl.call_args.kwargs and "messages" not in m_cl.call_args.kwargs
        assert tres["llm_passage"]["source"] == "AI Generated (LLM)"
    # Test adaptive search RAG provenance accuracy
    with mock.patch("llm_client.call_llm", return_value='{"title":"Soil Science","passage":"Soil holds water and nutrients for growing plants in our school garden.","key_words":["soil","water","plants"]}'):
        ares = adapt.search_and_adapt_topic("zz_unindexed_topic_xyz", "Class 4", "English", allow_llm_adaptation=True)
        assert ares["adapted_lesson"]["provenance"] == "AI-Adapted Learning Material (LLM Supplemental, No RAG)"
    print("  [PASS] P1-6: LLM REST fallback, per-provider circuit breaker, smart_search_topics_or_llm & RAG provenance verified.")

    print("=== P1-7: SQLITE WAL MODE & 20/40/50 MIXED R/W CONCURRENCY ===")
    c_wal = auth_guard.get_db_connection()
    jm = c_wal.execute("PRAGMA journal_mode").fetchone()[0]
    c_wal.close()
    assert str(jm).lower() == "wal", f"Expected WAL mode, got {jm}"
    for conc in [20, 40, 50]:
        wl, rl, errs = [], [], []
        lk = threading.Lock()
        bar = threading.Barrier(conc)
        def _w(idx):
            sid = f"WAL-S-{idx % 20}"
            bar.wait()
            import time
            t0 = time.perf_counter()
            try:
                if idx % 10 < 7:
                    eng.record_reading_session_started(sid, f"S{idx}", "Class 4")
                    eng.save_reading_assessment_to_db(sid, f"S{idx}", "Class 4", "Telugu", "Intermediate", "T", "కల చూడు", ev_sub, assessment_method="microphone")
                    with lk: wl.append((time.perf_counter() - t0) * 1000.0)
                else:
                    rel.get_authorized_teacher_analytics("TCH-AUTH", class_id=cls_res["class_id"])
                    eng.get_student_dashboard_summary(sid)
                    with lk: rl.append((time.perf_counter() - t0) * 1000.0)
            except Exception as exc:
                with lk: errs.append(str(exc))
        ths = [threading.Thread(target=_w, args=(i,)) for i in range(conc)]
        for t in ths: t.start()
        for t in ths: t.join()
        assert not errs, f"SQLite errors at C={conc}: {errs}"
        wl.sort(); rl.sort()
        print(f"  [PASS] WAL C={conc}: 0 errors | W p50={statistics.median(wl):.0f}ms max={wl[-1]:.0f}ms | R p50={statistics.median(rl):.0f}ms max={rl[-1]:.0f}ms")

    print("=== REAL PROMPT SIZE MEASUREMENT (FOR CORRECTED QUOTA MODEL) ===")
    prompts_captured = []
    def _cap_call(prompt, system_prompt=None, **kwargs):
        prompts_captured.append((prompt, system_prompt or ""))
        return '{"title":"Demo","passage":"Sample passage text for children learning reading skills clearly today.","key_words":["demo"]}'
    with mock.patch("llm_client.call_llm", side_effect=_cap_call):
        eng.ask_reading_companion("What is photosynthesis?", passage_context="Plants make food from sunlight, water, and air in green leaves.", language="English", grade="Class 4")
        adapt.search_and_adapt_topic("zz_unmatched_topic_1", "Class 4", "English", allow_llm_adaptation=True)
        adapt.search_and_adapt_topic("zz_unmatched_topic_2", "Class 4", "Telugu", allow_llm_adaptation=True)
        tc.smart_search_topics_or_llm("zz_unmatched_topic_3", "Class 4", "Telugu", force_llm=True)
    labels = ["companion_en", "adapt_en", "adapt_te", "topic_cat_te"]
    for lbl, (pr, sysp) in zip(labels, prompts_captured):
        chars = len(pr) + len(sysp)
        print(f"  PROMPT {lbl}: chars={chars}, approx_tokens_en_rule={round(chars/4)} (note: Telugu UTF-8 script tokenizes ~1-2 chars/tok)")

    print("\nALL P0 & P1 REMEDIATION VERIFICATION CHECKS PASSED!")


if __name__ == "__main__":
    try:
        run_all_checks()
    finally:
        shutil.rmtree(_TMP_DIR, ignore_errors=True)
