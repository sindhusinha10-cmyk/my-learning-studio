"""Tests for mppsc new nov/step3/explanation_scorer.

Pure standard library, deterministic. Verifies valid score ranges,
zero word-count/length bias, report output, edge cases, and zero
em-dash/en-dash compliance of the source file itself.
"""

import os
import sys
import unittest

# Import the module under test from the parent directory.
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from explanation_scorer import (  # noqa: E402
    score_explanation,
    score_svg_accuracy,
    score_image_captioning,
    score_teaching_style,
    generate_report,
)

SOURCE_PATH = os.path.join(
    os.path.dirname(os.path.dirname(__file__)), "explanation_scorer.py"
)

VALID_SVG = (
    '<svg width="400" height="300" viewBox="0 0 400 300" '
    'xmlns="http://www.w3.org/2000/svg">'
    "<title>Sample map</title>"
    '<rect x="10" y="10" width="50" height="50" fill="blue"/>'
    '<text x="20" y="40">Area</text>'
    "</svg>"
)

GOOD_EXPLANATION = (
    "The merger happened because a local grievance grew into a national movement. "
    "It refers to the process by which the princely state joined the union. "
    "Why did this matter? It led to constitutional consequences still visible today. "
    "A map on page 12 illustrates the border change. For example, the northern "
    "district was affected first. In other words, the cause was political pressure."
)

STYLE_GUIDE_TEXT = (
    "Teaching style: open with a hook and a real question. Use narrative "
    "structure with context, backstory, mechanism, turning point, and "
    "consequences. Address myths and misconceptions with nuance. Include "
    "visual anchors such as maps, timelines and tables. Keep exam practice "
    "in a separate companion."
)


class ExplanationScorerTests(unittest.TestCase):

    def test_explanation_scores_are_valid(self):
        scores = score_explanation(GOOD_EXPLANATION)
        self.assertIsInstance(scores, dict)
        expected_keys = {
            "conceptual_clarity",
            "causal_depth",
            "learner_question_coverage",
            "svg_accuracy",
            "image_captioning",
            "teaching_style",
            "overall",
        }
        self.assertTrue(expected_keys.issubset(set(scores.keys())))
        for key in expected_keys:
            value = scores[key]
            self.assertIsInstance(value, float)
            self.assertGreaterEqual(value, 0.0, msg=key)
            self.assertLessEqual(value, 1.0, msg=key)
        # overall is the mean of applicable dimensions (values are rounded to 4 dp)
        applicable = [scores["conceptual_clarity"], scores["causal_depth"],
                      scores["learner_question_coverage"], scores["teaching_style"]]
        self.assertAlmostEqual(scores["overall"], round(sum(applicable) / len(applicable), 4))

    def test_svg_scoring_returns_valid_score(self):
        score = score_svg_accuracy(VALID_SVG)
        self.assertIsInstance(score, float)
        self.assertGreaterEqual(score, 0.0)
        self.assertLessEqual(score, 1.0)
        self.assertGreater(score, 0.0)
        # Missing closing tag is penalized but still in range.
        broken = VALID_SVG.replace("</svg>", "")
        self.assertLessEqual(score_svg_accuracy(broken), 0.5)
        # Empty input scores zero.
        self.assertEqual(score_svg_accuracy(""), 0.0)
        self.assertEqual(score_svg_accuracy(None), 0.0)

    def test_image_captioning_scoring_returns_valid_score(self):
        context = "border change map northern district"
        score = score_image_captioning("This map shows the northern district border change.", context)
        self.assertIsInstance(score, float)
        self.assertGreaterEqual(score, 0.0)
        self.assertLessEqual(score, 1.0)
        self.assertGreater(score, 0.0)
        self.assertEqual(score_image_captioning("", context), 0.0)
        self.assertEqual(score_image_captioning(None, context), 0.0)
        # Generic captions are penalized but remain valid.
        generic = score_image_captioning("image", context)
        self.assertGreaterEqual(generic, 0.0)
        self.assertLessEqual(generic, 1.0)

    def test_teaching_style_scoring_returns_valid_score(self):
        score = score_teaching_style(GOOD_EXPLANATION, STYLE_GUIDE_TEXT)
        self.assertIsInstance(score, float)
        self.assertGreaterEqual(score, 0.0)
        self.assertLessEqual(score, 1.0)
        self.assertEqual(score_teaching_style("", STYLE_GUIDE_TEXT), 0.0)
        self.assertEqual(score_teaching_style(None, STYLE_GUIDE_TEXT), 0.0)
        # With a style guide file path.
        score_file = score_teaching_style(GOOD_EXPLANATION, SOURCE_PATH)
        self.assertGreaterEqual(score_file, 0.0)
        self.assertLessEqual(score_file, 1.0)

    def test_zero_word_count_bias(self):
        scores_single = score_explanation(GOOD_EXPLANATION)
        scores_triple = score_explanation(GOOD_EXPLANATION * 3)
        scores_ten = score_explanation(GOOD_EXPLANATION * 10)
        for key in scores_single:
            if isinstance(scores_single[key], float):
                self.assertEqual(scores_single[key], scores_triple[key], msg=key)
                self.assertEqual(scores_single[key], scores_ten[key], msg=key)
        # A short explanation with all quality signals scores the same as
        # a long one carrying the same signals.
        short = "Why did it happen? Because the grievance grew. It refers to the union process."
        long = short + " " + short + " " + short
        self.assertEqual(score_explanation(short), score_explanation(long))

    def test_report_generation_produces_valid_output(self):
        scores = score_explanation(GOOD_EXPLANATION)
        report = generate_report(scores)
        self.assertIsInstance(report, str)
        self.assertGreater(len(report), 0)
        self.assertIn("Overall score", report)
        self.assertIn("Conceptual clarity", report)
        self.assertIn("Causal depth", report)
        self.assertIn("Learner-question coverage", report)
        self.assertIn("Teaching-style adherence", report)
        # Empty dict yields a safe message rather than a crash.
        self.assertIn("No scores available", generate_report({}))

    def test_zero_dash_compliance_on_source_file(self):
        with open(SOURCE_PATH, "r", encoding="utf-8") as handle:
            content = handle.read()
        self.assertNotIn("\u2014", content, "em-dash found in source file")
        self.assertNotIn("\u2013", content, "en-dash found in source file")

    def test_edge_cases_empty_input(self):
        # Empty and whitespace-only inputs return a complete valid dict.
        for text in ("", "   ", None):
            scores = score_explanation(text)
            self.assertIsInstance(scores, dict)
            for key in ("conceptual_clarity", "causal_depth",
                        "learner_question_coverage", "svg_accuracy",
                        "image_captioning", "teaching_style", "overall"):
                self.assertEqual(scores[key], 0.0, msg=(repr(text), key))
            self.assertEqual(scores["svg_applicable"], False)
            self.assertEqual(scores["image_applicable"], False)
        # Context keys are tolerated.
        scores = score_explanation(
            GOOD_EXPLANATION,
            {"svg_content": VALID_SVG, "image_desc": "map shows border change",
             "topic": "border change map", "style_guide": STYLE_GUIDE_TEXT},
        )
        self.assertEqual(scores["svg_applicable"], True)
        self.assertEqual(scores["image_applicable"], True)
        self.assertGreater(scores["svg_accuracy"], 0.0)
        self.assertGreater(scores["image_captioning"], 0.0)


if __name__ == "__main__":
    unittest.main()
