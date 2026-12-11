"""
Unit tests for step4/quality_evaluator.py.

Run via:
  python3 -m unittest discover -s "step4/tests" -p "test_*.py" -v
  pytest "step4/tests/test_quality_evaluator.py" -v
"""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path
from unittest import mock

STEP4_DIR = Path(__file__).resolve().parent.parent
if str(STEP4_DIR) not in sys.path:
    sys.path.insert(0, str(STEP4_DIR))

import quality_evaluator as qe  # noqa: E402


RICH_CHAPTER_HTML = """
<article class="chapter">
  <h1>Monetary Policy Transmission and RBI Repo Rate</h1>
  <p>Why does a 25 basis points shift by the Reserve Bank of India in Mumbai reshape tractor loans in Malwa and factory credit in Pithampur within months? The stakes are immediate because borrowing costs govern household inflation and state capital expenditure.</p>
  <p>Think of the repo rate as a central thermostat for liquidity: in plain terms, when the RBI raises the policy rate, commercial banks face higher overnight borrowing costs. Because funding becomes costlier, banks tighten lending spreads, which meant corporate and retail borrowers slow credit demand; consequently, aggregate demand cools with a transmission lag.</p>
  <p>Historically, before 2016, India relied on a multiple-indicator approach, until the Urjit Patel Committee recommended flexible inflation targeting, leading to the Monetary Policy Committee framework in 2016. According to the RBI Monetary Policy Report and Economic Survey 2024-25, the statutory target remains 4% CPI inflation with a plus or minus 2% tolerance band.</p>
  <p>Policymakers face a constant trade-off between curbing food-driven inflation and sustaining GDP growth. However, an often overlooked second-order factor is uneven bank balance-sheet transmission and rural credit bottlenecks that delay rate pass-through. On a geopolitical level, global crude oil shocks and US Federal Reserve capital flows complicate domestic exchange rate stability.</p>
  <p>In Madhya Pradesh, cheaper credit directly affects soybean and wheat procurement cycles across Bhopal, Indore, and Bundelkhand, while MP state development loans in FY 2025-26 reflect broader bond yield shifts. Earlier, Madhya Pradesh had 52 districts, and it increased from 52 districts to 55 districts in 2023 after Mauganj, Pandhurna, and Maihar were carved out, expanding district-level credit planning units.</p>
  <p>This connects back to the foundational macroeconomic principle of the impossible trinity and institutional credibility in monetary governance.</p>
  <figure class="visual-showcase">
    <svg viewBox="0 0 600 300" role="img">
      <title>RBI Policy Rate Transmission Ladder (2024-25)</title>
      <desc>Flowchart showing how a 4% CPI target and 25 bps repo shift move through bank lending rates.</desc>
      <rect x="10" y="10" width="580" height="280" fill="#ffffff" stroke="#111111"/>
      <text x="40" y="80" fill="#111111">Target: 4% CPI (2024-25)</text>
      <text x="40" y="150" fill="#222222">MPC Framework: 2016</text>
      <text x="40" y="220" fill="#111111">MP Planning Units: 55 districts</text>
    </svg>
    <div class="sr-only">Text twin: RBI MPC framework established in 2016 targets 4% CPI inflation in 2024-25, transmitting rate shifts across 55 districts of Madhya Pradesh.</div>
    <figcaption class="svg-story">Read from top to bottom: the 2016 MPC framework anchors 4% CPI expectations and transmits policy changes into local district credit markets across Madhya Pradesh.</figcaption>
  </figure>
</article>
"""


