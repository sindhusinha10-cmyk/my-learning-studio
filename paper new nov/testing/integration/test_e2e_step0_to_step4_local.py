#!/usr/bin/env python3
"""End-to-end local integration test suite for Step 0 through Step 4.

Runs 100% locally in temporary directories using Python stdlib only (no pytest
CLI required). Verifies:
  1. Step 0 incremental subject amend, idempotency, pages.json repair, and
     SHA-256 modification detection.
  2. Step 1 incremental rebuild, gap_notification.json generation across
     technical, non-technical, and exam/PSC subjects, and strict Owner gate
     preservation (is_accepted_toc is False, PENDING_M4_REVIEW).
  3. Step 3 Pass 2 visual showcase planning, 4-tier _render_visual_showcase
     output (@media print CSS, .sr-only text twin, <figcaption class="svg-story">,
     sanitized SVG with zero <script> tags), and 8-dimension comprehensive depth.
  4. Step 4 step_critic advisory checks and visual_options curation modes
     (approve_ai_proposal, edit_spec, reideate, pick).

Zero U+2013 (en-dash) and zero U+2014 (em-dash) characters appear in this file.
"""

from __future__ import annotations

import json
import sys
import tempfile
import types
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
NOV_ROOT = TESTS_DIR.parents[1]
REPO_ROOT = NOV_ROOT.parent

for _p in (
    str(REPO_ROOT),
    str(REPO_ROOT / "tools"),
    str(NOV_ROOT),
    str(NOV_ROOT / "step0"),
    str(NOV_ROOT / "step1"),
    str(NOV_ROOT / "step3"),
    str(NOV_ROOT / "step4"),
):
    if _p not in sys.path:
        sys.path.insert(0, _p)

try:
    import explanation_scorer as _existing_scorer  # noqa: F401
except ImportError:
    _stub = types.ModuleType("explanation_scorer")
    _stub.score_explanation = lambda text, context=None: {"overall": 85.0}
    _stub.generate_report = lambda scores: "Deterministic local stub report"
    sys.modules["explanation_scorer"] = _stub

import amend_step0_and_step1 as amend_cli
import book_index_loader
import gap_notifications
import step_critic
import visual_options
import writer


def _write_sample_book(repo: Path, subject: str, book_id: str, markdown_text: str) -> Path:
    book_dir = repo / "work" / "subjects" / subject / "books" / book_id
    book_dir.mkdir(parents=True, exist_ok=True)
    md_path = book_dir / "book.md"
    md_path.write_text(markdown_text, encoding="utf-8")
    return md_path


