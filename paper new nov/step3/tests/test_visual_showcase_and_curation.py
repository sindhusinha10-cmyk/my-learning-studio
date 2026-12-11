"""
Comprehensive unit and integration tests for Mak Neon visual showcase,
geo assets, ca_04 prototypes, step4 critic advisory checks, and step4 visual
curation modes.

Zero U+2013 / U+2014 dashes. Never auto-approves Owner gates.
"""

from __future__ import annotations

import importlib.util
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

STAGED_ROOT = Path(__file__).resolve().parents[3]
PNN_ROOT = STAGED_ROOT / "paper new nov"
GEO_DIR = PNN_ROOT / "runtime" / "assets" / "geo"
CA04_VISUALS = (
    STAGED_ROOT
    / "work"
    / "subjects"
    / "current_affairs"
    / "current"
    / "ca_04_mp_governance_districts_river_interlinking_science"
    / "visuals"
)


def _load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


if str(PNN_ROOT / "step3") not in sys.path:
    sys.path.insert(0, str(PNN_ROOT / "step3"))
if not (PNN_ROOT / "step3" / "explanation_scorer.py").is_file() and "explanation_scorer" not in sys.modules:
    import types
    _stub = types.ModuleType("explanation_scorer")
    _stub.score_explanation = lambda text, context=None: {"overall": 85.0}
    _stub.generate_report = lambda scores: "stub report"
    sys.modules["explanation_scorer"] = _stub
writer = _load_module("staged_step3_writer", PNN_ROOT / "step3" / "writer.py")
step_critic = _load_module("staged_step4_step_critic", PNN_ROOT / "step4" / "step_critic.py")
visual_options = _load_module("staged_step4_visual_options", PNN_ROOT / "step4" / "visual_options.py")


# ---------------------------------------------------------------------------
# 1. Geo Assets & ca_04 Prototypes
# ---------------------------------------------------------------------------

def test_geo_assets_lineage_and_topojson():
    lineage = json.loads((GEO_DIR / "mp_district_lineage_1956_2024.json").read_text(encoding="utf-8"))
    years = [m["year"] for m in lineage["milestones"]]
    assert years == [1956, 1972, 1998, 2000, 2003, 2008, 2013, 2018, 2023]
    counts = [m["district_count_after"] for m in lineage["milestones"]]
    assert counts == [43, 45, 61, 45, 48, 50, 51, 52, 55]

    topo = json.loads((GEO_DIR / "mp_55_districts.topojson").read_text(encoding="utf-8"))
    assert topo["type"] == "Topology"
    geoms = topo["objects"]["districts"]["geometries"]
    assert len(geoms) == 55
    divisions = {g["properties"]["division"] for g in geoms}
    assert len(divisions) == 10


def test_ca04_svg_prototypes_and_text_twins():
    for stem in ("mp-district-evolution-1956-2026", "ken-betwa-link-cross-section"):
        svg_path = CA04_VISUALS / f"{stem}.svg"
        twin_path = CA04_VISUALS / f"{stem}.twin.html"
        assert svg_path.is_file(), f"Missing {svg_path}"
        assert twin_path.is_file(), f"Missing {twin_path}"

        svg_text = svg_path.read_text(encoding="utf-8")
        assert "\u2013" not in svg_text and "\u2014" not in svg_text
        assert "<script" not in svg_text.lower()
        assert "onclick" not in svg_text.lower()
        root = ET.fromstring(svg_text)
        assert "viewBox" in root.attrib

        twin_text = twin_path.read_text(encoding="utf-8")
        assert "\u2013" not in twin_text and "\u2014" not in twin_text
        assert "sr-only" in twin_text
        assert 'class="svg-story"' in twin_text


# ---------------------------------------------------------------------------
# 2. 4-Tier visual_showcase Renderer (step3/writer.py)
# ---------------------------------------------------------------------------

