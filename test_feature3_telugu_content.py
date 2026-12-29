import os
import sys
import unittest

APP_DIR = os.path.dirname(os.path.abspath(__file__))
if APP_DIR not in sys.path:
    sys.path.insert(0, APP_DIR)

import akshara_class_content as cc
import akshara_topic_catalog as tc


class TestFeature3TeluguContent(unittest.TestCase):
    def test_all_14_classes_telugu_stories_localized_no_english_class_leak(self):
        for cls in cc.ALL_CLASSES:
            stories = cc.get_stories_for_class(cls, "Telugu")
            self.assertEqual(len(stories), 50)
            for st in stories:
                self.assertEqual(st["language"], "Telugu")
                self.assertTrue(st["pages"])
                for pg in st["pages"]:
                    self.assertNotIn("Pre-Primary", pg["text"])
                    self.assertNotIn("Class ", pg["text"])
                    self.assertNotIn("Nursery", pg["text"])
                    self.assertNotIn("LKG", pg["text"])
                    self.assertNotIn("UKG", pg["text"])

    def test_class5_sumathi_satakam_authentic_verse(self):
        rh = cc.get_rhymes_for_class("Class 5", "Telugu")
        self.assertEqual(len(rh), 50)
        first = rh[0]
        self.assertIn("Sumathi", first["title"])
        joined = " ".join(l["line"] for l in first["lyrics"])
        self.assertIn("ఎప్పుడు సంపద కలిగిన", joined)
        self.assertIn("తెప్పలుగ చెరువు నిండిన", joined)

    def test_all_14_classes_telugu_spelling_and_topics(self):
        for cls in cc.ALL_CLASSES:
            sp = cc.get_spelling_words_for_class(cls, "Telugu")
            self.assertEqual(len(sp), 50)
            tp = tc.get_topics_for_class(cls, "Telugu")
            self.assertEqual(len(tp), 100)
            for item in tp:
                ref = item.get("reference_text", "")
                self.assertTrue(ref)
                for bad in ("Pre-Primary", "Nursery", "LKG", "UKG", "Class "):
                    self.assertNotIn(bad, ref)


if __name__ == "__main__":
    unittest.main(verbosity=2)