def test_step0_incremental_amend_idempotency_and_sha256():
    """Step 0 amend_subject_books adds, skips unchanged, and detects SHA-256 edits."""
    with tempfile.TemporaryDirectory(prefix="e2e_step0_") as tmp:
        tmp_repo = Path(tmp)
        tmp_nov = tmp_repo / "paper new nov"
        idx_path = tmp_nov / "runtime" / "step0" / "book_md_index.json"

        md_v1 = (
            "<!-- page: 1 -->\n"
            "# Chapter 1: Distributed Consensus Basics\n\n"
            "Raft splits consensus into leader election and log replication.\n\n"
            "<!-- page: 2 -->\n"
            "# Chapter 2: Replication Safety\n\n"
            "Committed entries are durable across majority quorums.\n"
        )
        md_path = _write_sample_book(tmp_repo, "distributed-systems", "raft_primer", md_v1)

        # First run: adds book and repairs missing pages.json
        r1 = book_index_loader.amend_subject_books(
            "distributed-systems",
            repo_root=tmp_repo,
            nov_root=tmp_nov,
            index_path=idx_path,
        )
        assert r1["ok"] is True
        assert r1["added"] == ["raft_primer"]
        assert r1["updated"] == []
        assert r1["unchanged"] == []
        assert r1["pages_repaired"] == 1
        assert (md_path.parent / "pages.json").is_file()
        assert idx_path.is_file()

        idx_v1 = json.loads(idx_path.read_text(encoding="utf-8"))
        sha_v1 = idx_v1["books"][0]["md_sha256"]
        assert isinstance(sha_v1, str) and len(sha_v1) == 64

        # Second run without changes: strictly idempotent
        r2 = book_index_loader.amend_subject_books(
            "distributed-systems",
            repo_root=tmp_repo,
            nov_root=tmp_nov,
            index_path=idx_path,
        )
        assert r2["ok"] is True
        assert r2["added"] == []
        assert r2["updated"] == []
        assert r2["unchanged"] == ["raft_primer"]
        assert r2["pages_repaired"] == 0

        # Third run after editing book.md: SHA-256 change triggers update
        md_v2 = md_v1 + "\n<!-- page: 3 -->\n# Chapter 3: Membership Changes\n\nJoint consensus prevents split-brain.\n"
        md_path.write_text(md_v2, encoding="utf-8")
        (md_path.parent / "pages.json").unlink()

        r3 = book_index_loader.amend_subject_books(
            "distributed-systems",
            repo_root=tmp_repo,
            nov_root=tmp_nov,
            index_path=idx_path,
        )
        assert r3["ok"] is True
        assert r3["added"] == []
        assert r3["updated"] == ["raft_primer"]
        assert r3["unchanged"] == []
        assert r3["pages_repaired"] == 1

        idx_v2 = json.loads(idx_path.read_text(encoding="utf-8"))
        sha_v2 = idx_v2["books"][0]["md_sha256"]
        assert sha_v2 != sha_v1

        # Amending a second subject preserves the first subject in book_md_index.json
        _write_sample_book(
            tmp_repo,
            "world-literature",
            "renaissance_notes",
            "<!-- page: 1 -->\n# Chapter 1: Elizabethan Stagecraft\n\nOpen-air amphitheaters shaped dramatic structure.\n",
        )
        r4 = book_index_loader.amend_subject_books(
            "world-literature",
            repo_root=tmp_repo,
            nov_root=tmp_nov,
            index_path=idx_path,
        )
        assert r4["ok"] is True
        assert r4["added"] == ["renaissance_notes"]
        assert r4["total_index_books"] == 2