def test_render_visual_showcase_all_four_tiers():
    # Tier 1: data_bound_map
    html_map = writer.render_section({
        "type": "visual_showcase",
        "tier": "data_bound_map",
        "title": "MP District Evolution (1956-2023)",
        "data_asset": "mp_district_lineage_1956_2024.json",
        "story": "Madhya Pradesh moved from 43 districts in 1956 to 55 in 2023. The 2000 bifurcation shifted 16 districts to Chhattisgarh.",
        "text_twin": "MP district count milestones: 1956 (43) to 2023 (55).",
    })
    assert 'data-visual-tier="data_bound_map"' in html_map
    assert "<svg" in html_map and "<title>" in html_map and "<desc>" in html_map
    assert 'class="sr-only"' in html_map
    assert 'class="svg-story"' in html_map
    assert "55" in html_map

    # Tier 2: interactive_spec
    html_inter = writer.render_section({
        "type": "visual_showcase",
        "tier": "interactive_spec",
        "title": "Constitutional Amendments Timeline",
        "nodes": [{"year": 1951, "label": "1st"}, {"year": 1976, "label": "42nd"}, {"year": 2023, "label": "106th"}],
        "interactive_spec": {"mode": "slider", "steps": [1951, 1976, 2023]},
        "story": "Key amendments reshaped federalism and representation. Static print view preserves all milestones without JavaScript.",
    })
    assert 'data-visual-tier="interactive_spec"' in html_inter
    assert 'type="application/json" class="visual-interactive-spec"' in html_inter
    assert "<svg" in html_inter and 'class="sr-only"' in html_inter and 'class="svg-story"' in html_inter

    # Tier 3: bespoke_svg (verifies sanitization strips <script> and onclick and forbidden dashes)
    html_svg = writer.render_section({
        "type": "visual_showcase",
        "tier": "bespoke_svg",
        "title": "Ken\u2013Betwa Gravity Transfer",
        "svg_content": '<svg viewBox="0 0 400 200" onclick="alert(1)"><script>evil()</script><rect x="5" y="5" width="390" height="190" fill="#fff"/></svg>',
        "story": "Daudhan Dam channels surplus Ken water across 221 km to Betwa. Gravity flow minimizes pumping energy.",
    })
    assert 'data-visual-tier="bespoke_svg"' in html_svg
    assert "<script" not in html_svg.lower()
    assert "onclick" not in html_svg.lower()
    assert "\u2013" not in html_svg and "\u2014" not in html_svg
    assert 'class="sr-only"' in html_svg and 'class="svg-story"' in html_svg

    # Tier 4: raster_6part_brief
    html_raster = writer.render_section({
        "type": "visual_showcase",
        "tier": "raster_6part_brief",
        "title": "Jhanda Satyagraha 1923 Scene",
        "placement_trigger": "After Jabalpur Municipal Building narrative",
        "narrative_gap_solved": "Shows the non-violent procession scale",
        "visual_composition": "Wide-angle street composition, strictly text-free",
        "declarative_caption": "Volunteers march with the tricolour in Jabalpur in 1923.",
        "companion_svg_pairing": "Route map from Jabalpur to Nagpur",
        "historical_accuracy_note": "Grounded in MP District Gazetteer records",
    })
    assert 'data-visual-tier="raster_6part_brief"' in html_raster
    assert 'class="image-blueprint-parts"' in html_raster
    assert "<svg" in html_raster and 'class="sr-only"' in html_raster and 'class="svg-story"' in html_raster


def test_chapter_html_includes_print_and_sr_only_css():
    ch = {
        "chapter_id": "ca-04-test",
        "title": "MP Governance and Districts",
        "sections": [
            {"type": "text", "heading": "Context", "content": "Madhya Pradesh was reorganised in 1956, 1972, 1998, 2000, and 2023 into 55 districts."},
            {
                "type": "visual_showcase",
                "tier": "data_bound_map",
                "title": "MP 1956-2023 District Map",
                "data_asset": "mp_district_lineage_1956_2024.json",
            },
        ],
    }
    html_out = writer._chapter_html(ch)
    assert "@media print" in html_out
    assert ".sr-only" in html_out
    assert ".visual-showcase" in html_out
    assert "\u2013" not in html_out and "\u2014" not in html_out


# ---------------------------------------------------------------------------
# 3. 2-Pass Creative Representation Planner (step3/writer.py)
# ---------------------------------------------------------------------------

