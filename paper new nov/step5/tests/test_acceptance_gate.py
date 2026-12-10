"""Tests for step5 acceptance_gate.evaluate(root_dir).

Schema taken from acceptance_gate.py:
  runtime/step5/manifest.json          {relative_path: sha256}
  runtime/step3/checker_results.json   {"checkers": [{"name", "ok"}, ...]} or name->ok map
  runtime/step5/owner_acceptance.json  {status: "signed", artifact_sha256, signed_by, signed_at}
evaluate() also writes runtime/step5/verdict.json inside the temp root.
"""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import acceptance_gate  # noqa: E402

BOOK_REL = "runtime/step4/book.html"
BOOK_BYTES = b"<html>book</html>"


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

def _build_root(root: Path, *, owner=True, tamper=False) -> Path:
    book = root / BOOK_REL
    book.parent.mkdir(parents=True, exist_ok=True)
    # The manifest records the hash of the reviewed bytes; tampering changes
    # the file on disk afterwards so the recorded hash no longer matches.
    book.write_bytes(b"<html>changed after review</html>" if tamper else BOOK_BYTES)
    _write_json(root / "runtime" / "step5" / "manifest.json", {BOOK_REL: _sha(BOOK_BYTES)})
    _write_json(root / "runtime" / "step3" / "checker_results.json",
                {"checkers": [{"name": "text", "ok": True}, {"name": "links", "ok": True}]})
    if owner:
        _write_json(root / "runtime" / "step5" / "owner_acceptance.json", {
            "status": "signed",
            "artifact_sha256": _sha(BOOK_BYTES),
            "signed_by": "owner",
            "signed_at": "2025-01-01T00:00:00Z",
        })
    _seed_subject_evidence(root)
    return root


def test_missing_owner_file_is_held_step3(tmp_path):
    root = _build_root(tmp_path / "r", owner=False)
    result = acceptance_gate.evaluate(root)
    assert result["verdict"] == acceptance_gate.HELD_STEP3 == "HELD_STEP3"
    assert any("owner acceptance missing" in r for r in result["reasons"])


def test_hash_mismatch_is_rejected(tmp_path):
    root = _build_root(tmp_path / "r", tamper=True)
    result = acceptance_gate.evaluate(root)
    assert result["verdict"] == "REJECTED"
    assert any("sha256 mismatch" in r for r in result["reasons"])


def test_all_good_is_accepted(tmp_path):
    root = _build_root(tmp_path / "r")
    result = acceptance_gate.evaluate(root)
    assert result["verdict"] == "ACCEPTED"
    assert result["reasons"] == []
    assert (root / "runtime" / "step5" / "verdict.json").is_file()