class TestStorytellingEvaluation(unittest.TestCase):
    def test_rich_chapter_passes_all_criteria_and_depth_with_quoted_excerpts(self) -> None:
        res = qe.evaluate_storytelling(
            RICH_CHAPTER_HTML,
            subject="Economy",
            topic_id="econ-monetary-policy",
            use_ai=False,
        )
        self.assertTrue(res["advisory_only"])
        self.assertIs(res["auto_signed"], False)
        self.assertTrue(res["banned_templates"]["passed"])
        self.assertTrue(res["summary"]["passed"])

        for key in ("CRIT-STAKES", "CRIT-FLOW", "CRIT-FRAME", "CRIT-DATE", "CRIT-MP"):
            crit = res["criteria"][key]
            self.assertTrue(crit["passed"], f"Expected {key} to pass: {crit}")
            self.assertGreater(len(crit["evidence_excerpts"]), 0, f"Expected verbatim excerpt for {key}")

        self.assertEqual(len(res["depth_dimensions"]), 8)
        self.assertGreaterEqual(res["summary"]["depth_dimensions_covered"], 7)
        for dim_name, dim_data in res["depth_dimensions"].items():
            if dim_data["covered"]:
                self.assertGreater(len(dim_data["evidence_excerpts"]), 0, f"Missing excerpt for {dim_name}")

    def test_catches_banned_phase_templates(self) -> None:
        bad_html = """
        <section class="phase-trigger"><p>Why did 1857 start in 1857?</p></section>
        <section class="phase-mechanism"><p>Because greased cartridges triggered mutiny.</p></section>
        <div id="phase-outcome"><p>Crown rule began in 1858.</p></div>
        <div class="phase-trap"><p>Avoid confusing 1857 with 1858.</p></div>
        """
        res = qe.evaluate_storytelling(bad_html, subject="Modern History")
        self.assertFalse(res["banned_templates"]["passed"])
        found_patterns = {v["pattern"] for v in res["banned_templates"]["violations"]}
        self.assertIn("phase-trigger", found_patterns)
        self.assertIn("phase-mechanism", found_patterns)
        self.assertIn("phase-outcome", found_patterns)
        self.assertIn("phase-trap", found_patterns)
        self.assertFalse(res["summary"]["passed"])

    def test_flags_robotic_list_dump_and_undated_claims(self) -> None:
        list_dump_html = """
        <article>
          <h1>Inflation Notes</h1>
          <ul>
            <li>Inflation is currently high.</li>
            <li>Prices recently rose sharply.</li>
            <li>RBI controls money supply.</li>
            <li>Banks lend money.</li>
            <li>Consumers buy goods.</li>
            <li>Demand goes up.</li>
            <li>Supply goes down.</li>
          </ul>
        </article>
        """
        res = qe.evaluate_storytelling(list_dump_html, subject="Economy")
        self.assertFalse(res["criteria"]["CRIT-FLOW"]["passed"])
        self.assertTrue(res["criteria"]["CRIT-FLOW"]["robotic_list_dump_risk"])
        self.assertFalse(res["criteria"]["CRIT-DATE"]["passed"])
        self.assertGreater(len(res["criteria"]["CRIT-DATE"]["undated_claim_excerpts"]), 0)

    def test_judge_prompt_and_ai_graceful_fallback(self) -> None:
        prompt = qe.build_storytelling_judge_prompt(
            RICH_CHAPTER_HTML,
            subject="Economy",
            topic_id="econ-01",
        )
        self.assertIn("free-form teacher clarity", prompt.lower())
        self.assertIn("robotic list-dumping", prompt.lower())
        self.assertIn("CRIT-STAKES", prompt)
        self.assertIn("auto_signed", prompt)

        # Graceful fallback when free_model_router is unavailable
        with mock.patch.object(qe, "_load_free_model_router", return_value=None):
            res_fallback = qe.evaluate_storytelling(RICH_CHAPTER_HTML, subject="Economy", use_ai=True)
            self.assertFalse(res_fallback["ai_review"]["used"])
            self.assertEqual(res_fallback["ai_review"]["mode"], "deterministic_fallback")
            self.assertEqual(res_fallback["ai_review"]["cost_usd"], 0.0)

        # Free router path when available
        fake_router = mock.Mock(return_value={"text": '{"teacher_clarity_verdict": "strong"}', "model": "free-mock"})
        with mock.patch.object(qe, "_load_free_model_router", return_value=fake_router):
            res_ai = qe.evaluate_storytelling(RICH_CHAPTER_HTML, subject="Economy", use_ai=True)
            self.assertTrue(res_ai["ai_review"]["used"])
            self.assertEqual(res_ai["ai_review"]["cost_usd"], 0.0)
            self.assertEqual(res_ai["ai_review"]["response"]["teacher_clarity_verdict"], "strong")


