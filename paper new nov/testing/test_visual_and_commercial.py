"""
testing/test_visual_and_commercial.py: Comprehensive unittest suite for
Phase 2/3 Visual SVG Engine, 2-Layer Map Composer, Optional Annotated Image Frame,
Commercial Media Gates, 5B-Preflight Validator, P15 Errata Patcher, and
Read-Only Animation Story Seed Exporter.
"""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

PAPER_DIR = Path(__file__).resolve().parents[1]
STEP4_DIR = PAPER_DIR / "step4"
if str(STEP4_DIR) not in sys.path:
    sys.path.insert(0, str(STEP4_DIR))

from visual_svg_engine import (  # noqa: E402
    MIN_FONT_PX,
    PALETTE_BG,
    PALETTE_INK,
    SUPPORTED_DIAGRAM_TYPES,
    compile_exam_companion_infographic,
    compile_visual_spec,
    compose_annotated_image_frame,
    compose_two_layer_map,
    inspect_svg_font_floor,
    sanitize_svg,
)
from commercial_release import (  # noqa: E402
    apply_errata_patch,
    evaluate_media_gates,
    export_story_seed,
    record_manual_owner_signoff,
    run_5b_preflight,
    validate_commercial_media_license,
    validate_image_quality,
    validate_media_disclosure,
)


