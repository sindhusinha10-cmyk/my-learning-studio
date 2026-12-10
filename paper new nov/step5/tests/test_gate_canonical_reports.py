"""Step 5 gate reads subject evidence from the canonical report tree.

Canonical: runtime/reports/subjects/<subject>/<step>/<pillar>.json, written and read
by step0/subject_reports.py. Legacy: runtime/<step>/validation_reports/<subject>/
latest_<step>_<pillar>.json, still accepted per pillar so an existing install does
not go red on upgrade. The gate stays fail closed in every case, and the Owner
sign-off is never simulated here: these tests stop at HELD_STEP3 or REJECTED.
"""
import hashlib
import json
import shutil
import sys
from pathlib import Path

STEP5 = Path(__file__).resolve().parents[1]
STEP0 = STEP5.parent / "step0"
for path in (STEP5, STEP0):
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))

import acceptance_gate  # noqa: E402
import subject_reports  # noqa: E402

BOOK_REL = "runtime/step4/book.html"
BOOK_BYTES = b"<html>book</html>"
STEPS = ("step0", "step1", "step2", "step3", "step4")
KINDS = ("validation", "testing")
SUBJECT = "modern-history"


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _write_json(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj), encoding="utf-8")


def _base(root: Path) -> Path:
    """Manifest and checkers pass; no owner file, so a clean tree is HELD_STEP3."""
    book = root / BOOK_REL
    book.parent.mkdir(parents=True, exist_ok=True)
    book.write_bytes(BOOK_BYTES)
    _write_json(root / "runtime" / "step5" / "manifest.json", {BOOK_REL: _sha(BOOK_BYTES)})
    _write_json(root / "runtime" / "step3" / "checker_results.json",
                {"checkers": [{"name": "text", "ok": True}]})
    return root


def _seed(root: Path) -> None:
    for step in STEPS:
        for kind in KINDS:
            subject_reports.write_report(root, step, kind, SUBJECT, {
                "status": "PASSED", "ok": True,
                "checks": [{"name": "fixture evidence", "ok": True}],
            })


def _drop_legacy(root: Path) -> None:
    for step in STEPS:
        shutil.rmtree(root / "runtime" / step / "validation_reports", ignore_errors=True)


def _drop_canonical(root: Path) -> None:
    shutil.rmtree(root / "runtime" / "reports" / "subjects", ignore_errors=True)


def _subject_reasons(result) -> list:
    return [r for r in result["reasons"] if "subject" in r]


def test_canonical_only_tree_passes_discovery(tmp_path):
    root = _base(tmp_path / "r")
    _seed(root)
    _drop_legacy(root)
    result = acceptance_gate.evaluate(root)
    detail = result["subject_reports"]
    assert detail["discovered"] == [SUBJECT]
    assert _subject_reasons(result) == []
    assert all(detail["sources"][SUBJECT][s][k] == "canonical" for s in STEPS for k in KINDS)
    assert all(detail["subjects"][SUBJECT][s][k] == "PASSED" for s in STEPS for k in KINDS)
    # Owner sign-off stays pending: the gate holds, it does not accept.
    assert result["verdict"] == acceptance_gate.HELD_STEP3 == "HELD_STEP3"


def test_legacy_only_tree_passes_discovery(tmp_path):
    root = _base(tmp_path / "r")
    _seed(root)
    _drop_canonical(root)
    result = acceptance_gate.evaluate(root)
    detail = result["subject_reports"]
    assert detail["discovered"] == [SUBJECT]
    assert _subject_reasons(result) == []
    assert all(detail["sources"][SUBJECT][s][k] == "legacy" for s in STEPS for k in KINDS)
    assert result["verdict"] == "HELD_STEP3"


def test_mixed_tree_falls_back_per_pillar(tmp_path):
    root = _base(tmp_path / "r")
    _seed(root)
    (root / "runtime" / "reports" / "subjects" / SUBJECT / "step2" / "testing.json").unlink()
    result = acceptance_gate.evaluate(root)
    sources = result["subject_reports"]["sources"][SUBJECT]
    assert sources["step2"]["testing"] == "legacy"
    assert sources["step2"]["validation"] == "canonical"
    assert _subject_reasons(result) == []
    assert result["verdict"] == "HELD_STEP3"


