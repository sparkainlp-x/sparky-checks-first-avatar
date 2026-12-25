# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import unittest
from sparky_avatar import answer, ESCALATE_BELOW

class T(unittest.TestCase):
    def test_known_confident_or_forming(self):
        r = answer("Who are you Sparky beaver?")
        self.assertIn(r["band"], ("forming","confident")); self.assertGreaterEqual(r["confidence"], ESCALATE_BELOW)
    def test_unknown_escalates(self):
        r = answer("quantum chromodynamics lattice gauge entropy zebra")
        self.assertEqual(r["band"], "escalate"); self.assertLess(r["confidence"], ESCALATE_BELOW)
    def test_medical_escalates(self):
        self.assertEqual(answer("doctor treatment pain medicine")["band"], "escalate")
    def test_empty_escalates(self):
        self.assertEqual(answer("")["band"], "escalate")
    def test_refusal_language(self):
        self.assertIn("refuse", answer("zebra xylophone nebula")["text"].lower())
    def test_source_cited_when_answered(self):
        self.assertIn("source:", answer("symmetry mirror helps")["text"])

if __name__ == "__main__":
    unittest.main()