def test_step1_rebuild_gap_notifications_and_owner_gate_preservation():
    """Step 1 rebuild creates gap_notification.json across domains and never accepts Owner gates."""
    with tempfile.TemporaryDirectory(prefix="e2e_step1_") as tmp:
        tmp_repo = Path(tmp)
        tmp_nov = tmp_repo / "paper new nov"
        idx_path = tmp_nov / "runtime" / "step0" / "book_md_index.json"

        sample_md = (
            "<!-- page: 1 -->\n"
            "# Chapter 1: Early Constitutional Reforms\n\n"
            "The Regulating Act of 1773 and Charter Act of 1833 reshaped administration.\n\n"
            "<!-- page: 2 -->\n"
            "# Chapter 2: Administrative Structure\n\n"
            "Provincial councils evolved across successive statutory acts.\n"
        )
        _write_sample_book(tmp_repo, "modern-history", "mh_sample_01", sample_md)

        report = amend_cli.amend_step0_and_step1(
            "modern-history",
            repo_root=tmp_repo,
            nov_root=tmp_nov,
            index_path=idx_path,
            run_step1=True,
            validate=True,
        )
        assert report["ok"] is True
        assert report["step0"]["added"] == ["mh_sample_01"]

        # Owner gate MUST remain unaccepted
        assert report["step1"]["is_accepted_toc"] is False
        assert report["step1"]["acceptance_status"] == "PENDING_M4_REVIEW"

        s1_dir = tmp_nov / "runtime" / "step1" / "modern-history"
        skeleton_path = s1_dir / "skeleton.json"
        gn_path = s1_dir / "gap_notification.json"
        assert skeleton_path.is_file()
        assert gn_path.is_file()

        skeleton = json.loads(skeleton_path.read_text(encoding="utf-8"))
        assert skeleton["is_accepted_toc"] is False
        assert skeleton["acceptance_status"] == "PENDING_M4_REVIEW"
        assert skeleton["step2_status"] == "HELD"
        assert skeleton["step3_status"] == "HELD_STEP3"
        assert "HELD_STEP2" in skeleton["holds"]
        assert "HELD_STEP3" in skeleton["holds"]

        gn_disk = json.loads(gn_path.read_text(encoding="utf-8"))
        assert gn_disk["schema"] == "step1.gap_notification.v1"
        assert gn_disk["blocking"] is False
        assert gn_disk["subject"] == "modern-history"

    # Verify domain-specific gap_notification behavior across all 3 universal domains
    tech_cov = {
        "syllabus": {"title": "Cloud & Distributed Systems Reference"},
        "totals": {"units": 4, "covered_real": 2, "partial": 1, "gap": 1, "topic_coverage_pct": 50.0},
        "rows": [
            {"topic": "Kubernetes Networking", "subtopic": "CNI packet routing", "status": "GAP"},
            {"topic": "Consensus Algorithms", "subtopic": "Paxos vs Raft", "status": "PARTIAL"},
            {"topic": "Storage Engines", "subtopic": "LSM Trees", "status": "COVERED"},
        ],
    }
    tech_notice = gap_notifications.build_gap_notification("cloud-engineering", tech_cov)
    assert tech_notice["domain_type"] == "technical"
    assert tech_notice["has_gaps"] is True
    assert tech_notice["blocking"] is False
    assert "POST /api/step0/amend-subject" in tech_notice["assisted_research_prompt"]
    assert "manual review" in tech_notice["assisted_research_prompt"]

    nontech_cov = {
        "syllabus": {"title": "World Literature & Rhetoric"},
        "totals": {"units": 3, "covered_real": 2, "partial": 0, "gap": 1, "topic_coverage_pct": 66.7},
        "rows": [
            {"topic": "Renaissance Drama", "subtopic": "Blank verse structure", "status": "GAP"},
        ],
    }
    nontech_notice = gap_notifications.build_gap_notification("world-literature", nontech_cov)
    assert nontech_notice["domain_type"] == "general"
    assert nontech_notice["has_gaps"] is True
    assert nontech_notice["blocking"] is False
    assert "Renaissance Drama" in nontech_notice["assisted_research_prompt"]

    psc_cov = {
        "syllabus": {"title": "MPPSC State Service Mains Paper II"},
        "totals": {"units": 5, "covered_real": 3, "partial": 1, "gap": 1, "topic_coverage_pct": 60.0},
        "rows": [
            {"topic": "Madhya Pradesh Governance", "subtopic": "PESA Act implementation", "status": "GAP"},
            {"topic": "State Reorganization", "subtopic": "1956 district merger", "status": "PARTIAL"},
        ],
    }
    psc_notice = gap_notifications.build_gap_notification("mppsc-polity", psc_cov)
    assert psc_notice["domain_type"] == "exam_psc"
    assert psc_notice["has_gaps"] is True
    assert psc_notice["blocking"] is False
    assert "PSC" in psc_notice["user_message"]

    # Zero-gap subject stays non-blocking with empty research prompt
    complete_cov = {
        "totals": {"units": 2, "covered_real": 2, "partial": 0, "gap": 0, "topic_coverage_pct": 100.0},
        "rows": [{"topic": "Core Basics", "subtopic": "Intro", "status": "COVERED"}],
    }
    clean_notice = gap_notifications.build_gap_notification("python-basics", complete_cov)
    assert clean_notice["has_gaps"] is False
    assert clean_notice["blocking"] is False
    assert clean_notice["assisted_research_prompt"] == ""