class TestVisualSVGEngine(unittest.TestCase):
    def test_deterministic_compilation_all_six_diagram_types(self) -> None:
        specs = {
            "timeline": {
                "diagram_type": "timeline",
                "title": "1857 Uprising Key Milestones",
                "events": [
                    {"date": "May 1857", "label": "Meerut Outbreak", "detail": "Sepoys march to Delhi."},
                    {"date": "Jun 1857", "label": "Jhansi & Central India", "detail": "Rani Lakshmibai leads defense."},
                    {"date": "Nov 1858", "label": "Crown Takeover", "detail": "Government of India Act 1858 enacted."},
                ],
            },
            "before_after_diff": {
                "diagram_type": "before_after_diff",
                "title": "Company Rule vs Crown Rule (1858)",
                "before_label": "Before 1858 (EIC)",
                "after_label": "After 1858 (Crown)",
                "rows": [
                    {"dimension": "Executive", "before": "Governor-General of India", "after": "Viceroy representing Crown"},
                    {"dimension": "Oversight", "before": "Board of Control & Court of Directors", "after": "Secretary of State for India"},
                ],
            },
            "fact_relation_web": {
                "diagram_type": "fact_relation_web",
                "title": "RBI Monetary Policy Instruments",
                "center": "Repo Rate",
                "facts": [
                    {"label": "Bank Borrowing Cost", "relation": "raises"},
                    {"label": "Credit Growth", "relation": "cools"},
                    {"label": "CPI Inflation", "relation": "anchors"},
                ],
            },
            "power_web": {
                "diagram_type": "power_web",
                "title": "18th Century Deccan Power Web",
                "actors": [
                    {"id": "maratha", "label": "Maratha Confederacy", "role": "Peshwa & Sardars"},
                    {"id": "nizam", "label": "Nizam of Hyderabad", "role": "Deccan Subahdar"},
                    {"id": "eic", "label": "East India Company", "role": "Commercial & Military Power"},
                ],
                "edges": [
                    {"from": "maratha", "to": "nizam", "kind": "rivalry", "label": "Chauth conflict"},
                    {"from": "eic", "to": "nizam", "kind": "alliance", "label": "Subsidiary Alliance 1798"},
                ],
            },
            "domino_chain": {
                "diagram_type": "domino_chain",
                "title": "1991 BoP Crisis Domino Chain",
                "steps": [
                    {"stage": "Trigger", "label": "Gulf War Oil Spike", "effect": "Import bill surged"},
                    {"stage": "Shock", "label": "Forex Drop", "effect": "Reserves fell to ~2 weeks of imports"},
                    {"stage": "Policy", "label": "LPG Reforms 1991", "effect": "Delicensing & tariff cuts"},
                ],
            },
            "decision_tree": {
                "diagram_type": "decision_tree",
                "title": "Money Bill Test (Article 110)",
                "root": {
                    "question": "Contains ONLY Article 110(1) matters?",
                    "branches": [
                        {"condition": "YES", "outcome": "Speaker certifies as Money Bill; Rajya Sabha has 14 days."},
                        {"condition": "NO", "outcome": "Financial Bill (Art 117) or Ordinary Bill; normal passage."},
                    ],
                },
            },
        }

        self.assertEqual(set(specs.keys()), set(SUPPORTED_DIAGRAM_TYPES))
        for dtype, spec in specs.items():
            res1 = compile_visual_spec(spec)
            res2 = compile_visual_spec(spec)
            # Byte-for-byte determinism
            self.assertEqual(res1["svg"], res2["svg"], f"Non-deterministic SVG for {dtype}")
            self.assertIn(PALETTE_BG, res1["svg"])
            self.assertIn(PALETTE_INK, res1["svg"])
            self.assertIn('data-step="1"', res1["svg"])
            self.assertGreaterEqual(res1["step_count"], 2)
            self.assertTrue(res1["font_floor_check"]["passed"], f"Font floor violation in {dtype}")
            self.assertGreaterEqual(res1["font_floor_check"]["min_found_px"], MIN_FONT_PX)
            self.assertNotIn("\u2013", res1["svg"])
            self.assertNotIn("\u2014", res1["svg"])

    def test_svg_xss_sanitization(self) -> None:
        malicious = (
            '<svg xmlns="http://www.w3.org/2000/svg" onload="alert(1)">'
            "<script>alert('xss')</script>"
            '<a xlink:href="javascript:alert(2)" onclick="evil()">'
            '<rect width="100" height="100" onmouseover="steal()" style="fill:url(javascript:bad())"/>'
            "</a>"
            '<image href="javascript:alert(3)" onerror="boom()"/>'
            "<text font-size=\"12px\">Safe Text \u2014 Cleaned</text>"
            "</svg>"
        )
        cleaned = sanitize_svg(malicious)
        self.assertNotIn("<script", cleaned.lower())
        self.assertNotIn("onload=", cleaned.lower())
        self.assertNotIn("onclick=", cleaned.lower())
        self.assertNotIn("onmouseover=", cleaned.lower())
        self.assertNotIn("onerror=", cleaned.lower())
        self.assertNotIn("javascript:", cleaned.lower())
        self.assertNotIn("\u2014", cleaned)
        self.assertIn("Safe Text - Cleaned", cleaned)

        # Also verify inspect_svg_font_floor catches < 12px fonts
        small_font_svg = '<svg><text font-size="9px">Tiny</text></svg>'
        audit = inspect_svg_font_floor(small_font_svg, min_px=12)
        self.assertFalse(audit["passed"])
        self.assertEqual(len(audit["violations"]), 1)

    def test_auto_split_mega_infographics(self) -> None:
        facts = [{"label": f"Fact {i}: Key MPPSC detail", "relation": f"link {i}"} for i in range(1, 15)]
        res = compile_exam_companion_infographic(
            {
                "id": "mp_rivers_companion",
                "title": "Madhya Pradesh River Systems",
                "center": "MP Rivers",
                "facts": facts,
            },
            max_facts_per_panel=8,
        )
        self.assertTrue(res["auto_split"])
        self.assertEqual(res["total_parts"], 2)
        self.assertEqual(len(res["panels"]), 2)

        p1, p2 = res["panels"]
        self.assertEqual(p1["panel_id"], "mp_rivers_companion_part1")
        self.assertIsNone(p1["linked_prev_id"])
        self.assertEqual(p1["linked_next_id"], "mp_rivers_companion_part2")
        self.assertEqual(p1["fact_count"], 8)
        self.assertTrue(p1["font_floor_check"]["passed"])
        self.assertIn("Part 1 of 2", p1["svg"])

        self.assertEqual(p2["panel_id"], "mp_rivers_companion_part2")
        self.assertEqual(p2["linked_prev_id"], "mp_rivers_companion_part1")
        self.assertIsNone(p2["linked_next_id"])
        self.assertEqual(p2["fact_count"], 6)
        self.assertTrue(p2["font_floor_check"]["passed"])
        self.assertIn("Part 2 of 2", p2["svg"])

    def test_two_layer_svg_map_composer(self) -> None:
        base_map = (
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 640" onload="bad()">'
            '<path id="mp-outline" d="M 100 200 L 500 200 L 500 450 L 100 450 Z" fill="#EFECE6" stroke="#1E293B"/>'
            "</svg>"
        )
        overlay = {
            "title": "Narmada Valley & Key Trade Routes",
            "shaded_regions": [
                {"region_id": "malwa", "x": 150, "y": 240, "width": 120, "height": 60, "label": "Malwa", "label_x": 210, "label_y": 274}
            ],
            "route_arrows": [
                {"x1": 210, "y1": 270, "x2": 420, "y2": 320, "label": "Dakshinapatha Link"}
            ],
            "dated_pins": [
                {"x": 420, "y": 320, "date": "1857", "label": "Jabalpur Cantonment"}
            ],
            "callout_labels": [
                {"x": 540, "y": 250, "target_x": 420, "target_y": 320, "text": "Narmada Rift Valley"}
            ],
            "legend": [
                {"label": "Malwa Plateau", "color": "#CCFBF1"},
                {"label": "Historical Route", "color": "#B45309"},
            ],
        }
        composed = compose_two_layer_map(base_map, overlay)
        svg = composed["svg"]
        self.assertEqual(composed["step_count"], 5)
        self.assertEqual(
            composed["layers_present"],
            ["shaded_regions", "route_arrows", "dated_pins", "callout_labels", "legend"],
        )
        self.assertIn('data-layer="base-map"', svg)
        self.assertIn('data-step="1" data-layer="shaded_regions"', svg)
        self.assertIn('data-step="2" data-layer="route_arrows"', svg)
        self.assertIn('data-step="3" data-layer="dated_pins"', svg)
        self.assertIn('data-step="4" data-layer="callout_labels"', svg)
        self.assertIn('data-step="5" data-layer="legend"', svg)
        self.assertNotIn("onload=", svg.lower())
        self.assertTrue(composed["font_floor_check"]["passed"])

    def test_optional_annotated_image_overlay_frame(self) -> None:
        # Without annotations -> optional, never forced
        plain_res = compose_annotated_image_frame(
            {
                "href": "assets/sanchi_stupa.jpg",
                "source_type": "ARCHIVAL",
                "provenance_text": "Public Domain - ASI Archive 1912",
            },
            annotations=[],
        )
        self.assertFalse(plain_res["wrapped"])
        self.assertIsNone(plain_res["svg"])

        # With annotations -> wrapped with callout pins + mandatory provenance/AI-disclosure bar
        ai_res = compose_annotated_image_frame(
            {
                "title": "Reconstructed Mauryan Guild Hall",
                "href": "assets/mauryan_guild.png",
                "source_type": "AI_GENERATED_IMAGINATION",
                "disclosure_text": "AI-Generated Illustration (Fictional visual reconstruction; not a real photograph).",
                "provenance_text": "Studio Visual Lane 2",
            },
            annotations=[
                {"x": 140, "y": 120, "target_x": 260, "target_y": 210, "label": "Timber Pillared Hall"},
                {"x": 480, "y": 140, "target_x": 420, "target_y": 260, "label": "Stone Plinth Base"},
            ],
        )
        self.assertTrue(ai_res["wrapped"])
        self.assertEqual(ai_res["step_count"], 2)
        self.assertIn('data-layer="provenance-disclosure-bar"', ai_res["svg"])
        self.assertIn("AI-Generated Illustration", ai_res["svg"])
        self.assertTrue(ai_res["font_floor_check"]["passed"])

        # Missing AI disclosure -> ValueError
        with self.assertRaises(ValueError):
            compose_annotated_image_frame(
                {
                    "href": "assets/ai_scene.png",
                    "source_type": "AI_GENERATED_IMAGINATION",
                    "disclosure_text": "",
                },
                annotations=[{"x": 100, "y": 100, "label": "Pin"}],
            )