def test_two_pass_planner_deterministic_and_mocked_ai(monkeypatch):
    chapter = {
        "chapter_id": "mp-reorg",
        "title": "Madhya Pradesh District Reorganisation",
        "sections": [
            {
                "type": "text",
                "heading": "Evolution",
                "content": (
                    "Madhya Pradesh began with 43 districts in 1956. In 1972 Bhopal became a district. "
                    "In 2000 Chhattisgarh was carved out, and by 2023 the state reached 55 districts across 10 divisions and river basins."
                ),
            },
            {
                "type": "exam_companion",
                "title": "Exam Companion",
                "points": ["55 districts across 10 divisions."],
            },
        ],
    }

    # Deterministic fallback
    det_props = writer.plan_visual_showcases(chapter, include_ai=False)
    tiers = {p["tier"] for p in det_props}
    assert "data_bound_map" in tiers
    assert "interactive_spec" in tiers
    assert any(p.get("data_asset") == "mp_district_lineage_1956_2024.json" for p in det_props)

    # Mocked AI Pass 2 via free_model_router
    def fake_router(prompt, system=None, preferred=None):
        if "visual_showcases" in (system or ""):
            return {
                "status": "ok",
                "text": json.dumps({
                    "visual_showcases": [
                        {
                            "tier": "bespoke_svg",
                            "title": "Division\u2014District Hierarchy",
                            "caption": "10 divisions to 55 districts.",
                            "story": "Administrative hierarchy connects state secretariat to 55 collectors. Each division coordinates 3 to 9 districts.",
                            "text_twin": "10 divisions oversee 55 districts in MP.",
                        }
                    ]
                }),
            }
        return {"status": "ok", "text": json.dumps({"sections": []})}

    monkeypatch.setattr(writer, "route_free_completion", fake_router)
    enriched = writer._enrich_with_ai(chapter, include_ai=True)
    assert "visual_proposals" in enriched
    assert len(enriched["visual_proposals"]) == 1
    prop = enriched["visual_proposals"][0]
    assert prop["_ai_proposed"] is True
    assert "\u2014" not in prop["title"]
    # Visual showcase must be inserted before exam_companion
    types = [s.get("type") for s in enriched["sections"]]
    assert types.index("visual_showcase") < types.index("exam_companion")


# ---------------------------------------------------------------------------
# 4. Step 4 Critic Advisory Visual Checks (step4/step_critic.py)
# ---------------------------------------------------------------------------

def test_step_critic_flags_dense_spatial_and_chrono_without_visuals():
    dense_results = [
        {
            "result_summary": {
                "text": (
                    "Madhya Pradesh district reorganisation shifted borders across divisions and river basins "
                    "in 1956, 1972, 1998, 2000, and 2023 through successive territorial milestones."
                )
            }
        }
    ]
    report = step_critic.criticize("modern-history", 3, dense_results)
    issue_ids = {i["id"] for i in report["issues"]}
    assert "CRIT-VISUAL-SPATIAL" in issue_ids
    assert "CRIT-VISUAL-CHRONO" in issue_ids
    spatial_issue = next(i for i in report["issues"] if i["id"] == "CRIT-VISUAL-SPATIAL")
    assert spatial_issue["severity"] == "advisory"
    assert "data_bound_map" in spatial_issue["recommended_tiers"]
    assert "never approves Owner gates" in report["note"]

    # When an SVG + sr-only twin is present, spatial/chrono visual warnings clear
    with_visual = [
        {
            "result_summary": {
                "text": dense_results[0]["result_summary"]["text"] + ' <svg viewBox="0 0 100 100"></svg><div class="sr-only">twin</div>'
            }
        }
    ]
    report_ok = step_critic.criticize("modern-history", 3, with_visual)
    ok_ids = {i["id"] for i in report_ok["issues"]}
    assert "CRIT-VISUAL-SPATIAL" not in ok_ids
    assert "CRIT-VISUAL-CHRONO" not in ok_ids


# ---------------------------------------------------------------------------
# 5. Step 4 Visual Curation Modes (step4/visual_options.py)
# ---------------------------------------------------------------------------

