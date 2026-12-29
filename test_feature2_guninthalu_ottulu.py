import os
import sys
import uuid
import unittest

APP_DIR = os.path.dirname(os.path.abspath(__file__))
if APP_DIR not in sys.path:
    sys.path.insert(0, APP_DIR)

import aksharamitra_engine as engine
import akshara_learning_engine as learn_engine
import auth_guard


class TestFeature2GuninthaluOttulu(unittest.TestCase):
    def test_gunintham_16_steps_multiple_consonants(self):
        for c in ("క", "మ", "చ", "ఱ"):
            chart = engine.generate_gunintham_chart(c)
            self.assertEqual(len(chart), 16)
            self.assertEqual(chart[0]["akshara"], c)
            self.assertEqual(chart[1]["akshara"], c + "ా")
            self.assertEqual(chart[14]["akshara"], c + "ం")
            self.assertEqual(chart[15]["akshara"], c + "ః")

    def test_ottulu_20_examples_and_segmentation(self):
        ottulu = engine.generate_ottulu_examples()
        self.assertEqual(len(ottulu), 20)
        dvitva = [o for o in ottulu if o["type"].startswith("Dvitvaksharam")]
        samyukta = [o for o in ottulu if o["type"].startswith("Samyuktaksharam")]
        self.assertEqual(len(dvitva), 10)
        self.assertEqual(len(samyukta), 10)
        self.assertTrue(any(o["combined"] == "క్ష" for o in samyukta))

        seg_amma = engine.segment_telugu_aksharas("అమ్మ")
        self.assertEqual([s["akshara"] for s in seg_amma], ["అ", "మ్మ"])
        self.assertIn("Dvitvakshara", seg_amma[1]["category"])

        seg_pustakam = engine.segment_telugu_aksharas("పుస్తకం")
        self.assertEqual([s["akshara"] for s in seg_pustakam], ["పు", "స్త", "కం"])
        self.assertIn("Samyuktakshara", seg_pustakam[1]["category"])

        seg_aksharam = engine.segment_telugu_aksharas("అక్షరం")
        self.assertEqual([s["akshara"] for s in seg_aksharam], ["అ", "క్ష", "రం"])
        self.assertIn("Samyuktakshara", seg_aksharam[1]["category"])

    def test_guninthalu_quiz_generator(self):
        items = engine.generate_guninthalu_quiz_items(count=5)
        self.assertEqual(len(items), 5)
        for q in items:
            self.assertIn(q["target"], q["options"])
            self.assertEqual(len(set(q["options"])), 4)

    def test_guninthalu_and_ottulu_mastery_logging(self):
        auth_guard.init_auth_tables()
        test_sid = f"test_f2_{uuid.uuid4().hex[:10]}"
        try:
            learn_engine.record_learning_activity(
                student_id=test_sid,
                module_name="Aksharamala",
                activity_type="Telugu Guninthalu Quiz",
                language="Telugu",
                difficulty="Class 1",
                score_pct=80.0,
                weak_items=["కూ"],
                details={"correct_items": ["కా", "కి", "కె", "కొ"]},
            )
            learn_engine.record_learning_activity(
                student_id=test_sid,
                module_name="Aksharamala",
                activity_type="Telugu Ottulu Quiz",
                language="Telugu",
                difficulty="Class 2",
                score_pct=100.0,
                weak_items=[],
                details={"correct_items": ["క్క", "మ్మ", "స్త", "ప్ర", "క్ష"]},
            )
            st = learn_engine.get_telugu_akshara_mastery_status(test_sid)
            self.assertEqual(st["total_attempts"], 2)
            self.assertEqual(st["passing_attempts"], 2)
            self.assertTrue(st["confirmed_proficiency"])
            self.assertEqual(st["active_weak_letters"], ["కూ"])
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
