"""FastAPI tests for per-subject status, reports, and intake assignment."""
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from pypdf import PdfWriter

BACKEND_DIR = Path(__file__).resolve().parents[1]
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

pytest.importorskip("alembic")

from step0_backend import app as app_module  # noqa: E402
from step0_backend.app import create_app  # noqa: E402
from step0_backend.config import Root, Settings  # noqa: E402

TOKEN = "test-token-123"
AUTH = {"Authorization": f"Bearer {TOKEN}"}


def _pdf(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    writer = PdfWriter()
    writer.add_blank_page(width=200, height=200)
    with path.open("wb") as handle:
        writer.write(handle)


def _client(tmp_path):
    src = tmp_path / "src"
    _pdf(src / "economy" / "eco.pdf")
    _pdf(src / "medieval" / "medieval.pdf")
    settings = Settings(db_path=tmp_path / "rt" / "step0.sqlite",
                        source_roots=[Root("src", src.resolve(), None)],
                        transcript_roots=[Root("tr", (tmp_path / "tr").resolve(), None)],
                        token=TOKEN, runtime_dir=tmp_path / "rt")
    return TestClient(create_app(settings)), src


def test_subject_state_reports_and_intake(tmp_path, monkeypatch):
    client, src = _client(tmp_path)
    monkeypatch.setattr(app_module, "PROJECT_DIR", tmp_path)
    monkeypatch.setattr(app_module, "suggest_subject", lambda *a, **k: {
        "ok": True, "suggested_subject": "medieval-history", "suggested_subject_label": "Medieval History",
        "confidence": 0.9, "reason": "Sultanate material", "existing_subjects": [], "method": "ai", "model": "fake",
    })
    scan = client.post("/api/v1/step0/imports/scan", headers=AUTH)
    assert scan.status_code == 200, scan.text

    state = client.get("/api/v1/step0/pipeline/status", headers=AUTH)
    assert state.status_code == 200
    body = state.json()
    assert body["subjects"]["economy"]["books_total"] == 1
    assert body["subjects"]["medieval-history"]["books_total"] == 1
    assert body["subjects"]["economy"]["step1"]["status"] == "LOCKED"

    scoped = client.get("/api/v1/step0/pipeline/status?subject_id=economy", headers=AUTH).json()
    assert list(scoped["subjects"]) == ["economy"]
    assert scoped["books_total"] == 1
    assert client.get("/api/v1/step0/pipeline/status?subject_id=nope", headers=AUTH).status_code == 404

    created = client.post("/api/v1/step0/subjects", headers=AUTH, json={"subject_id": "art-culture", "label": "Art and Culture", "description": "Visual arts"})
    assert created.status_code == 201, created.text
    assert created.json()["subject"]["subject_id"] == "art-culture"
    duplicate = client.post("/api/v1/step0/subjects", headers=AUTH, json={"subject_id": "art-culture", "label": "Different"})
    assert duplicate.status_code == 409

    for kind in ("implementation", "testing", "validation"):
        res = client.post("/api/v1/step0/pipeline/reports", headers=AUTH, json={
            "subject_id": "economy", "step": "step0", "kind": kind, "status": "PASSED",
            "report": {"ok": True, "counts": {"passed": 2, "failed": 0, "skipped": 0}, "criteria": ["checked"]},
        })
        assert res.status_code == 201, res.text
    gate = client.get("/api/v1/step0/pipeline/gates?subject_id=economy", headers=AUTH).json()
    assert gate["steps"][0]["status"] == "PASSED"
    assert gate["steps"][1]["status"] == "READY"
    failed = client.post("/api/v1/step0/pipeline/reports", headers=AUTH, json={
        "subject_id": "economy", "step": "step0", "kind": "validation", "status": "FAILED",
        "report": {"ok": False, "reason": "criteria failed"},
    })
    assert failed.status_code == 201
    assert failed.json()["gate"]["steps"][1]["status"] == "LOCKED"

    suggestion = client.post("/api/v1/step0/intake/suggest-subject", headers=AUTH, json={"text": "Sultanate administration"})
    assert suggestion.status_code == 200
    assert suggestion.json()["suggested_subject"] == "medieval-history"

    books = client.get("/api/v1/step0/books", headers=AUTH).json()["items"]
    economy_book = next(b for b in books if b["subject"] == "economy")
    assigned = client.post("/api/v1/step0/intake/assign", headers=AUTH, json={"subject_id": "art-culture", "book_id": economy_book["id"]})
    assert assigned.status_code == 200, assigned.text
    updated = client.get(f"/api/v1/step0/books/{economy_book['id']}", headers=AUTH).json()
    assert updated["subject"] == "art-culture"
    art = client.get("/api/v1/step0/pipeline/status?subject_id=art-culture", headers=AUTH).json()
    assert art["subjects"]["art-culture"]["books_total"] == 1
    assert art["subjects"]["art-culture"]["book_ids"] == [economy_book["id"]]

    note = client.post("/api/v1/step0/intake/assign", headers=AUTH, json={"subject_id": "art-culture", "title": "Temple note", "text": "Temple architecture."})
    assert note.status_code == 200, note.text
    assert (tmp_path / note.json()["artifact"]["relative_path"]).is_file()

    reports = client.get("/api/v1/step0/pipeline/reports?subject_id=economy&step=step0", headers=AUTH)
    assert reports.status_code == 200
    assert reports.json()["count"] == 3
    assert any(item["status"] == "FAILED" for item in reports.json()["items"])