def test_visual_options_all_curation_modes(tmp_path, monkeypatch):
    monkeypatch.setattr(visual_options, "PROJECT", tmp_path)
    monkeypatch.setattr(visual_options, "STEP4_DIR", tmp_path / "runtime" / "step4")
    monkeypatch.setattr(visual_options, "CANDIDATES_PATH", tmp_path / "runtime" / "step4" / "visual_candidates.json")
    monkeypatch.setattr(visual_options, "DECISIONS_PATH", tmp_path / "runtime" / "step4" / "visual_decisions.json")

    topic = "mp-districts-ca04"

    # Existing mode: pick
    d_pick = visual_options.select_visual_options(topic, [f"{topic}-opt-1"], "Looks clean", mode="pick")
    assert d_pick["mode"] == "pick"
    assert d_pick["selected_ids"] == [f"{topic}-opt-1"]

    # New mode: approve_ai_proposal (with inline AI proposal spec)
    d_approve = visual_options.select_visual_options(
        topic,
        [],
        "Approve Pass-2 map proposal",
        mode="approve_ai_proposal",
        proposal_id="ai-vis-mp-map",
        tier="data_bound_map",
        edited_spec={
            "title": "MP 1956\u20132023 District Evolution",
            "caption": "Verified 55-district lineage",
            "data_asset": "mp_district_lineage_1956_2024.json",
        },
    )
    assert d_approve["mode"] == "approve_ai_proposal"
    assert d_approve["status"] == "approved_ai_proposal"
    assert d_approve["proposal_id"] == "ai-vis-mp-map"
    assert "\u2013" not in d_approve["selected_options"][0]["title"]

    # New mode: edit_spec
    d_edit = visual_options.select_visual_options(
        topic,
        ["ai-vis-mp-map"],
        "Switch to interactive stepper",
        mode="edit_spec",
        proposal_id="ai-vis-mp-map",
        edited_spec={
            "tier": "interactive_spec",
            "title": "MP District Stepper 1956-2023",
            "caption": "Updated caption without em\u2014dash",
        },
    )
    assert d_edit["mode"] == "edit_spec"
    assert d_edit["status"] == "spec_edited"
    assert d_edit["edited_spec"]["tier"] == "interactive_spec"
    assert "\u2014" not in d_edit["edited_spec"]["caption"]

    # New mode: reideate
    d_reid = visual_options.select_visual_options(
        topic,
        [],
        "",
        mode="reideate",
        reideate_prompt="Show Ken-Betwa elevation drop from Daudhan Dam to Barwa Sagar",
        tier="bespoke_svg",
    )
    assert d_reid["mode"] == "reideate"
    assert d_reid["status"] == "reideation_staged"
    assert d_reid["new_candidate"]["tier"] == "bespoke_svg"
    assert (tmp_path / d_reid["new_candidate"]["src"]).is_file()

    # Invalid mode and invalid tier raise ValueError
    with pytest.raises(ValueError):
        visual_options.select_visual_options(topic, [], "", mode="auto_approve_gate")
    with pytest.raises(ValueError):
        visual_options.select_visual_options(topic, [], "", mode="edit_spec", edited_spec={"tier": "unknown_tier"})


# ---------------------------------------------------------------------------
# 6. 8-Dimension Comprehensive Depth Framework (writer, critic, ca_04)
# ---------------------------------------------------------------------------

def test_comprehensive_depth_framework_and_ca04():
    assert len(writer.COMPREHENSIVE_DEPTH_DIMENSIONS) == 8
    assert "decision_making_and_tradeoffs" in writer.COMPREHENSIVE_DEPTH_DIMENSIONS
    assert "multi_dimensional_impacts" in writer.COMPREHENSIVE_DEPTH_DIMENSIONS
    assert "relation_with_core_concepts" in writer.COMPREHENSIVE_DEPTH_DIMENSIONS

    # Verify upgraded ca_04 book.md covers all 8 comprehensive depth dimensions
    ca04_md = (CA04_VISUALS.parent / "book.md").read_text(encoding="utf-8")
    assert "\u2013" not in ca04_md and "\u2014" not in ca04_md
    depth = writer.assess_comprehensive_depth({"sections": [{"type": "text", "content": ca04_md}]})
    assert depth["coverage_pct"] == 100.0, f"Missing dimensions: {depth['missing']}"

    # Verify Step 4 critic flags thin summary missing decision-making, impacts, and core concepts
    thin = [{"result_summary": {"text": "A simple list of three names and dates was printed in the booklet for quick reading by students in the morning session without further analysis."}}]
    rep = step_critic.criticize("polity", 3, thin)
    ids = {i["id"] for i in rep["issues"]}
    assert "CRIT-DEPTH-DECISION" in ids
    assert "CRIT-DEPTH-IMPACTS" in ids
    assert "CRIT-DEPTH-CONCEPTS" in ids

    # Rich ca_04 text clears all 3 depth advisories
    rich = [{"result_summary": {"text": ca04_md}}]
    rep_rich = step_critic.criticize("polity", 3, rich)
    rich_ids = {i["id"] for i in rep_rich["issues"]}
    assert "CRIT-DEPTH-DECISION" not in rich_ids
    assert "CRIT-DEPTH-IMPACTS" not in rich_ids
    assert "CRIT-DEPTH-CONCEPTS" not in rich_ids