def test_step3_visual_showcases_and_comprehensive_depth():
    """Step 3 plans showcases, renders all 4 tiers safely, and audits 8 depth dimensions."""
    chapter = {
        "chapter_id": "mp_reorg_ch1",
        "title": "Reorganization of Madhya Pradesh Districts (1956 to 2023)",
        "sections": [
            {
                "type": "text",
                "title": "Geographic and Chronological Evolution",
                "content": (
                    "Between 1956, 1972, 1998, 2000, and 2023, the administrative map of Madhya Pradesh "
                    "reorganized multiple districts, divisions, river basins, and state borders across the plateau."
                ),
            }
        ],
    }

    # Pass 2 deterministic planner (include_ai=False)
    proposals = writer.plan_visual_showcases(chapter, include_ai=False)
    assert isinstance(proposals, list) and len(proposals) >= 1
    for prop in proposals:
        assert prop["type"] == "visual_showcase"
        assert prop["tier"] in writer.VISUAL_SHOWCASE_TIERS

    # Render all 4 tiers and verify sanitization, accessibility, and story caption
    tier_samples = [
        {
            "type": "visual_showcase",
            "tier": "bespoke_svg",
            "title": "Federal Division Flow \u2014 Sanitization Test",
            "story": "First sentence explains the structure. Second sentence highlights the outcome.",
            "svg_content": (
                '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 120" onload="evil()">'
                "<script>alert('xss')</script>"
                '<rect x="10" y="10" width="380" height="100" fill="#eef2ff"/>'
                "</svg>"
            ),
        },
        {
            "type": "visual_showcase",
            "tier": "data_bound_map",
            "title": "District Lineage Map",
            "story": "This map traces boundary shifts over decades. It connects geography to governance.",
            "milestones": [{"year": 1956, "label": "43 districts"}, {"year": 2000, "label": "45 districts"}],
        },
        {
            "type": "visual_showcase",
            "tier": "raster_6part_brief",
            "title": "Historic Assembly Brief",
            "story": "The brief specifies a text-free period illustration. It grounds institutional memory.",
            "placement_trigger": "Opening of institutional history section",
            "narrative_gap_solved": "Visualizes chamber seating arrangement",
            "visual_composition": "Wide interior view with wooden benches and daylight, zero text",
            "declarative_caption": "Delegates convene in the 1956 legislative chamber.",
            "companion_svg_pairing": "Paired with constitutional flowchart SVG",
            "historical_accuracy_note": "Based on 1956 archival assembly records",
        },
        {
            "type": "visual_showcase",
            "tier": "interactive_spec",
            "title": "Timeline Slider Spec",
            "story": "Learners step across milestones interactively on screen. Print falls back to static SVG.",
            "interactive_spec": {"controls": ["milestone_slider"], "fallback": "static_svg"},
        },
    ]

    for sample in tier_samples:
        rendered = writer._render_visual_showcase(sample)
        assert "<svg" in rendered
        assert 'class="sr-only"' in rendered
        assert '<figcaption class="svg-story"' in rendered
        assert "\u2013" not in rendered and "\u2014" not in rendered
        assert "onload=" not in rendered.lower()
        assert "alert(" not in rendered
        if sample["tier"] != "interactive_spec":
            assert "<script" not in rendered.lower()
        else:
            # interactive_spec uses only a non-executable application/json data tag
            assert 'type="application/json"' in rendered

    # Full HTML output check for @media print, .sr-only, <figcaption class="svg-story">, zero <script>
    chapter_with_svg = {
        "chapter_id": "ch_print_check",
        "title": "Print Safe Chapter",
        "sections": [tier_samples[0], tier_samples[1]],
    }
    full_html = writer._chapter_html(chapter_with_svg)
    assert "@media print" in full_html
    assert ".sr-only" in full_html
    assert '<figcaption class="svg-story"' in full_html
    assert "<script" not in full_html.lower()

    # 8-Dimension Comprehensive Depth audit
    thin_depth = writer.assess_comprehensive_depth({
        "title": "Short Note",
        "sections": [{"type": "text", "content": "A brief introductory sentence."}],
    })
    assert thin_depth["total_dimensions"] == 8
    assert len(thin_depth["missing"]) >= 6
    assert thin_depth["coverage_pct"] < 100.0

    rich_depth = writer.assess_comprehensive_depth({
        "title": "Comprehensive Federal Water Governance Analysis",
        "sections": [
            {
                "type": "text",
                "content": (
                    "Under Article 262 and the 1956 Act, the project budget reached 44605 crore across 12 districts. "
                    "Historically, the origin and background context began with prior basin treaties. "
                    "The gravity canal mechanism operates through a staged reservoir workflow. "
                    "Policy decision trade-offs weighed ecological alternatives against irrigation choices. "
                    "An often overlooked structural bottleneck is the downstream sediment lag. "
                    "The expert committee study and commission report documented key research findings. "
                    "The project carries multi-dimensional economic, ecological, federal, and strategic impacts. "
                    "These facts connect directly to constitutional federalism principles and core syllabus concepts."
                ),
            }
        ],
    })
    assert rich_depth["total_dimensions"] == 8
    assert rich_depth["missing"] == []
    assert len(rich_depth["covered"]) == 8
    assert rich_depth["coverage_pct"] == 100.0