def test_missing_pillar_is_named_reason(tmp_path):
    root = _base(tmp_path / "r")
    _seed(root)
    _drop_legacy(root)
    (root / "runtime" / "reports" / "subjects" / SUBJECT / "step3" / "testing.json").unlink()
    result = acceptance_gate.evaluate(root)
    assert result["verdict"] == "REJECTED"
    assert any(r.startswith("missing subject report modern-history step3 testing")
               for r in result["reasons"]), result["reasons"]
    assert result["subject_reports"]["subjects"][SUBJECT]["step3"]["testing"] == "MISSING"


def test_tampered_canonical_pillar_fails(tmp_path):
    root = _base(tmp_path / "r")
    _seed(root)
    path = root / "runtime" / "reports" / "subjects" / SUBJECT / "step1" / "validation.json"
    entry = json.loads(path.read_text(encoding="utf-8"))
    entry["report"]["checks"] = []  # body edited by hand, recorded hash left as it was
    path.write_text(json.dumps(entry), encoding="utf-8")
    result = acceptance_gate.evaluate(root)
    assert result["verdict"] == "REJECTED"
    assert any("modern-history step1 validation report tampered" in r
               for r in result["reasons"]), result["reasons"]
    assert result["subject_reports"]["sources"][SUBJECT]["step1"]["validation"] == "canonical"


def test_tampered_legacy_pillar_fails(tmp_path):
    root = _base(tmp_path / "r")
    _seed(root)
    _drop_canonical(root)
    path = root / "runtime" / "step4" / "validation_reports" / SUBJECT / "latest_step4_testing.json"
    entry = json.loads(path.read_text(encoding="utf-8"))
    entry["report"]["checks"] = []
    path.write_text(json.dumps(entry), encoding="utf-8")
    result = acceptance_gate.evaluate(root)
    assert result["verdict"] == "REJECTED"
    assert any("modern-history step4 testing report tampered" in r for r in result["reasons"])


def test_unsigned_canonical_pillar_does_not_fall_back(tmp_path):
    """A canonical file stripped of its hash fails; the older legacy PASSED copy is not used."""
    root = _base(tmp_path / "r")
    _seed(root)
    path = root / "runtime" / "reports" / "subjects" / SUBJECT / "step0" / "testing.json"
    entry = json.loads(path.read_text(encoding="utf-8"))
    entry.pop("report_sha256")
    path.write_text(json.dumps(entry), encoding="utf-8")
    result = acceptance_gate.evaluate(root)
    assert result["verdict"] == "REJECTED"
    assert any("modern-history step0 testing report has no report_sha256" in r
               for r in result["reasons"])


def test_failed_pillar_is_failure(tmp_path):
    root = _base(tmp_path / "r")
    _seed(root)
    subject_reports.write_report(root, "step2", "validation", SUBJECT, {
        "status": "FAILED", "ok": False, "checks": [{"name": "x", "ok": False}],
    })
    result = acceptance_gate.evaluate(root)
    assert result["verdict"] == "REJECTED"
    assert "subject modern-history step2 validation status FAILED" in result["reasons"]


def test_empty_tree_is_a_reason(tmp_path):
    root = _base(tmp_path / "r")
    result = acceptance_gate.evaluate(root)
    assert result["verdict"] == "REJECTED"
    assert "no subject-scoped validation/testing reports found" in result["reasons"]


def test_invalid_subject_directory_is_named(tmp_path):
    root = _base(tmp_path / "r")
    _seed(root)
    bad = root / "runtime" / "reports" / "subjects" / "Modern_History" / "step0"
    bad.mkdir(parents=True)
    (bad / "validation.json").write_text("{}", encoding="utf-8")
    result = acceptance_gate.evaluate(root)
    assert result["verdict"] == "REJECTED"
    assert "invalid subject report directory: canonical/Modern_History" in result["reasons"]


def test_gate_no_longer_needs_legacy_paths_for_canonical_subjects():
    source = (STEP5 / "acceptance_gate.py").read_text(encoding="utf-8")
    assert "read_index" in source and "read_report" in source