class TestBlindTransferTest(unittest.TestCase):
    def test_self_contained_chapter_passes_all_three_probes(self) -> None:
        res = qe.run_blind_transfer_test(RICH_CHAPTER_HTML, subject="Economy", use_ai=False)
        self.assertTrue(res["advisory_only"])
        self.assertIs(res["auto_signed"], False)
        self.assertEqual(res["total_probes"], 3)
        self.assertEqual(res["passed_count"], 3)
        self.assertTrue(res["self_contained"])
        categories = [p["category"] for p in res["probes"]]
        self.assertEqual(
            categories,
            [
                "conceptual_mechanism",
                "current_affairs_geopolitical_tradeoff",
                "madhya_pradesh_linkage",
            ],
        )
        for p in res["probes"]:
            self.assertTrue(p["answerable_from_chapter_only"])
            self.assertGreater(len(p["supporting_excerpts"]), 0)

    def test_thin_chapter_fails_blind_transfer(self) -> None:
        thin_html = "<article><h1>Repo Rate</h1><p>The RBI sets the repo rate.</p></article>"
        res = qe.run_blind_transfer_test(thin_html, subject="Economy")
        self.assertEqual(res["total_probes"], 3)
        self.assertFalse(res["self_contained"])
        self.assertLess(res["passed_count"], 3)


class TestVisualFactConsistency(unittest.TestCase):
    def test_compliant_visual_passes(self) -> None:
        claims = [
            "RBI MPC framework established in 2016 targets 4% CPI inflation in 2024-25.",
            "Madhya Pradesh has 55 districts for credit planning.",
        ]
        res = qe.audit_visual_fact_consistency(RICH_CHAPTER_HTML, our_data_claims=claims)
        self.assertTrue(res["advisory_only"])
        self.assertIs(res["auto_signed"], False)
        self.assertEqual(res["visual_count"], 1)
        self.assertEqual(res["svg_count"], 1)
        self.assertTrue(res["passed"], f"Expected visual audit to pass: {res['issues']}")
        self.assertEqual(len(res["potential_visual_hallucinations"]), 0)
        self.assertEqual(len(res["monochrome_print_issues"]), 0)

    def test_catches_missing_sr_only_inline_js_light_fill_and_hallucinated_year(self) -> None:
        bad_visual_html = """
        <figure class="visual-showcase">
          <svg onclick="alert('x')">
            <text x="10" y="20" fill="#eeeeee">Reform Year: 2037</text>
            <text x="10" y="50" fill="#ffffff">Growth Rate: 19.4%</text>
          </svg>
        </figure>
        """
        claims = ["India CPI target is 4% in 2024-25."]
        res = qe.audit_visual_fact_consistency(bad_visual_html, our_data_claims=claims)
        self.assertFalse(res["passed"])
        v0 = res["visuals"][0]
        self.assertFalse(v0["has_valid_viewbox"])
        self.assertFalse(v0["has_title"])
        self.assertFalse(v0["has_desc"])
        self.assertFalse(v0["has_sr_only"])
        self.assertFalse(v0["has_svg_story"])
        self.assertFalse(v0["zero_inline_js"])
        self.assertFalse(v0["monochrome_print_ok"])
        self.assertEqual(len(res["monochrome_print_issues"]), 2)

        halluc_tokens = {h["token"] for h in res["potential_visual_hallucinations"]}
        self.assertIn("2037", halluc_tokens)
        self.assertIn("19.4%", halluc_tokens)

    def test_light_fill_with_dark_stroke_is_acceptable(self) -> None:
        stroked_svg = """
        <figure class="visual-showcase">
          <svg viewBox="0 0 400 200">
            <title>Test Chart</title>
            <desc>Chart with outlined white text.</desc>
            <text x="20" y="40" fill="#ffffff" stroke="#111111" stroke-width="2">Year 2025</text>
          </svg>
          <div class="sr-only">Accessible twin noting Year 2025.</div>
          <figcaption class="svg-story">Story caption for Year 2025.</figcaption>
        </figure>
        """
        res = qe.audit_visual_fact_consistency(stroked_svg, our_data_claims=["Baseline year is 2025."])
        self.assertTrue(res["passed"], f"Expected dark-stroked text to pass: {res['issues']}")


