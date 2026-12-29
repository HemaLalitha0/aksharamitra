import os
import sys
import uuid
import unittest

APP_DIR = os.path.dirname(os.path.abspath(__file__))
if APP_DIR not in sys.path:
    sys.path.insert(0, APP_DIR)

import aksharamitra_engine as engine
import akshara_class_content as cc
import akshara_learning_engine as learn_engine
import akshara_voice_config as voice_cfg
import auth_guard


class TestFeature1TeluguAksharamala(unittest.TestCase):
    def test_school_primer_52_inventory(self):
        self.assertEqual(len(engine.TELUGU_ACHULU), 16)
        self.assertEqual(len(engine.TELUGU_HALLULU), 36)
        self.assertEqual(len(engine.TELUGU_ACHULU) + len(engine.TELUGU_HALLULU), 52)

        pure_vowels = [a for a in engine.TELUGU_ACHULU if a.get("category") == "pure_vowel"]
        markers = [a for a in engine.TELUGU_ACHULU if a.get("category") == "ubhayakshara_marker"]
        self.assertEqual(len(pure_vowels), 14)
        self.assertEqual(len(markers), 2)

        atomic_cons = [h for h in engine.TELUGU_HALLULU if h.get("category") == "atomic_consonant"]
        conjuncts = [h for h in engine.TELUGU_HALLULU if h.get("category") == "conjunct"]
        self.assertEqual(len(atomic_cons), 35)
        self.assertEqual(len(conjuncts), 1)
        self.assertEqual(conjuncts[0]["letter"], "క్ష")

        meta = engine.TELUGU_PRIMER_CHART_META
        self.assertEqual(
            meta["pure_vowels"]
            + meta["ubhayakshara_vowel_row_markers"]
            + meta["atomic_consonants"]
            + meta["conjuncts_in_chart"],
            52,
        )

    def test_classical_56_inventory_and_guninthalu_16(self):
        cl = engine.TELUGU_CLASSICAL_INVENTORY
        self.assertEqual(cl["vowels_count"], 16)
        self.assertEqual(cl["consonants_count"], 37)
        self.assertEqual(cl["ubhayaksharalu_count"], 3)
        self.assertEqual(cl["vowels_count"] + cl["consonants_count"] + cl["ubhayaksharalu_count"], 56)
        self.assertEqual(len(engine.TELUGU_GUNINTHALU_SIGNS), 16)
        self.assertEqual(len(engine.generate_gunintham_chart("క")), 16)

    def test_14_class_progression_and_ages(self):
        self.assertEqual(len(cc.ALL_CLASSES), 14)
        ukg_profile = cc.get_class_profile("UKG")
        self.assertEqual(ukg_profile["age"], "5 – 6 Years")

        pre_cfg = cc.get_letters_config_for_class("Pre-Primary")
        self.assertEqual(pre_cfg["achulu_slice"], (0, 6))
        self.assertEqual(pre_cfg["hallulu_slice"], (0, 0))
        self.assertFalse(pre_cfg["show_classical_ref"])

        for cls in ("Pre-Primary", "Nursery", "LKG", "UKG", "Class 1", "Class 2", "Class 3", "Class 4"):
            cfg = cc.get_letters_config_for_class(cls)
            self.assertFalse(cfg["show_classical_ref"], f"{cls} should not show classical ref")

        for cls in ("Class 5", "Class 6", "Class 7", "Class 8", "Class 9", "Class 10"):
            cfg = cc.get_letters_config_for_class(cls)
            self.assertTrue(cfg["show_classical_ref"], f"{cls} should enable optional classical ref")

    def test_voicebox_sushma_preserved(self):
        profile = voice_cfg.get_section_voice_config("aksharamala_phonics")
        self.assertEqual(profile["voice_name"], "Sushma")
        self.assertEqual(profile["voice_id"], "s8dz6e36-b84e-4e89-a29d-sushmavoice01")

    def test_pronunciation_coach_gampa_vs_ghanta_and_drills(self):
        gampa = engine.analyze_telugu_word_pronunciation("గంప")
        ghanta = engine.analyze_telugu_word_pronunciation("గంట")
        self.assertTrue(any("మ్" in n for n in gampa["sunna_notes"]))
        self.assertTrue(any("ణ్" in n for n in ghanta["sunna_notes"]))
        self.assertEqual(len(engine.TELUGU_PRONUNCIATION_DRILLS), 3)
        for lvl, rows in engine.TELUGU_PRONUNCIATION_DRILLS.items():
            self.assertGreaterEqual(len(rows), 5, f"{lvl} should have >= 5 drills")

    def test_mastery_two_attempts_weak_letters_and_preservation(self):
        auth_guard.init_auth_tables()
        conn = auth_guard.get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) FROM akshara_learning_activities")
        before_total = cur.fetchone()[0]
        conn.close()

        test_sid = f"test_f1_{uuid.uuid4().hex[:10]}"
        try:
            # Attempt 1: 60% with weak letters శ, ష
            learn_engine.record_learning_activity(
                student_id=test_sid,
                module_name="Aksharamala",
                activity_type="Telugu Akshara Listening Quiz",
                language="Telugu",
                difficulty="Class 4",
                score_pct=60.0,
                weak_items=["శ", "ష"],
                details={"correct_items": ["అ", "క", "ల"]},
            )
            st1 = learn_engine.get_telugu_akshara_mastery_status(test_sid)
            self.assertEqual(st1["total_attempts"], 1)
            self.assertEqual(st1["passing_attempts"], 0)
            self.assertFalse(st1["confirmed_proficiency"])
            self.assertEqual(set(st1["active_weak_letters"]), {"శ", "ష"})

            # Attempt 2 (New session): 80% passing, clears శ once (still needs 2 clears), repeats mistake on ష
            learn_engine.record_learning_activity(
                student_id=test_sid,
                module_name="Aksharamala",
                activity_type="Telugu Akshara Listening Quiz",
                language="Telugu",
                difficulty="Class 4",
                score_pct=80.0,
                weak_items=["ష"],
                details={"correct_items": ["శ", "అ", "క", "ల"]},
            )
            st2 = learn_engine.get_telugu_akshara_mastery_status(test_sid)
            self.assertEqual(st2["passing_attempts"], 1)
            self.assertFalse(st2["confirmed_proficiency"])  # 1 passing attempt is NOT confirmed!
            self.assertIn("శ", st2["active_weak_letters"])
            self.assertIn("ష", st2["active_weak_letters"])

            # Attempt 3: Retry clears both శ and ష (1st clear for ష, 2nd for శ)
            learn_engine.record_learning_activity(
                student_id=test_sid,
                module_name="Aksharamala",
                activity_type="Telugu Akshara Weak-Letter Retry",
                language="Telugu",
                difficulty="Class 4",
                score_pct=100.0,
                weak_items=[],
                details={"correct_items": ["శ", "ష", "అ", "క", "ల"]},
            )
            st3 = learn_engine.get_telugu_akshara_mastery_status(test_sid)
            self.assertEqual(st3["passing_attempts"], 2)
            self.assertTrue(st3["confirmed_proficiency"])
            self.assertNotIn("శ", st3["active_weak_letters"])
            self.assertIn("ష", st3["active_weak_letters"])

            # Attempt 4: 2nd clear for ష
            learn_engine.record_learning_activity(
                student_id=test_sid,
                module_name="Aksharamala",
                activity_type="Telugu Akshara Weak-Letter Retry",
                language="Telugu",
                difficulty="Class 4",
                score_pct=100.0,
                weak_items=[],
                details={"correct_items": ["ష"]},
            )
            st4 = learn_engine.get_telugu_akshara_mastery_status(test_sid)
            self.assertEqual(st4["active_weak_letters"], [])
            self.assertEqual(len(st4["retry_history"]), 4)
        finally:
            conn = auth_guard.get_db_connection()
            cur = conn.cursor()
            cur.execute("DELETE FROM akshara_learning_activities WHERE student_id = ?", (test_sid,))
            cur.execute("DELETE FROM akshara_learning_goals WHERE student_id = ?", (test_sid,))
            cur.execute("DELETE FROM akshara_student_progress WHERE student_id = ?", (test_sid,))
            conn.commit()
            cur.execute("SELECT COUNT(*) FROM akshara_learning_activities")
            after_total = cur.fetchone()[0]
            conn.close()
            self.assertEqual(before_total, after_total)


if __name__ == "__main__":
    unittest.main(verbosity=2)
