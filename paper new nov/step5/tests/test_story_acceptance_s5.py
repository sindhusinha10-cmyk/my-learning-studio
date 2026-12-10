"""Step 5 story acceptance suite: fail closed acceptance gate and regression evidence.

Every test here is one Test Case from testing/stories/STEP5-STORIES-AC-TESTS.md.
The module never prints a PASS label. A passing test means the observed behaviour
matched the statement in the named Acceptance Criterion on this revision.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
STEP5 = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(STEP5))

import acceptance_gate  # noqa: E402

STORY_DOC = ROOT / "testing" / "stories" / "STEP5-STORIES-AC-TESTS.md"
BOOK_REL = "runtime/step4/book.html"
BOOK_BYTES = b"<html>reviewed book</html>"

STORY_INDEX = [
    {"ac": "AC-S5-01", "tc": "TC-S5-01", "test": "test_tc_s5_01_missing_manifest_is_not_accepted", "severity": "CRITICAL"},
    {"ac": "AC-S5-01", "tc": "TC-S5-02", "test": "test_tc_s5_02_revision_mismatch_is_rejected", "severity": "CRITICAL"},
    {"ac": "AC-S5-02", "tc": "TC-S5-03", "test": "test_tc_s5_03_missing_owner_signature_holds_step3", "severity": "CRITICAL"},
    {"ac": "AC-S5-02", "tc": "TC-S5-04", "test": "test_tc_s5_04_owner_signature_for_other_hash_is_rejected", "severity": "CRITICAL"},
    {"ac": "AC-S5-03", "tc": "TC-S5-05", "test": "test_tc_s5_05_failed_checker_blocks_acceptance", "severity": "HIGH"},
    {"ac": "AC-S5-03", "tc": "TC-S5-06", "test": "test_tc_s5_06_complete_evidence_accepts_and_writes_verdict", "severity": "HIGH"},
    {"ac": "AC-S5-04", "tc": "TC-S5-07", "test": "test_tc_s5_07_verdict_vocabulary_is_exact", "severity": "HIGH"},
    {"ac": "AC-S5-05", "tc": "TC-S5-08", "test": "test_tc_s5_08_manifest_paths_cannot_escape_root", "severity": "CRITICAL"},
    {"ac": "AC-S5-06", "tc": "TC-S5-09", "test": "test_tc_s5_09_gate_is_offline_and_local", "severity": "HIGH"},
    {"ac": "AC-S5-07", "tc": "TC-S5-10", "test": "test_tc_s5_10_missing_checker_file_is_rejected", "severity": "HIGH"},
    {"ac": "AC-S5-08", "tc": "TC-S5-11", "test": "test_tc_s5_11_runner_records_real_counts", "severity": "HIGH"},
    {"ac": "AC-S5-09", "tc": "TC-S5-12", "test": "test_tc_s5_12_story_document_and_index_agree", "severity": "MEDIUM"},
]


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _write_json(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj), encoding="utf-8")


def _seed_subject_evidence(root: Path) -> None:
    """Amendment 001: the gate fails closed unless Steps 0 to 4 carry PASSED subject evidence."""
    step0 = Path(__file__).resolve().parents[2] / 'step0'
    if str(step0) not in sys.path:
        sys.path.insert(0, str(step0))
    from subject_reports import write_report
    for step in ('step0', 'step1', 'step2', 'step3', 'step4'):
        for kind in ('validation', 'testing'):
            write_report(root, step, kind, 'modern-history', {
                'status': 'PASSED',
                'ok': True,
                'step': step,
                'kind': kind,
                'checks': [{'name': 'fixture evidence', 'ok': True}],
            })

def _build_root(root: Path, *, owner: bool = True, tamper: bool = False,
                checkers_ok: bool = True, owner_hash: str | None = None,
                with_checkers: bool = True) -> Path:
    book = root / BOOK_REL
    book.parent.mkdir(parents=True, exist_ok=True)
    book.write_bytes(b"<html>changed after review</html>" if tamper else BOOK_BYTES)
    _write_json(root / "runtime" / "step5" / "manifest.json", {BOOK_REL: _sha(BOOK_BYTES)})
    if with_checkers:
        _write_json(root / "runtime" / "step3" / "checker_results.json",
                    {"checkers": [{"name": "text", "ok": checkers_ok}, {"name": "links", "ok": True}]})
    if owner:
        _write_json(root / "runtime" / "step5" / "owner_acceptance.json", {
            "status": "signed",
            "artifact_sha256": owner_hash or _sha(BOOK_BYTES),
            "signed_by": "owner",
            "signed_at": "2026-01-01T00:00:00Z",
        })
    _seed_subject_evidence(root)
    return root


def test_tc_s5_01_missing_manifest_is_not_accepted(tmp_path):
    """AC-S5-01: no manifest means no verdict of ACCEPTED, whatever else is present."""
    root = _build_root(tmp_path / "r")
    (root / "runtime" / "step5" / "manifest.json").unlink()
    result = acceptance_gate.evaluate(root)
    assert result["verdict"] != acceptance_gate.ACCEPTED
    assert result["verdict"] == acceptance_gate.REJECTED
    assert any("manifest" in reason for reason in result["reasons"])


def test_tc_s5_02_revision_mismatch_is_rejected(tmp_path):
    """AC-S5-01: bytes changed after review cannot keep the reviewed hash."""
    root = _build_root(tmp_path / "r", tamper=True)
    result = acceptance_gate.evaluate(root)
    assert result["verdict"] == acceptance_gate.REJECTED
    assert any("sha256 mismatch" in reason for reason in result["reasons"])


def test_tc_s5_03_missing_owner_signature_holds_step3(tmp_path):
    """AC-S5-02: technical completeness without the Owner is HELD_STEP3, never ACCEPTED."""
    root = _build_root(tmp_path / "r", owner=False)
    result = acceptance_gate.evaluate(root)
    assert result["verdict"] == acceptance_gate.HELD_STEP3 == "HELD_STEP3"
    assert result["verdict"] != acceptance_gate.ACCEPTED


def test_tc_s5_04_owner_signature_for_other_hash_is_rejected(tmp_path):
    """AC-S5-02: an Owner signature on a different revision is not a signature on this one."""
    root = _build_root(tmp_path / "r", owner_hash=_sha(b"some other revision"))
    result = acceptance_gate.evaluate(root)
    assert result["verdict"] != acceptance_gate.ACCEPTED
    assert any("owner" in reason for reason in result["reasons"])


def test_tc_s5_05_failed_checker_blocks_acceptance(tmp_path):
    """AC-S5-03: a failing checker keeps the gate closed even with a valid Owner signature."""
    root = _build_root(tmp_path / "r", checkers_ok=False)
    result = acceptance_gate.evaluate(root)
    assert result["verdict"] == acceptance_gate.REJECTED
    assert any("checker" in reason for reason in result["reasons"])


def test_tc_s5_06_complete_evidence_accepts_and_writes_verdict(tmp_path):
    """AC-S5-03: complete evidence is the only path to ACCEPTED, and the verdict is persisted."""
    root = _build_root(tmp_path / "r")
    result = acceptance_gate.evaluate(root)
    assert result["verdict"] == acceptance_gate.ACCEPTED
    written = json.loads((root / "runtime" / "step5" / "verdict.json").read_text(encoding="utf-8"))
    assert written["verdict"] == acceptance_gate.ACCEPTED


def test_tc_s5_07_verdict_vocabulary_is_exact(tmp_path):
    """AC-S5-04: the gate speaks only ACCEPTED, REJECTED and HELD_STEP3."""
    produced = set()
    for kwargs in ({}, {"tamper": True}, {"owner": False}):
        root = _build_root(tmp_path / ("r" + str(len(produced))), **kwargs)
        produced.add(acceptance_gate.evaluate(root)["verdict"])
    allowed = {acceptance_gate.ACCEPTED, acceptance_gate.REJECTED, acceptance_gate.HELD_STEP3}
    assert produced <= allowed
    assert allowed == {"ACCEPTED", "REJECTED", "HELD_STEP3"}


def test_tc_s5_08_manifest_paths_cannot_escape_root(tmp_path):
    """AC-S5-05: a manifest entry that points outside the root cannot be hashed or accepted."""
    root = _build_root(tmp_path / "r")
    _write_json(root / "runtime" / "step5" / "manifest.json",
                {"../outside.html": _sha(BOOK_BYTES), "/etc/passwd": _sha(BOOK_BYTES)})
    result = acceptance_gate.evaluate(root)
    assert result["verdict"] == acceptance_gate.REJECTED
    assert any("manifest entry invalid" in reason or "artifact missing" in reason
               for reason in result["reasons"])


def test_tc_s5_09_gate_is_offline_and_local():
    """AC-S5-06: the gate reads local files only. No network client and no subprocess."""
    source = (STEP5 / "acceptance_gate.py").read_text(encoding="utf-8")
    banned = ("import requests", "import urllib", "from urllib", "import socket", "subprocess")
    found = [token for token in banned if token in source]
    assert found == [], "acceptance gate must stay offline, found: " + repr(found)


def test_tc_s5_10_missing_checker_file_is_rejected(tmp_path):
    """AC-S5-07: absent checker evidence is rejected, not treated as passing."""
    root = _build_root(tmp_path / "r", with_checkers=False)
    result = acceptance_gate.evaluate(root)
    assert result["verdict"] == acceptance_gate.REJECTED
    assert any("checker" in reason for reason in result["reasons"])


def test_tc_s5_11_runner_records_real_counts():
    """AC-S5-08: the runner writes a summary whose counts are drawn from pytest, not hardcoded."""
    source = (ROOT / "testing" / "run_all_tests.py").read_text(encoding="utf-8")
    for token in ("--junitxml", "pytest_rc", "--continue-on-collection-errors"):
        assert token in source, "runner must keep " + token
    assert "alluredir" in source
    assert "HAS_ALLURE_PLUGIN" in source


def test_tc_s5_12_story_document_and_index_agree():
    """AC-S5-09: every indexed test exists, and every AC and TC in the index is in the document."""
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
