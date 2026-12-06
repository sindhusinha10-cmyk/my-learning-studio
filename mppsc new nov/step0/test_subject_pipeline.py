"""Per-subject counts, strict report gates, and intake suggestion tests."""
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
STEP0 = ROOT / "step0"
if str(STEP0) not in sys.path:
    sys.path.insert(0, str(STEP0))

from intake_assist import suggest_subject  # noqa: E402
from notes_ingest import ingest_text  # noqa: E402
from subject_pipeline import STEPS, SubjectPipeline, pipeline_status  # noqa: E402


def _books():
    return [
        {"id": "a", "title": "Ancient India", "relative_path": "sources/pdfs/ancient/ancient.pdf", "md": {"id": "j1"}},
        {"id": "b", "title": "Medieval India", "relative_path": "sources/pdfs/medieval/medieval.pdf", "latest": {"status": "RUNNING"}},
        {"id": "c", "title": "Modern India", "relative_path": "sources/pdfs/modern/modern.pdf", "md": {"id": "j2"}, "latest": {"status": "COMPLETED"}},
        {"id": "d", "title": "Economy", "relative_path": "sources/pdfs/economy/eco.pdf", "latest": {"status": "QUEUED"}},
        {"id": "e", "title": "Locked PDF", "relative_path": "sources/pdfs/other/locked.pdf", "latest": {"status": "ERROR", "error": "PDF is encrypted"}},
    ]


def test_subject_counts_are_independent_and_periods_are_not_collapsed(tmp_path):
    status = pipeline_status(tmp_path, _books())
    ancient = status["subjects"]["ancient-history"]
    medieval = status["subjects"]["medieval-history"]
    modern = status["subjects"]["modern-history"]
    economy = status["subjects"]["economy"]
    assert (ancient["books_total"], ancient["books_with_md"]) == (1, 1)
    assert (medieval["books_total"], medieval["books_with_md"], medieval["running_count"]) == (1, 0, 1)
    assert (modern["books_total"], modern["books_with_md"]) == (1, 1)
    assert (economy["books_total"], economy["books_with_md"], economy["queued_count"]) == (1, 0, 1)
    assert ancient["step1"]["status"] == "LOCKED"
    assert status["subjects"]["modern-history"]["steps"][0]["status"] == "READY"


def test_scoped_status_returns_only_one_subject(tmp_path):
    status = pipeline_status(tmp_path, _books(), "economy")
    assert list(status["subjects"]) == ["economy"]
    assert status["selected_subject_id"] == "economy"
    assert status["books_total"] == 1
    assert status["queued_count"] == 1


def test_step_one_stays_locked_until_all_three_reports_pass(tmp_path):
    pipe = SubjectPipeline(tmp_path)
    pipe.ledger.record("economy", "step0", "implementation", {"ok": True, "counts": {"passed": 4, "failed": 0, "skipped": 1}})
    gate = pipe.ledger.subject_gate("economy")
    assert gate["steps"][0]["status"] == "READY"
    assert gate["steps"][1]["status"] == "LOCKED"
    pipe.ledger.record("economy", "step0", "testing", {"ok": True, "counts": {"passed": 3, "failed": 0, "skipped": 0}})
    assert pipe.ledger.subject_gate("economy")["steps"][1]["status"] == "LOCKED"
    pipe.ledger.record("economy", "step0", "validation", {"ok": True, "criteria": ["non-author reviewer"]})
    gate = pipe.ledger.subject_gate("economy")
    assert gate["steps"][0]["status"] == "PASSED"
    assert gate["steps"][1]["status"] == "READY"
    assert gate["gate"]["next_step"] == "step1"


def test_a_failed_report_body_cannot_be_recorded_as_passed(tmp_path):
    pipe = SubjectPipeline(tmp_path)
    report = pipe.ledger.record("economy", "step0", "implementation", {"ok": False, "reason": "build failed"}, status="PASSED")
    assert report["status"] == "FAILED"
    assert pipe.ledger.read("economy", "step0", "implementation")["status"] == "FAILED"


def test_failed_upstream_report_relocks_downstream(tmp_path):
    pipe = SubjectPipeline(tmp_path)
    for kind in ("implementation", "testing", "validation"):
        pipe.ledger.record("economy", "step0", kind, {"ok": True})
    assert pipe.ledger.subject_gate("economy")["steps"][1]["status"] == "READY"
    pipe.ledger.record("economy", "step0", "validation", {"ok": False, "reason": "independent reviewer rejected"})
    gate = pipe.ledger.subject_gate("economy")
    assert gate["steps"][0]["status"] == "FAILED"
    assert gate["steps"][1]["status"] == "LOCKED"


def test_report_tampering_is_detected(tmp_path):
    pipe = SubjectPipeline(tmp_path)
    recorded = pipe.ledger.record("economy", "step0", "testing", {"ok": True, "counts": {"passed": 2, "failed": 0, "skipped": 0}})
    assert recorded["html_report"]
    assert (tmp_path / "reports" / "subjects" / "economy" / "step0" / "testing" / recorded["html_report"]).is_file()
    path = pipe.ledger.report_path("economy", "step0", "testing")
    entry = json.loads(path.read_text(encoding="utf-8"))
    entry["report"]["counts"]["passed"] = 999
    path.write_text(json.dumps(entry), encoding="utf-8")
    report = pipe.ledger.read("economy", "step0", "testing")
    assert report["status"] == "FAILED"
    assert report["tampered"] is True
    assert pipe.ledger.subject_gate("economy")["steps"][0]["status"] == "FAILED"


def test_custom_subject_and_safe_note_directory(tmp_path):
    pipe = SubjectPipeline(tmp_path)
    created = pipe.registry.create("art-culture", "Art and Culture", "Visual arts and heritage")
    assert created["subject_id"] == "art-culture"
    assert pipe.registry.resolve("Art and Culture")["subject_id"] == "art-culture"
    result = ingest_text("Temple architecture in Madhya Pradesh.", "temple note", "art-culture", tmp_path, allow_custom_subject=True)
    assert result["ok"] is True
    assert result["relative_path"].startswith("sources/notes/art-culture/")
    assert (tmp_path / result["relative_path"]).is_file()


def test_suggestion_uses_ai_result_only_when_subject_is_known(tmp_path):
    pipe = SubjectPipeline(tmp_path)
    fake = lambda *a, **k: {"status": "ok", "text": json.dumps({"subject_id": "medieval-history", "confidence": 0.91, "reason": "Sultanate material"}), "model_used": "fake"}
    result = suggest_subject("Mughal and Sultanate administration", "unit 1", pipe.registry, router=fake)
    assert result["suggested_subject"] == "medieval-history"
    assert result["method"] == "ai"
    assert result["confidence"] == 0.91
    bogus = lambda *a, **k: {"status": "ok", "text": json.dumps({"subject_id": "invented-subject", "confidence": 0.99})}
    fallback = suggest_subject("Sanchi stupa and ancient inscriptions", "unit 2", pipe.registry, router=bogus)
    assert fallback["suggested_subject"] == "ancient-history"
    assert fallback["method"] == "keyword"