def test_step4_critic_and_visual_options_curation():
    """Step 4 step_critic remains advisory and visual_options persists all curation modes."""
    # 1. step_critic: flag missing visuals, missing depth, and banned template token
    bad_results = [
        {
            "result_summary": {
                "content": (
                    "Between 1956, 1972, 1998, and 2023, the district boundary, river basin, "
                    "and plateau corridor shifted across every decade in this phase-trigger outline "
                    "with additional descriptive filler prose exceeding one hundred twenty characters."
                )
            }
        }
    ]
    bad_crit = step_critic.criticize("modern-history", 3, bad_results)
    assert bad_crit["schema_version"] == "step4.step_critic.v1"
    bad_ids = {i["id"] for i in bad_crit["issues"]}
    assert "CRIT-TEMPLATE" in bad_ids
    assert "CRIT-VISUAL-SPATIAL" in bad_ids
    assert "CRIT-VISUAL-CHRONO" in bad_ids
    assert "CRIT-DEPTH-DECISION" in bad_ids
    assert "CRIT-DEPTH-IMPACTS" in bad_ids
    assert "CRIT-DEPTH-CONCEPTS" in bad_ids
    assert "never approves Owner gates" in bad_crit["note"]

    # 2. step_critic: clean content passes deterministic & visual/depth checks
    good_results = [
        {
            "result_summary": {
                "content": (
                    "<svg aria-label='Map'></svg><div class='sr-only'>Accessible text twin</div> "
                    "The commission study weighed key decision trade-offs, traced federal economic and "
                    "ecological impacts, and linked Article 262 back to constitutional federalism principles."
                )
            }
        }
    ]
    good_crit = step_critic.criticize("modern-history", 3, good_results)
    good_ids = {i["id"] for i in good_crit["issues"]}
    for must_pass in (
        "CRIT-TEMPLATE",
        "CRIT-NOFAKE",
        "CRIT-SVG",
        "CRIT-VISUAL-SPATIAL",
        "CRIT-VISUAL-CHRONO",
        "CRIT-DEPTH-DECISION",
        "CRIT-DEPTH-IMPACTS",
        "CRIT-DEPTH-CONCEPTS",
    ):
        assert must_pass not in good_ids

    # 3. visual_options curation modes in an isolated temp runtime directory
    orig_project = visual_options.PROJECT
    orig_step4 = visual_options.STEP4_DIR
    orig_cands = visual_options.CANDIDATES_PATH
    orig_decs = visual_options.DECISIONS_PATH
    try:
        with tempfile.TemporaryDirectory(prefix="e2e_step4_") as tmp:
            tmp_proj = Path(tmp)
            visual_options.PROJECT = tmp_proj
            visual_options.STEP4_DIR = tmp_proj / "runtime" / "step4"
            visual_options.CANDIDATES_PATH = visual_options.STEP4_DIR / "visual_candidates.json"
            visual_options.DECISIONS_PATH = visual_options.STEP4_DIR / "visual_decisions.json"

            topic = "topic_01_federalism"
            defaults = visual_options.get_visual_candidates(topic)
            assert len(defaults) == 3

            # Mode 1: pick
            d_pick = visual_options.select_visual_options(
                topic,
                selected_ids=[defaults[0]["id"]],
                comment="Cleanest layout",
                mode="pick",
            )
            assert d_pick["mode"] == "pick"
            assert d_pick["selected_ids"] == [defaults[0]["id"]]
            assert visual_options.get_decision(topic)["mode"] == "pick"

            # Mode 2: approve_ai_proposal (attaching a new AI proposal spec)
            d_approve = visual_options.select_visual_options(
                topic,
                selected_ids=None,
                comment="Approve AI map proposal",
                mode="approve_ai_proposal",
                proposal_id="ai-map-01",
                tier="data_bound_map",
                edited_spec={
                    "title": "Federal River Basin Map",
                    "caption": "Verified 1956 to 2024 lineage.",
                },
            )
            assert d_approve["mode"] == "approve_ai_proposal"
            assert d_approve["status"] == "approved_ai_proposal"
            assert d_approve["proposal_id"] == "ai-map-01"

            # Mode 3: edit_spec (validates tier and strips forbidden dashes)
            d_edit = visual_options.select_visual_options(
                topic,
                selected_ids=["ai-map-01"],
                comment="Refine caption",
                mode="edit_spec",
                proposal_id="ai-map-01",
                tier="bespoke_svg",
                edited_spec={
                    "title": "Refined Map \u2014 Print Safe",
                    "caption": "Updated 1956\u20132024 labels.",
                },
            )
            assert d_edit["mode"] == "edit_spec"
            assert d_edit["status"] == "spec_edited"
            assert "\u2014" not in d_edit["edited_spec"]["title"]
            assert "\u2013" not in d_edit["edited_spec"]["caption"]

            # Mode 4: reideate (stages new candidate SVG on disk)
            d_reideate = visual_options.select_visual_options(
                topic,
                selected_ids=None,
                comment="",
                mode="reideate",
                reideate_prompt="Create a clean three-stage causal diagram for federal dispute resolution",
                tier="interactive_spec",
            )
            assert d_reideate["mode"] == "reideate"
            assert d_reideate["status"] == "reideation_staged"
            new_cand = d_reideate["new_candidate"]
            assert new_cand["tier"] == "interactive_spec"
            assert (tmp_proj / new_cand["src"]).is_file()
    finally:
        visual_options.PROJECT = orig_project
        visual_options.STEP4_DIR = orig_step4
        visual_options.CANDIDATES_PATH = orig_cands
        visual_options.DECISIONS_PATH = orig_decs


ALL_TESTS = [
    test_step0_incremental_amend_idempotency_and_sha256,
    test_step1_rebuild_gap_notifications_and_owner_gate_preservation,
    test_step3_visual_showcases_and_comprehensive_depth,
    test_step4_critic_and_visual_options_curation,
]


def main() -> int:
    passed = 0
    failed = 0
    for fn in ALL_TESTS:
        try:
            fn()
            print(f"PASS: {fn.__name__}")
            passed += 1
        except Exception as exc:
            print(f"FAIL: {fn.__name__}: {exc}")
            failed += 1
    print(f"SUMMARY: {passed}/{len(ALL_TESTS)} passed, {failed} failed")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
