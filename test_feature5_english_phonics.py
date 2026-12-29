import os
import sys
import uuid
import unittest

APP_DIR = os.path.dirname(os.path.abspath(__file__))
if APP_DIR not in sys.path:
    sys.path.insert(0, APP_DIR)

import aksharamitra_engine as engine
import akshara_curriculum_data as curr_data
import akshara_learning_engine as learn_engine
import auth_guard


class TestFeature5EnglishPhonics(unittest.TestCase):
    def test_english_alphabet_26_and_phonics_categories(self):
        self.assertEqual(len(curr_data.ENGLISH_ALPHABET), 26)
        cats = engine.ENGLISH_PHONICS_CATEGORIES
        self.assertIn("Short & Long Vowels", cats)
        self.assertIn("Consonant Digraphs & Blends", cats)
        self.assertIn("Multi-Syllable Academic Words", cats)
        self.assertIn("Magic-E & Vowel Teams", cats)
        self.assertGreaterEqual(len(cats["Multi-Syllable Academic Words"]), 4)

    def test_english_word_decoder(self):
        dec = engine.decode_english_word_phonics("environment")
        self.assertEqual(dec["word"], "environment")
        self.assertGreaterEqual(dec["syllable_count"], 3)
        dec2 = engine.decode_english_word_phonics("shine")
        self.assertIn("sh", dec2["digraphs"])

    def test_english_phonics_two_attempt_confirmed_proficiency(self):
        auth_guard.init_auth_tables()
        test_sid = f"test_f5_{uuid.uuid4().hex[:10]}"
        try:
            learn_engine.record_learning_activity(
                student_id=test_sid,
                module_name="Aksharamala",
                activity_type="English Alphabet Practice",
                language="English",
                difficulty="Beginner",
                score_pct=40.0,
                weak_items=["Q"],
                details={"correct_items": []},
            )
            st1 = learn_engine.get_english_phonics_mastery_status(test_sid)
            self.assertFalse(st1["confirmed_proficiency"])
            self.assertEqual(st1["active_weak_items"], ["Q"])

            learn_engine.record_learning_activity(
                student_id=test_sid,
                module_name="Phonics",
                activity_type="Phonics Listening Quiz",
                language="English",
                difficulty="Beginner",
                score_pct=100.0,
                weak_items=[],
                details={"correct_items": ["Q"]},
            )
            st2 = learn_engine.get_english_phonics_mastery_status(test_sid)
            self.assertEqual(st2["passing_attempts"], 1)
            self.assertFalse(st2["confirmed_proficiency"])
            self.assertEqual(st2["active_weak_items"], ["Q"])  # needs 2 clears

            learn_engine.record_learning_activity(
                student_id=test_sid,
                module_name="Aksharamala",
                activity_type="English Alphabet Practice",
                language="English",
                difficulty="Beginner",
                score_pct=100.0,
                weak_items=[],
                details={"correct_items": ["Q"]},
            )
            st3 = learn_engine.get_english_phonics_mastery_status(test_sid)
            self.assertEqual(st3["passing_attempts"], 2)
            self.assertTrue(st3["confirmed_proficiency"])
            self.assertEqual(st3["active_weak_items"], [])
        finally:
            conn = auth_guard.get_db_connection()
            cur = conn.cursor()
            cur.execute("DELETE FROM akshara_learning_activities WHERE student_id = ?", (test_sid,))
            cur.execute("DELETE FROM akshara_learning_goals WHERE student_id = ?", (test_sid,))
            cur.execute("DELETE FROM akshara_student_progress WHERE student_id = ?", (test_sid,))
            conn.commit()
            conn.close()


if __name__ == "__main__":
    unittest.main(verbosity=2)
