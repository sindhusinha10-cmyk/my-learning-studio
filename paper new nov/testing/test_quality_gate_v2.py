"""Phase 2 Book Quality Gate, Active Critics & Multi-Domain Readiness Test Suite (TC-CQ-01..06)."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

PAPER_ROOT = Path(__file__).resolve().parents[1]
STEP3_DIR = PAPER_ROOT / "step3"
if str(STEP3_DIR) not in sys.path:
    sys.path.insert(0, str(STEP3_DIR))

from book_readiness_v2 import (  # noqa: E402
    check_current_affairs_readiness,
    check_labelled_fiction_isolation,
    check_python_code_blocks,
    evaluate_book_readiness,
)
from quality_gate import (  # noqa: E402
    RepairCircuitBreaker,
    check_legacy_contamination,
    check_p11_consistency,
    check_verbatim_copyright,
    evaluate_active_critics,
    evaluate_repair_circuit_breaker,
    run_gate_check,
    verify_claim_lineage,
)


GOLDEN_ECONOMY_CHAPTER = """
<article>
  <h1>Why Did India's 1991 Balance of Payments Crisis Reshape Monetary Policy?</h1>
  <p>Why did a foreign exchange crisis in 1991 force India to rethink how the Reserve Bank of India manages liquidity? Think of the monetary transmission system like a network of irrigation canals: at its core, a rate change only helps farmers when banks pass it down to borrowers.</p>
  <p>Because inflation surged in 1991, policymakers tightened liquidity; therefore, credit growth slowed across manufacturing corridors. Consequently, institutional reforms created a clearer framework anchored to RBI data from 2024, when the repo rate stood at 6.5%.</p>
  <p>In Madhya Pradesh, lower borrowing costs directly influence industrial clusters in Pithampur and agro-processing units across Malwa. As the RBI Monetary Policy Committee noted, "price stability is the bedrock of sustained growth" in its 2024 statement.</p>
  <aside class="fiction-frame" data-fiction="true">
    <p>[Illustrative Scenario]: Imagine a small pottery workshop owner deciding whether to buy a second kiln when bank loans become cheaper. She weighs higher output against monthly repayment pressure.</p>
  </aside>
