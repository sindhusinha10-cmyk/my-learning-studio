"""Targeted regressions, not full subject or accessibility acceptance."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ECONOMY = ROOT / "economy/book/src/01-national-income-aggregates.html"
ENGLISH = ROOT / "language/english/book/src"


def valuation_rows_valid(text):
    """Reject the two previously observed price-basis substitutions."""
    match = re.search(r"<tr><td>GDP at Market Prices</td>.*?</tr>", text, re.S)
    basic = re.search(r"<tr><td>GVA at Basic Prices</td>.*?</tr>", text, re.S)
    factor = re.search(r"<tr><td>GVA at Factor Cost</td>.*?</tr>", text, re.S)
    return bool(
        match and basic and factor
        and "GVA at Basic Prices + Product Taxes - Product Subsidies" in match.group()
        and "GDP at Market Prices - Product Taxes + Product Subsidies" in basic.group()
        and "Other Production Taxes + Other Production Subsidies" in factor.group()
    )


class TargetedRegression(unittest.TestCase):
    def test_d01_valuation_rows(self):
        self.assertTrue(valuation_rows_valid(ECONOMY.read_text(encoding="utf-8")))

    def test_wrong_valuation_is_rejected(self):
        text = ECONOMY.read_text(encoding="utf-8")
        wrong = text.replace(
            "GVA at Basic Prices + Product Taxes - Product Subsidies</td>",
            "GVA at Market Prices + Product Taxes - Product Subsidies</td>",
            1,
        )
        self.assertNotEqual(text, wrong)
        self.assertFalse(valuation_rows_valid(wrong))

    def test_examples_are_explicitly_illustrative(self):
        text = ECONOMY.read_text(encoding="utf-8")
        self.assertIn("GDP at market prices is Rs 200 + Rs 25 - Rs 5 = Rs 220", text)
        self.assertIn("GVA at factor cost is Rs 200 - Rs 8 + Rs 3 = Rs 195", text)
        self.assertIn("illustrative, not official estimates", text)

    def test_english_context_and_question_limit(self):
        primer = (ENGLISH / "00-primer-sentence-anatomy.html").read_text(encoding="utf-8")
        grammar = (ENGLISH / "01-grammar-foundations.html").read_text(encoding="utf-8")
        precis = (ENGLISH / "10-composition-translation.html").read_text(encoding="utf-8")
        self.assertIn("Neither pattern covers every sentence", primer)
        self.assertIn("understood from context", grammar)
        self.assertIn("only when the reporting time or place calls", grammar)
        self.assertIn("Follow the word limit in the question", precis)


if __name__ == "__main__":
    unittest.main()
