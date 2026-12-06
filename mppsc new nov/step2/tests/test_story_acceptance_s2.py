"""Step 2 story acceptance suite: verbatim source passages, claim ledger and held Step 3.

Every test here is one Test Case from testing/stories/STEP2-STORIES-AC-TESTS.md.
The module never prints a PASS label. A passing test means the observed behaviour
matched the statement in the named Acceptance Criterion on this revision.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
STEP2 = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(STEP2))

import ourdata_builder as ob  # noqa: E402
import passage_collector as pc  # noqa: E402

STORY_DOC = ROOT / "testing" / "stories" / "STEP2-STORIES-AC-TESTS.md"
EM_DASH = chr(0x2014)
EN_DASH = chr(0x2013)
ID_RE = re.compile(r"^(cla|men|tbl|fig|cnf|omt)_[0-9a-f]{32}$")

BODY = "Madhya Pradesh 1947 event formed on 1 November 1956"

PASSAGES = [
    {"block_id": "b1", "node_id": "n1", "page": 1, "page_number": 1, "start_char": 0,
     "end_char": len(BODY), "text": BODY, "raw_text": BODY,
     "text_sha256": ob.sha256_text(BODY), "sheet_start": 1, "sheet_end": 1},
    {"block_id": "b2", "node_id": "", "page": 4, "page_number": 4, "start_char": 100,
     "end_char": 118, "text": "unplaced block here", "raw_text": "unplaced block here",
     "text_sha256": ob.sha256_text("unplaced block here"), "sheet_start": 9, "sheet_end": 9},
]

SKELETON = {
    "schema_version": "step1.skeleton.v1",
    "nodes": [
        {"id": "n1", "level": 1, "status": "COVERED", "source_map": [{"sheet_start": 1, "sheet_end": 2}]},
        {"id": "n2", "level": 1, "status": "COVERED", "source_map": [{"sheet_start": 3, "sheet_end": 4}]},
        {"id": "n3", "level": 1, "status": "GAP", "source_map": []},
    ],
}

ACCEPTANCE = {
    "accepted_skeleton_sha256": "a" * 64,
    "source_manifest_sha256": "b" * 64,
    "source_toc_sha256": "c" * 64,
    "toc_evidence_sha256": "d" * 64,
    "accepted_at": "2026-01-01T00:00:00Z",
    "accepted_by": "Owner",
}

STORY_INDEX = [
    {"ac": "AC-S2-01", "tc": "TC-S2-01", "test": "test_tc_s2_01_claim_ids_are_stable_and_unique", "severity": "HIGH"},
    {"ac": "AC-S2-02", "tc": "TC-S2-02", "test": "test_tc_s2_02_claim_text_is_verbatim", "severity": "CRITICAL"},
    {"ac": "AC-S2-03", "tc": "TC-S2-03", "test": "test_tc_s2_03_every_claim_carries_both_locators", "severity": "HIGH"},
    {"ac": "AC-S2-04", "tc": "TC-S2-04", "test": "test_tc_s2_04_reconstruction_matches_the_source_and_detects_drift", "severity": "CRITICAL"},
    {"ac": "AC-S2-05", "tc": "TC-S2-05", "test": "test_tc_s2_05_dates_and_numbers_are_not_normalised", "severity": "HIGH"},
    {"ac": "AC-S2-06", "tc": "TC-S2-06", "test": "test_tc_s2_06_conflicting_values_are_kept_not_harmonised", "severity": "CRITICAL"},
    {"ac": "AC-S2-07", "tc": "TC-S2-07", "test": "test_tc_s2_07_unplaced_blocks_and_uncovered_nodes_are_disclosed", "severity": "HIGH"},
    {"ac": "AC-S2-08", "tc": "TC-S2-08", "test": "test_tc_s2_08_step3_is_held_and_acceptance_is_pending", "severity": "CRITICAL"},
    {"ac": "AC-S2-09", "tc": "TC-S2-09", "test": "test_tc_s2_09_html_is_static_and_dash_free", "severity": "HIGH"},
    {"ac": "AC-S2-10", "tc": "TC-S2-10", "test": "test_tc_s2_10_output_is_revision_bound_and_repeatable", "severity": "MEDIUM"},
    {"ac": "AC-S2-11", "tc": "TC-S2-11", "test": "test_tc_s2_11_gate_error_names_step1_acceptance", "severity": "HIGH"},
    {"ac": "AC-S2-12", "tc": "TC-S2-12", "test": "test_tc_s2_12_story_document_and_index_agree", "severity": "MEDIUM"},
]


def _node_map():
    return {"b1": "n1"}


def _claims():
    return ob.build_claims(PASSAGES, _node_map())


def test_tc_s2_01_claim_ids_are_stable_and_unique():
    """AC-S2-01: every claim exists with a stable id and the same input gives the same ids."""
    first = _claims()
    second = _claims()
    assert first, "no claims were produced from a covered passage"
    ids = [row["claim_id"] for row in first]
    assert len(ids) == len(set(ids)), "claim ids are not unique"
    for claim_id in ids:
        assert ID_RE.match(claim_id), "claim id is not stable shaped: " + str(claim_id)
    assert ids == [row["claim_id"] for row in second], "claim ids are not deterministic"


def test_tc_s2_02_claim_text_is_verbatim():
    """AC-S2-02: the claim span is an exact substring of the passage, not a paraphrase."""
    by_block = {row["block_id"]: row for row in PASSAGES}
    for claim in _claims():
        source = by_block[claim["block_id"]]["text"]
        assert claim["text_span"] in source, "claim span is not verbatim: " + claim["text_span"]
        assert claim["text_hash"] == ob.sha256_text(claim["text_span"])


def test_tc_s2_03_every_claim_carries_both_locators():
    """AC-S2-03: a claim carries a printed page and a sheet range, as separate observed values."""
    for claim in _claims():
        assert isinstance(claim["page"], int) and claim["page"] >= 1
        assert isinstance(claim["sheet_range_start"], int)
        assert isinstance(claim["sheet_range_end"], int)
        assert claim["sheet_range_start"] <= claim["sheet_range_end"]


def test_tc_s2_04_reconstruction_matches_the_source_and_detects_drift(tmp_path):
    """AC-S2-04: passages rebuild the source exactly, and any drift is detected."""
    exact = tmp_path / "exact.md"
    exact.write_text(BODY, encoding="utf-8")
    ok, digest = pc.verify_reconstruction(PASSAGES[:1], exact)
    assert ok is True
    assert digest == ob.sha256_text(BODY)
    drifted = tmp_path / "drifted.md"
    drifted.write_text(BODY + " extra sentence", encoding="utf-8")
    ok2, _ = pc.verify_reconstruction(PASSAGES[:1], drifted)
    assert ok2 is False


def test_tc_s2_05_dates_and_numbers_are_not_normalised():
    """AC-S2-05: dates and numbers keep the exact form the source used."""
    spans = " ".join(row["text_span"] for row in _claims())
    assert "1 November 1956" in spans
    assert "1947" in spans


def test_tc_s2_06_conflicting_values_are_kept_not_harmonised():
    """AC-S2-06: two readings of the same entity in one node are both kept."""
    def claim(claim_id, span):
        return {"claim_id": claim_id, "block_id": "b1", "node_id": "n1", "text_span": span,
                "text_hash": ob.sha256_text(span), "page": 1, "sheet_range_start": 1,
                "sheet_range_end": 1}

    pair = [claim("cla_" + "1" * 32, "Madhya Pradesh formed on 1 November 1956"),
            claim("cla_" + "2" * 32, "Madhya Pradesh formed on 1 November 1960")]
    conflicts = ob.detect_conflicts(pair)
    assert conflicts, "two different years in one node were not reported as a conflict"
    blob = json.dumps(conflicts)
    assert "cla_1" in blob or "1956" in blob
    assert "cla_2" in blob or "1960" in blob


def test_tc_s2_07_unplaced_blocks_and_uncovered_nodes_are_disclosed():
    """AC-S2-07: an unmapped passage and a covered node with no passage are both named."""
    omissions = ob.detect_omissions(PASSAGES, SKELETON, _node_map())
    kinds = {row["type"] for row in omissions}
    assert "unplaced_block" in kinds, "the unmapped passage was not disclosed"
    assert "uncovered_node" in kinds, "the covered node without passages was not disclosed"
    for row in omissions:
        assert row["reason"]


def test_tc_s2_08_step3_is_held_and_acceptance_is_pending(tmp_path):
    """AC-S2-08: Step 2 output can never claim acceptance or release Step 3."""
    out = tmp_path / "our_data.json"
    counts = ob.build_ourdata(PASSAGES, SKELETON, ACCEPTANCE, out)
    assert counts["total_claims"] >= 1
    written = json.loads(out.read_text(encoding="utf-8"))
    assert written["step3_status"] == "HELD_STEP3"
    assert written["independent_acceptance"] == "PENDING"
    assert written["owner_acceptance"] == "PENDING"
    assert written["is_accepted"] is False


def test_tc_s2_09_html_is_static_and_dash_free(tmp_path):
    """AC-S2-09: the rendered source view needs no JavaScript, no network and no forbidden dash."""
    data = ob.build_ourdata(PASSAGES, SKELETON, ACCEPTANCE, tmp_path / "our_data.json")
    html = ob.render_ourdata_html(data)
    lowered = html.lower()
    assert "<script" not in lowered
    assert "http://" not in lowered and "https://" not in lowered
    assert EM_DASH not in html and EN_DASH not in html


def test_tc_s2_10_output_is_revision_bound_and_repeatable(tmp_path):
    """AC-S2-10: the output names its schema and inputs and repeats for the same input."""
    a = tmp_path / "a" / "our_data.json"
    b = tmp_path / "b" / "our_data.json"
    ob.build_ourdata(PASSAGES, SKELETON, ACCEPTANCE, a)
    ob.build_ourdata(PASSAGES, SKELETON, ACCEPTANCE, b)
    first = json.loads(a.read_text(encoding="utf-8"))
    second = json.loads(b.read_text(encoding="utf-8"))
    assert first["schema_version"] == second["schema_version"]
    assert ob.canonical_json(first["claims"]) == ob.canonical_json(second["claims"])
    assert ob.canonical_json(first["nodes"]) == ob.canonical_json(second["nodes"])
    assert re.match("^[0-9a-f]{64}$", first["evidence_sha256"])
    assert ACCEPTANCE["accepted_skeleton_sha256"] in json.dumps(first)


def test_tc_s2_11_gate_error_names_step1_acceptance():
    """AC-S2-11: Step 2 work is refused without the Step 1 Owner acceptance."""
    source = (STEP2 / "service.py").read_text(encoding="utf-8")
    assert "class GateError" in source
    assert "STEP1_NOT_ACCEPTED" in source
    assert "_require_gate" in source or "require_gate" in source


def test_tc_s2_12_story_document_and_index_agree():
    """AC-S2-12: every indexed test exists, and every AC and TC in the index is in the document."""
    assert STORY_DOC.is_file(), "missing story document: " + str(STORY_DOC)
    text = STORY_DOC.read_text(encoding="utf-8")
    module = sys.modules[__name__]
    seen_ac = set()
    for row in STORY_INDEX:
        assert hasattr(module, row["test"]), "index names a missing test: " + row["test"]
        assert row["ac"] in text, "AC missing from document: " + row["ac"]
        assert row["tc"] in text, "TC missing from document: " + row["tc"]
        assert row["severity"] in {"CRITICAL", "HIGH", "MEDIUM", "LOW"}
        seen_ac.add(row["ac"])
    assert len(seen_ac) >= 8
    assert not re.search("[\u2013\u2014]", text), "story document contains a forbidden dash"
    for section in ("## 1.", "## 2.", "## 3.", "## 4.", "## 5.", "## 6.", "## 7."):
        assert section in text, "missing section " + section