</article>
"""

GOLDEN_ECONOMY_CLAIMS = [
    {
        "claim_id": "CLM-ECO-01",
        "text": "India faced a balance of payments crisis in 1991 that triggered structural reforms.",
        "date": "1991",
    },
    {
        "claim_id": "CLM-ECO-02",
        "text": "In 2024, the RBI repo rate stood at 6.5%.",
        "date": "2024",
        "value": "6.5%",
    },
    {
        "claim_id": "CLM-ECO-03",
        "text": "RBI Monetary Policy Committee 2024 statement: price stability is the bedrock of sustained growth.",
        "quote": "price stability is the bedrock of sustained growth",
        "date": "2024",
    },
]


class TestQualityGateV2(unittest.TestCase):
    def test_tc_cq_01_active_critics_replace_static_advisory_stubs(self) -> None:
        good = evaluate_active_critics(GOLDEN_ECONOMY_CHAPTER, domain_profile="exam_psc", subject="economy")
        self.assertTrue(good["passed"])
        self.assertEqual(good["status"], "PASS")
        self.assertFalse(good["rigid_quotas_enforced"])
        for crit_id in ("CRIT-STAKES", "CRIT-FLOW", "CRIT-FRAME", "CRIT-DATE", "CRIT-MP"):
            item = good["criteria"][crit_id]
            self.assertTrue(item["active_check"])
            self.assertNotEqual(item["status"], "ADVISORY")
            self.assertEqual(item["status"], "PASS")

        weak_bullet_wall = """
        <article>
          <h1>Topic Notes</h1>
          <ul>
            <li>Point one is currently active.</li>
            <li>Point two is recently updated.</li>
            <li>Point three is nowadays common.</li>
            <li>Point four is listed here.</li>
            <li>Point five is listed here.</li>
            <li>Point six is listed here.</li>
            <li>Point seven is listed here.</li>
          </ul>
        </article>
        """
        bad = evaluate_active_critics(weak_bullet_wall, domain_profile="exam_psc", subject="economy")
        self.assertFalse(bad["passed"])
        self.assertEqual(bad["status"], "FAIL")
        self.assertIn("CRIT-STAKES", bad["failed_criteria"])
        self.assertIn("CRIT-FLOW", bad["failed_criteria"])
        self.assertIn("CRIT-FRAME", bad["failed_criteria"])
        self.assertIn("CRIT-DATE", bad["failed_criteria"])
        self.assertIn("CRIT-MP", bad["failed_criteria"])

    def test_tc_cq_02_invented_quote_fails_ac_story_06_with_yellow_ungrounded_spans(self) -> None:
        poisoned_html = GOLDEN_ECONOMY_CHAPTER + (
            '<p>During the meeting, the governor allegedly declared, '
            '"we will slash interest rates to zero tomorrow morning without warning".</p>'
        )
        res = verify_claim_lineage(poisoned_html, claims=GOLDEN_ECONOMY_CLAIMS)
        self.assertFalse(res["passed"])
        self.assertEqual(res["status"], "FAIL")
        self.assertIn("UNGROUNDED_QUOTE_OR_SCENE", res["error_codes"])
        self.assertGreaterEqual(len(res["ungrounded_spans"]), 1)
        yellow_quotes = [
            s for s in res["ungrounded_spans"]
            if s["kind"] == "quote" and s["highlight"] == "yellow"
        ]
        self.assertEqual(len(yellow_quotes), 1)
        self.assertIn("slash interest rates to zero", yellow_quotes[0]["span"])

        clean_res = verify_claim_lineage(GOLDEN_ECONOMY_CHAPTER, claims=GOLDEN_ECONOMY_CLAIMS)
        self.assertTrue(clean_res["passed"])
        self.assertEqual(clean_res["ungrounded_spans"], [])

    def test_tc_cq_03_phase_trigger_triggers_needs_clean_regen(self) -> None:
        legacy_html = """
        <article>
          <div class="phase-trigger">Why did 1857 happen?</div>
          <div class="phase-outcome">Crown rule began in 1858.</div>
        </article>
        """
        quarantine = check_legacy_contamination(legacy_html)
        self.assertFalse(quarantine["passed"])
        self.assertTrue(quarantine["blocked"])
        self.assertEqual(quarantine["quarantine_status"], "NEEDS_CLEAN_REGEN")
        tokens_found = {v["token"] for v in quarantine["violations"]}
        self.assertIn("phase-trigger", tokens_found)
        self.assertIn("phase-outcome", tokens_found)

        gate = run_gate_check(
            chapter_html=legacy_html,
            subject="modern-history",
            chapter_id="ch03",
            domain_profile="exam_psc",
        )
        self.assertEqual(gate["verdict"], "NEEDS_CLEAN_REGEN")
        self.assertEqual(gate["quarantine_status"], "NEEDS_CLEAN_REGEN")
        self.assertFalse(gate["passed"])

    def test_tc_cq_04_verbatim_copy_flagged_while_article_and_blockquote_exempted(self) -> None:
        source_chunks = [
            {
                "chunk_id": "SRC-POL-01",
                "text": (
                    "Article 21 provides that no person shall be deprived of his life or personal liberty "
                    "except according to procedure established by law. "
                    "The rapid expansion of urban cooperative banks across western districts created "
                    "layered supervision challenges for state registrars over three decades."
                ),
            }
        ]

        # 1. Verbatim copy in plain prose MUST be flagged
        copied_prose_html = """
        <article>
          <p>The rapid expansion of urban cooperative banks across western districts created layered supervision challenges for state registrars over three decades.</p>
        </article>
        """
        flagged = check_verbatim_copyright(copied_prose_html, source_chunks=source_chunks, ngram_size=8)
        self.assertFalse(flagged["passed"])
        self.assertIn("VERBATIM_COPY_RISK", flagged["error_codes"])
        self.assertGreaterEqual(len(flagged["flagged_overlaps"]), 1)

        # 2. Same verbatim text in <blockquote> and Constitutional Article legal definition MUST be exempted
        exempt_html = """
        <article>
          <p>Article 21 provides that no person shall be deprived of his life or personal liberty except according to procedure established by law.</p>
          <blockquote>The rapid expansion of urban cooperative banks across western districts created layered supervision challenges for state registrars over three decades.</blockquote>
        </article>
        """
        exempt_res = check_verbatim_copyright(exempt_html, source_chunks=source_chunks, ngram_size=8)
        self.assertTrue(exempt_res["passed"])
        self.assertEqual(exempt_res["flagged_overlaps"], [])
        reasons = {e["exemption_reason"] for e in exempt_res["exempted_spans"]}
        self.assertIn("blockquote", reasons)
        self.assertIn("constitutional_legal_definition", reasons)

    def test_tc_cq_05_p11_catches_cross_subject_date_conflict_and_broken_ref(self) -> None:
        chapters = [
            {
                "subject": "modern-history",
                "chapter_id": "ch01",
                "html": (
                    "<p>The Quit India Movement was launched in 1942 across Bombay and Central Provinces. "
                    "In 2024, the repo rate stood at 6.5%. See Chapter 9 for monetary tools.</p>"
                ),
            },
            {
                "subject": "polity",
                "chapter_id": "ch02",
                "html": (
                    "<p>The Quit India Movement was launched in 1943 before the Cabinet Mission arrived. "
                    "In 2024, the repo rate stood at 5.25%.</p>"
                ),
            },
        ]
        p11 = check_p11_consistency(chapters, known_chapter_ids=["ch01", "ch02"])
        self.assertFalse(p11["passed"])
        self.assertIn("P11_CROSS_SUBJECT_DATE_CONFLICT", p11["error_codes"])
        self.assertIn("P11_FIGURE_CONFLICT", p11["error_codes"])
        self.assertIn("P11_BROKEN_CROSS_REFERENCE", p11["error_codes"])
        self.assertEqual(len(p11["date_conflicts"]), 1)
        self.assertEqual(p11["date_conflicts"][0]["conflicting_years"], ["1942", "1943"])
        self.assertEqual(len(p11["broken_cross_references"]), 1)
        self.assertEqual(p11["broken_cross_references"][0]["referenced_chapter"], "Chapter 9")

    def test_tc_cq_05b_max_2_retry_circuit_breaker_escalates_to_owner_triage(self) -> None:
        attempt1 = evaluate_repair_circuit_breaker(attempt=1, failed_checks=["ac_story_06_lineage"])
        self.assertEqual(attempt1["status"], "RETRY_4D")
        self.assertEqual(attempt1["action"], "AUTO_REPAIR")
        self.assertFalse(attempt1["escalated"])
        self.assertEqual(attempt1["retries_remaining"], 1)

        attempt2 = evaluate_repair_circuit_breaker(attempt=2, failed_checks=["ac_story_06_lineage"])
        self.assertEqual(attempt2["status"], "OWNER_TRIAGE")
        self.assertEqual(attempt2["action"], "OWNER_TRIAGE")
        self.assertTrue(attempt2["escalated"])
        self.assertTrue(attempt2["circuit_open"])
        self.assertEqual(attempt2["retries_remaining"], 0)

        breaker = RepairCircuitBreaker(max_retries=2)
        s1 = breaker.record_attempt("economy:ch04", ["active_critics"], diff_summary="Added stakes")
        self.assertEqual(s1["status"], "RETRY_4D")
        s2 = breaker.record_attempt("economy:ch04", ["active_critics"], diff_summary="Still missing date")
        self.assertEqual(s2["status"], "OWNER_TRIAGE")
        self.assertTrue(s2["escalated"])

        # Unified run_gate_check escalation at attempt >= 2
        poisoned_html = GOLDEN_ECONOMY_CHAPTER + '<p>He shouted "invented ungrounded slogan here today".</p>'
        gate = run_gate_check(
            chapter_html=poisoned_html,
            subject="economy",
            chapter_id="ch04",
            domain_profile="exam_psc",
            claims=GOLDEN_ECONOMY_CLAIMS,
            repair_attempt=2,
        )
        self.assertEqual(gate["verdict"], "OWNER_TRIAGE")
        self.assertTrue(gate["circuit_breaker"]["escalated"])

    def test_tc_cq_06_multi_domain_readiness_technical_history_economy_ca_general(self) -> None:
        # 1. Technical: broken Python snippet fails ast.parse; valid snippet passes
        broken_tech_html = """
        <article>
          <h1>Async Queues in Python</h1>
          <p>Why do bounded queues prevent memory blowups? Think of a queue like a toll booth.</p>
          <pre><code class="language-python">