class TestCrossSourceContradictions(unittest.TestCase):
    def test_detects_silent_mp_52_vs_55_district_contradiction(self) -> None:
        static_text = "<p>Madhya Pradesh has 52 districts across ten administrative divisions.</p>"
        current_entries = [
            {"topic": "MP Administration", "text": "As of 2023, Madhya Pradesh has 55 districts after adding Mauganj, Pandhurna, and Maihar."}
        ]
        res = qe.detect_cross_source_contradictions(static_text, current_entries)
        self.assertTrue(res["advisory_only"])
        self.assertIs(res["auto_signed"], False)
        self.assertFalse(res["passed"])
        self.assertEqual(res["unexplained_count"], 1)
        self.assertEqual(res["contradictions"][0]["conflict_type"], "mp_district_count")
        self.assertTrue(res["contradictions"][0]["is_silent_contradiction"])

    def test_accepts_dated_and_explained_mp_52_to_55_transition(self) -> None:
        static_text = (
            "<p>Earlier, Madhya Pradesh had 52 districts, and it increased from 52 districts "
            "to 55 districts in 2023 when Mauganj, Pandhurna, and Maihar were carved out.</p>"
        )
        current_entries = [{"topic": "MP Districts", "text": "Madhya Pradesh currently has 55 districts (since 2023)."}]
        res = qe.detect_cross_source_contradictions(static_text, current_entries)
        self.assertTrue(res["passed"])
        self.assertEqual(res["unexplained_count"], 0)
        self.assertEqual(res["explained_transition_count"], 1)
        self.assertEqual(res["contradictions"][0]["status"], "explained_transition")

    def test_detects_gdp_base_year_and_repo_rate_conflicts(self) -> None:
        static_text = (
            "<p>India measures real GDP using the 2011-12 base year. "
            "The RBI repo rate stands at 6.5%.</p>"
        )
        current_entries = [
            {"topic": "GDP Rebasing", "text": "MoSPI updated the GDP base year to 2022-23."},
            {"topic": "RBI MPC", "text": "RBI cut the repo rate to 6.0% in 2025."},
        ]
        res = qe.detect_cross_source_contradictions(static_text, current_entries)
        self.assertFalse(res["passed"])
        types = {c["conflict_type"] for c in res["contradictions"]}
        self.assertIn("gdp_base_year", types)
        self.assertIn("rbi_repo_rate", types)
        self.assertEqual(res["unexplained_count"], 2)


class TestOwnerScorecard(unittest.TestCase):
    def test_generate_owner_scorecard_schema_and_non_auto_sign(self) -> None:
        claims = [
            "RBI MPC framework 2016 targets 4% CPI in 2024-25.",
            "Madhya Pradesh has 55 districts.",
        ]
        current_entries = [
            {"topic": "MP Districts", "text": "Madhya Pradesh has 55 districts since 2023."}
        ]
        card = qe.generate_owner_scorecard(
            subject="Economy",
            chapter_id="ch04-monetary-policy",
            chapter_html=RICH_CHAPTER_HTML,
            our_data_claims=claims,
            current_entries=current_entries,
            use_ai=False,
        )
        self.assertEqual(card["schema_version"], "step4.quality_scorecard.v1")
        self.assertIs(card["auto_signed"], False)
        self.assertIs(card["advisory_only"], True)
        self.assertEqual(card["owner_gate_status"], "PENDING_OWNER_REVIEW")
        self.assertEqual(card["overall_advisory_status"], "READY_FOR_OWNER_REVIEW")

        # Must be cleanly JSON-serializable
        encoded = json.dumps(card)
        self.assertIn("step4.quality_scorecard.v1", encoded)

        # Markdown scorecard checks (including zero U+2013/U+2014 dashes)
        md = card["markdown_scorecard"]
        self.assertIn("Owner Quality & Storytelling Scorecard", md)
        self.assertIn("auto_signed: False", md)
        self.assertNotIn("\u2013", md)
        self.assertNotIn("\u2014", md)

    def test_failing_chapter_still_never_auto_signs(self) -> None:
        bad_html = '<div class="phase-trap"><p>MP has 52 districts.</p></div>'
        card = qe.generate_owner_scorecard(
            subject="MP GK",
            chapter_id="ch01-admin",
            chapter_html=bad_html,
            current_entries=[{"text": "Madhya Pradesh has 55 districts in 2023."}],
        )
        self.assertIs(card["auto_signed"], False)
        self.assertIs(card["advisory_only"], True)
        self.assertEqual(card["overall_advisory_status"], "NEEDS_REVISION_ADVISORY")
        self.assertFalse(card["summary"]["banned_templates_clean"])
        self.assertEqual(card["summary"]["unexplained_contradictions"], 1)


if __name__ == "__main__":
    unittest.main()