class TestCommercialReleaseAndPreflight(unittest.TestCase):
    def test_crit_comm_lic_rejects_cc_by_nc_unknown_and_watermarks(self) -> None:
        cc_by_nc = {
            "asset_id": "img_nc",
            "source_type": "ARCHIVAL",
            "license": "CC-BY-NC-4.0",
            "width_px": 1600,
            "dpi": 300,
        }
        res_nc = validate_commercial_media_license(cc_by_nc)
        self.assertFalse(res_nc["passed"])
        self.assertTrue(any("CC-BY-NC" in r for r in res_nc["reasons"]))

        unknown_lic = {
            "asset_id": "img_unk",
            "source_type": "ARCHIVAL",
            "license": "UNKNOWN",
        }
        self.assertFalse(validate_commercial_media_license(unknown_lic)["passed"])

        stock_watermark = {
            "asset_id": "img_stock",
            "source_type": "ARCHIVAL",
            "license": "CC-BY-4.0",
            "source": "Shutterstock editorial preview",
            "has_third_party_watermark": True,
        }
        res_wm = validate_commercial_media_license(stock_watermark)
        self.assertFalse(res_wm["passed"])
        self.assertTrue(any("Never crop copyrighted logos" in r for r in res_wm["reasons"]))

        crop_attempt = {
            "asset_id": "img_crop_logo",
            "source_type": "ARCHIVAL",
            "license": "Public Domain",
            "crop_to_hide_logo": True,
        }
        self.assertFalse(validate_commercial_media_license(crop_attempt)["passed"])

        # Allowed commercial assets
        for good_asset in (
            {"asset_id": "pd_1", "source_type": "ARCHIVAL", "license": "Public Domain", "width_px": 1200, "dpi": 300},
            {"asset_id": "cc0_1", "source_type": "ARCHIVAL", "license": "CC0", "width_px": 1000, "dpi": 300},
            {"asset_id": "ccby_1", "source_type": "ARCHIVAL", "license": "CC-BY-4.0", "width_px": 1200, "dpi": 300},
            {
                "asset_id": "ccbysa_1",
                "source_type": "ARCHIVAL",
                "license": "CC-BY-SA-4.0",
                "attribution": "Wikimedia Commons / Author",
                "width_px": 1200,
                "dpi": 300,
            },
            {"asset_id": "svg_1", "source_type": "DATA_SVG"},
            {
                "asset_id": "ai_1",
                "source_type": "AI_GENERATED_IMAGINATION",
                "disclosure_text": "AI-Generated Illustration (Fictional reconstruction).",
                "width_px": 1400,
                "dpi": 300,
            },
        ):
            ev = evaluate_media_gates(good_asset, edition="both")
            self.assertTrue(ev["passed"], f"Expected pass for {good_asset['asset_id']}: {ev['reasons']}")

    def test_crit_media_disc_and_crit_img_qual(self) -> None:
        ai_missing_disc = {
            "asset_id": "ai_bad",
            "source_type": "AI_GENERATED_IMAGINATION",
            "disclosure_text": "",
            "width_px": 1600,
            "dpi": 300,
        }
        self.assertFalse(validate_media_disclosure(ai_missing_disc)["passed"])

        low_res_digital = {
            "asset_id": "low_px",
            "source_type": "ARCHIVAL",
            "license": "CC0",
            "width_px": 640,
            "height_px": 480,
            "dpi": 300,
        }
        self.assertFalse(validate_image_quality(low_res_digital, edition="digital")["passed"])

        low_dpi_print = {
            "asset_id": "low_dpi",
            "source_type": "ARCHIVAL",
            "license": "CC0",
            "width_px": 1600,
            "height_px": 1200,
            "dpi": 150,
        }
        self.assertFalse(validate_image_quality(low_dpi_print, edition="print")["passed"])

    def test_5b_preflight_and_manual_owner_signoff(self) -> None:
        clean_release = {
            "book_id": "mppsc_modern_history",
            "edition_version": "v1.0",
            "pdf_metadata": {"fonts_embedded": True, "min_print_raster_dpi": 300},
            "chapters": [
                {"chapter_id": "ch01", "status": "DONE", "approval_state": "APPROVED", "html": "<p>Clean prose.</p>"},
                {"chapter_id": "ch02", "status": "DONE", "approval_state": "APPROVED", "html": "<p>Clean prose 2.</p>"},
            ],
            "media_assets": [
                {"asset_id": "map_01", "source_type": "DATA_SVG"},
                {"asset_id": "photo_01", "source_type": "ARCHIVAL", "license": "Public Domain", "width_px": 1600, "dpi": 300},
            ],
            "artifacts": [
                {"name": "book_digital.pdf", "content_bytes": b"%PDF-1.7 digital"},
                {"name": "book_print.pdf", "content_bytes": b"%PDF-1.7 print"},
            ],
        }
        report = run_5b_preflight(clean_release)
        self.assertTrue(report["passed"], f"Unexpected failures: {report['failures']}")
        self.assertFalse(report["owner_signed"])
        self.assertTrue(report["owner_signoff_required"])
        self.assertIn("book_digital.pdf", report["sha256_manifest"])
        self.assertEqual(len(report["sha256_manifest"]["book_digital.pdf"]), 64)

        # Manual Owner Sign-Off transitions owner_signed -> True
        signed = record_manual_owner_signoff(report, owner_name="Aniket", signature_note="Approved for v1.0 release")
        self.assertTrue(signed["owner_signed"])
        self.assertEqual(signed["owner_signoff_record"]["owner_name"], "Aniket")

        # Failing release: unembedded fonts, low DPI, legacy phase-trigger, unapproved chapter
        bad_release = {
            "book_id": "mppsc_bad",
            "edition_version": "v1.0",
            "pdf_metadata": {"fonts_embedded": False, "min_print_raster_dpi": 150},
            "chapters": [
                {"chapter_id": "ch01", "status": "STALE", "approval_state": "DRAFT", "html": '<div class="phase-trigger">old</div>'},
            ],
            "artifacts": [{"name": "book_print.pdf", "content_bytes": b"data"}],
        }
        bad_report = run_5b_preflight(bad_release)
        self.assertFalse(bad_report["passed"])
        self.assertFalse(bad_report["owner_signed"])
        self.assertEqual(bad_report["checks"]["legacy_or_stale_chapter_count"], 1)
        self.assertEqual(bad_report["checks"]["unapproved_chapter_count"], 1)
        with self.assertRaises(ValueError):
            record_manual_owner_signoff(bad_report, owner_name="Aniket")

    def test_p15_errata_patcher_respects_human_locked_and_emits_changelog(self) -> None:
        book_state = {
            "book_id": "mppsc_economy",
            "edition_version": "v1.0",
            "owner_signed": True,
            "chapters": [
                {
                    "chapter_id": "ch03",
                    "human_locked": False,
                    "blocks": [
                        {"block_id": "b1", "human_locked": True, "content": "Owner-locked narrative opening."},
                        {"block_id": "b2", "human_locked": False, "content": "Old repo rate was 6.50%."},
                    ],
                },
                {
                    "chapter_id": "ch04",
                    "human_locked": True,
                    "blocks": [
                        {"block_id": "b1", "human_locked": False, "content": "Locked chapter content."},
                    ],
                },
            ],
            "changelog": [],
        }

        # Locked block must raise PermissionError
        with self.assertRaises(PermissionError):
            apply_errata_patch(book_state, "ch03", "b1", "Attempted overwrite", reason="Typo fix")

        # Locked chapter must raise PermissionError
        with self.assertRaises(PermissionError):
            apply_errata_patch(book_state, "ch04", "b1", "Attempted overwrite", reason="Typo fix")

        # Unlocked block patches cleanly v1.0 -> v1.1 with structured changelog
        patched = apply_errata_patch(
            book_state,
            chapter_id="ch03",
            block_id="b2",
            new_content="Updated repo rate is 6.25% as of Feb 2025.",
            reason="RBI MPC Feb 2025 rate cut",
            author="Aniket",
        )
        new_state = patched["book_state"]
        entry = patched["changelog_entry"]
        self.assertEqual(new_state["edition_version"], "v1.1")
        self.assertFalse(new_state["owner_signed"])
        self.assertEqual(entry["from_version"], "v1.0")
        self.assertEqual(entry["to_version"], "v1.1")
        self.assertEqual(entry["chapter_id"], "ch03")
        self.assertEqual(entry["block_id"], "b2")
        self.assertTrue(entry["human_locked_respected"])
        self.assertEqual(len(new_state["changelog"]), 1)
        self.assertEqual(new_state["chapters"][0]["blocks"][1]["content"], "Updated repo rate is 6.25% as of Feb 2025.")

    def test_export_story_seed_read_only_and_approved_only(self) -> None:
        tl_compiled = compile_visual_spec(
            {
                "diagram_type": "timeline",
                "title": "1991 Reforms Timeline",
                "events": [
                    {"date": "Jul 1991", "label": "Rupee Devaluation", "detail": "Two-step adjustment."},
                    {"date": "Jul 1991", "label": "New Industrial Policy", "detail": "Abolished industrial licensing for most sectors."},
                ],
            }
        )
        book_state = {
            "book_id": "indian_economy_vol1",
            "subject": "economy",
            "edition_version": "v1.1",
            "chapters": [
                {
                    "chapter_id": "ch01",
                    "title": "1991 Crisis and Reform",
                    "approval_state": "APPROVED",
                    "documentary_beats": [
                        {"beat_id": "beat_01", "narration": "By June 1991, India held barely two weeks of forex.", "visual_cue": "Gold airlift to London"}
                    ],
                    "verified_claims": [
                        {"claim_id": "c1", "statement": "New Industrial Policy announced on July 24, 1991.", "source": "RBI Handbook", "date_anchor": "1991-07-24"}
                    ],
                    "timelines": [
                        {"timeline_id": "tl_1991", "title": "1991 Reforms", "events": [{"date": "Jul 1991", "label": "NIP 1991", "detail": "Delicensing"}]}
                    ],
                    "svg_specs": [
                        {"spec_id": "svg_tl_01", "diagram_type": "timeline", "title": "1991 Reforms Timeline", "svg": tl_compiled["svg"], "step_count": tl_compiled["step_count"]}
                    ],
                },
                {
                    "chapter_id": "ch02",
                    "title": "Unapproved Draft Chapter",
                    "approval_state": "DRAFT",
                    "documentary_beats": [{"beat_id": "draft_beat", "narration": "Should not export."}],
                    "verified_claims": [{"claim_id": "c_draft", "statement": "Draft claim"}],
                },
            ],
        }
        with tempfile.TemporaryDirectory() as tmpdir:
            out_file = Path(tmpdir) / "story_seed.json"
            seed = export_story_seed(book_state, output_path=out_file)
            self.assertTrue(out_file.is_file())
            disk_seed = json.loads(out_file.read_text(encoding="utf-8"))
            self.assertEqual(seed, disk_seed)
            self.assertTrue(seed["read_only"])
            self.assertEqual(seed["schema_version"], "story_seed.v1")
            self.assertEqual(len(seed["approved_documentary_beats"]), 1)
            self.assertEqual(seed["approved_documentary_beats"][0]["beat_id"], "beat_01")
            self.assertEqual(len(seed["verified_claims"]), 1)
            self.assertEqual(len(seed["timelines"]), 1)
            self.assertEqual(len(seed["data_step_svg_specs"]), 1)
            self.assertEqual(seed["data_step_svg_specs"][0]["data_steps"], [1, 2])
            self.assertEqual(len(seed["sha256"]), 64)

    def test_zero_en_or_em_dashes_in_created_source_files(self) -> None:
        files_to_check = [
            STEP4_DIR / "visual_svg_engine.py",
            STEP4_DIR / "commercial_release.py",
            Path(__file__).resolve(),
        ]
        for path in files_to_check:
            text = path.read_text(encoding="utf-8")
            self.assertNotIn("\u2013", text, f"Found U+2013 en-dash in {path}")
            self.assertNotIn("\u2014", text, f"Found U+2014 em-dash in {path}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
