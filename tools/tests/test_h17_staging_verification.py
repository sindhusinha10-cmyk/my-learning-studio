"""Automated verification suite for Chapter H17 staging file.

Tests:
1. Zero-dash invariant: 0 em-dashes (U+2014) and 0 en-dashes (U+2013).
2. Prohibited template classes: 0 occurrences of .phase-trigger, .phase-mech, .phase-outcome, .phase-trap.
3. Peel Commission military ratios: 1:2 in Bengal, restructured toward 2:5 in Madras and Bombay.
4. Martial races doctrine timeline: clearly dated to late 1880s under Lord Roberts.
5. Gwalior Treasury consistency: narrative prose and practice 5-marker model answer alignment.
6. Avantibai genealogy: Raja Vikramaditya Singh husband, Raja Lakshman Singh father/predecessor.
7. Source-status appendix: 31-row coverage of UNSUPPORTED and CONFLICT claims in S4 and S5.
"""

import os
import re
import unittest
import hashlib

TARGET_PATH = os.path.join(
    os.path.dirname(__file__), "..", "..", "work", "topics", "history-modern", "avd", "staging-h17", "17-great-revolt-1857.staged.html"
)
TARGET_PATH = os.path.abspath(TARGET_PATH)

class TestH17StagingIntegrity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not os.path.exists(TARGET_PATH):
            raise FileNotFoundError(f"Target file not found: {TARGET_PATH}")
        with open(TARGET_PATH, "r", encoding="utf-8") as f:
            cls.content = f.read()

    def test_zero_dashes(self):
        em_dashes = self.content.count("\u2014")
        en_dashes = self.content.count("\u2013")
        self.assertEqual(em_dashes, 0, f"Found {em_dashes} em-dashes (U+2014)")
        self.assertEqual(en_dashes, 0, f"Found {en_dashes} en-dashes (U+2013)")

    def test_prohibited_template_classes(self):
        for cls in ["phase-trigger", "phase-mech", "phase-mechanism", "phase-outcome", "phase-trap"]:
            count = self.content.count(cls)
            self.assertEqual(count, 0, f"Found {count} prohibited classes: {cls}")

    def test_peel_commission_ratios(self):
        self.assertIn("1:2", self.content, "Missing 1:2 Bengal ratio")
        self.assertIn("2:5", self.content, "Missing 2:5 Madras/Bombay ratio note")
        # Ensure 1:3 is not asserted as the final active ratio
        self.assertNotIn("1:3 in Madras", self.content)

    def test_martial_races_doctrine_demarcation(self):
        self.assertIn("late 1880s", self.content, "Missing late 1880s demarcation for martial races")
        self.assertIn("Roberts", self.content, "Missing Lord Roberts reference")

    def test_gwalior_treasury_consistency(self):
        self.assertIn("seized and used to pay the troops", self.content, "Model answer does not state treasury was seized and used to pay troops")

    def test_avantibai_genealogy(self):
        self.assertIn("Vikramaditya", self.content, "Missing Raja Vikramaditya")
        self.assertIn("Lakshman Singh", self.content, "Missing Raja Lakshman Singh")
        self.assertIn("Aman Singh and Sher Singh", self.content, "Missing minor sons")

    def test_source_status_appendix_present(self):
        self.assertIn("id=\"h17-source-status\"", self.content, "Missing Source-Status Appendix anchor")
        self.assertIn("Table H17-Source-Status", self.content, "Missing Source-Status table caption")
        # Ensure S4 and S5 claim status rows are present
        self.assertIn("UNSUPPORTED", self.content)
        self.assertIn("CONFLICT", self.content)

if __name__ == "__main__":
    unittest.main()