def broken_worker(items):
    for item in items
        print(item)
          </code></pre>
        </article>
        """
        tech_fail = evaluate_book_readiness(broken_tech_html, domain_profile="technical", subject="python")
        self.assertFalse(tech_fail["passed"])
        self.assertEqual(tech_fail["domain_checks"]["python_code_verification"]["snippets_failed"], 1)
        self.assertEqual(tech_fail["blocking_issues"][0]["error_code"], "PYTHON_SYNTAX_ERROR")

        valid_tech_html = """
        <article>
          <h1>Async Queues in Python</h1>
          <p>Why do bounded queues prevent memory blowups? Think of a queue like a toll booth; because capacity is capped, producers slow down automatically.</p>
          <pre><code class="language-python">
def sum_positive(values):
    return sum(v for v in values if v > 0)
          </code></pre>
        </article>
        """
        tech_pass = check_python_code_blocks(valid_tech_html, require_at_least_one=True)
        self.assertTrue(tech_pass["passed"])
        self.assertEqual(tech_pass["snippets_passed"], 1)

        # 2. exam_psc modern-history: >= 99% real grounded
        history_with_fiction = """
        <article>
          <p>In 1942, the Quit India resolution was passed in Bombay.</p>
          <div class="fiction-frame" data-fiction="true">
            <p>Imagine a fictional courier running across town carrying secret letters.</p>
          </div>
        </article>
        """
        hist_fail = evaluate_book_readiness(history_with_fiction, domain_profile="exam_psc", subject="modern-history")
        self.assertFalse(hist_fail["passed"])
        self.assertEqual(hist_fail["blocking_issues"][0]["error_code"], "HISTORY_REAL_GROUNDING_BELOW_99PCT")

        # 3. exam_psc economy/polity: labelled fiction with facts inside MUST fail
        fiction_with_facts = """
        <article>
          <p>Monetary policy adjusts liquidity across banks.</p>
          <div class="fiction-frame" data-fiction="true">
            <p>[Illustrative Scenario]: A baker borrows money at 6.5% interest under Article 21 in 2024.</p>
          </div>
        </article>
        """
        eco_fail = check_labelled_fiction_isolation(fiction_with_facts, allow_labelled_fiction=True)
        self.assertFalse(eco_fail["passed"])
        self.assertEqual(eco_fail["violations"][0]["error_code"], "FACTS_INSIDE_FICTION")

        # 4. current_affairs: dated primary updates pass; undated fails
        ca_good = (
            "<article><p>In February 2026, the RBI Monetary Policy Committee and PIB released updated "
            "liquidity guidelines for FY 2025-26.</p></article>"
        )
        self.assertTrue(check_current_affairs_readiness(ca_good)["passed"])
        ca_bad = "<article><p>Recently, officials announced new rules that are currently active.</p></article>"
        self.assertFalse(check_current_affairs_readiness(ca_bad)["passed"])

        # 5. general: clean narrative passes without rigid quotas
        gen_html = (
            "<article><p>Good explanatory writing builds intuition before introducing technical terms. "
            "When readers grasp the core idea early, complex mechanisms feel natural and memorable.</p></article>"
        )
        gen_res = evaluate_book_readiness(gen_html, domain_profile="general", subject="writing")
        self.assertTrue(gen_res["passed"])
        self.assertFalse(gen_res["rigid_quotas_enforced"])

    def test_tc_cq_06b_golden_clean_chapter_passes_unified_gate_with_reports(self) -> None:
        res = run_gate_check(
            chapter_html=GOLDEN_ECONOMY_CHAPTER,
            subject="economy",
            chapter_id="ch01",
            domain_profile="exam_psc",
            claims=GOLDEN_ECONOMY_CLAIMS,
            source_chunks=[{"chunk_id": "SRC-01", "text": "Completely distinct archival background paragraph."}],
            known_chapter_ids=["ch01", "ch02"],
            repair_attempt=0,
        )
        self.assertTrue(res["passed"])
        self.assertEqual(res["verdict"], "PASS")
        self.assertEqual(res["quarantine_status"], "CLEAN")
        self.assertEqual(res["implementation"]["status"], "PASS")
        self.assertEqual(res["testing"]["status"], "PASS")
        self.assertEqual(res["testing"]["failed_count"], 0)
        self.assertEqual(res["validation"]["status"], "PASS")
        self.assertFalse(res["validation"]["owner_gate_auto_approved"])
        self.assertIsInstance(res["suggestions"], list)
        self.assertEqual(res["suggestions"], [])

    def test_zero_unicode_en_and_em_dashes_across_created_files(self) -> None:
        files_to_check = [
            STEP3_DIR / "__init__.py",
            STEP3_DIR / "book_readiness_v2.py",
            STEP3_DIR / "quality_gate.py",
            Path(__file__).resolve(),
        ]
        for path in files_to_check:
            content = path.read_text(encoding="utf-8")
            self.assertNotIn("\u2013", content, f"U+2013 found in {path}")
            self.assertNotIn("\u2014", content, f"U+2014 found in {path}")


if __name__ == "__main__":
    unittest.main()
