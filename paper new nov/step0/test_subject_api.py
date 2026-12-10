"""HTTP tests for per-subject state, intake, and strict gate routes."""
import importlib.util
import json
import re
import sys
import threading
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path

import pytest
from pypdf import PdfWriter

ROOT = Path(__file__).resolve().parents[1]
STEP0 = ROOT / "step0"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(STEP0) not in sys.path:
    sys.path.insert(0, str(STEP0))

spec = importlib.util.spec_from_file_location("step0_subject_api_mod", STEP0 / "server.py")
server = importlib.util.module_from_spec(spec)
spec.loader.exec_module(server)


def _pdf(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    writer = PdfWriter()
    writer.add_blank_page(width=200, height=200)
    with path.open("wb") as handle:
        writer.write(handle)


def _serve(store):
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), server.build_handler(store))
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    return httpd


def _get(port, path):
    return urllib.request.urlopen(f"http://127.0.0.1:{port}{path}", timeout=15)


def _post(port, path, body, token):
    req = urllib.request.Request(
        f"http://127.0.0.1:{port}{path}",
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json", "X-Step0-Token": token},
        method="POST",
    )
    return urllib.request.urlopen(req, timeout=15)


def _token(port):
    html = _get(port, "/").read().decode("utf-8")
    match = re.search(r'name="csrf-token"\s+content="([^"]+)"', html)
    assert match
    return match.group(1)


def test_subject_state_intake_and_gate_routes(tmp_path, monkeypatch):
    monkeypatch.setattr(server, "PROJECT", tmp_path)
    monkeypatch.setattr(server, "RUNTIME", tmp_path / "runtime" / "step0")
    pdf_root = tmp_path / "sources" / "pdfs"
    _pdf(pdf_root / "economy" / "eco.pdf")
    _pdf(pdf_root / "medieval" / "medieval.pdf")
    (tmp_path / "sources" / "notes").mkdir(parents=True)
    store = server.Store([pdf_root], server.RUNTIME, 1)
    assert store.scan()["books_found"] == 2
    fake = lambda *a, **k: {"status": "ok", "text": json.dumps({"subject_id": "medieval-history", "confidence": 0.9, "reason": "Sultanate material"}), "model_used": "fake"}
    monkeypatch.setattr(server, "route_free_completion", fake)
    httpd = _serve(store)
    port = httpd.server_address[1]
    try:
        token = _token(port)
        state = json.load(_get(port, "/api/state"))
        assert state["subjects"]["economy"]["books_total"] == 1
        assert state["subjects"]["medieval-history"]["books_total"] == 1
        assert state["subjects"]["medieval-history"]["step0"]["status"] == "READY"
        scoped = json.load(_get(port, "/api/state?subject_id=economy"))
        assert list(scoped["subjects"]) == ["economy"]
        assert scoped["total_books"] == 1
        with pytest.raises(urllib.error.HTTPError) as missing:
            _get(port, "/api/state?subject_id=not-a-subject")
        assert missing.value.code == 404
        catalog = json.load(_get(port, "/api/catalog?subject_id=economy"))
        assert [b["subject_id"] for b in catalog["books"]] == ["economy"]

        created = json.load(_post(port, "/api/subjects", {"subject_id": "art-culture", "label": "Art and Culture", "description": "Visual arts"}, token))
        assert created["subject"]["subject_id"] == "art-culture"

        for kind in ("implementation", "testing", "validation"):
            report = {"ok": True, "counts": {"passed": 2, "failed": 0, "skipped": 0}, "criteria": ["checked"]}
            res = json.load(_post(port, "/api/pipeline/reports", {"subject_id": "economy", "step": "step0", "kind": kind, "status": "PASSED", "report": report}, token))
            assert res["ok"] is True
        gate = json.load(_get(port, "/api/pipeline/status?subject_id=economy"))
        ui_gate = json.load(_get(port, "/api/pipeline/subject-status?subject_id=economy"))
        assert ui_gate["subjects"]["economy"]["steps"] == gate["steps"]
        assert gate["steps"][0]["status"] == "PASSED"
        assert gate["steps"][1]["status"] == "READY"
        failed = json.load(_post(port, "/api/pipeline/reports", {"subject_id": "economy", "step": "step0", "kind": "validation", "status": "FAILED", "report": {"ok": False, "reason": "non-author criteria failed"}}, token))
        assert failed["gate"]["steps"][1]["status"] == "LOCKED"

        suggestion = json.load(_post(port, "/api/intake/suggest-subject", {"title": "unit 1", "text": "Mughal and Sultanate administration"}, token))
        assert suggestion["suggested_subject"] == "medieval-history"
        assert suggestion["method"] == "ai"
        assigned = json.load(_post(port, "/api/intake/assign", {"subject_id": "art-culture", "title": "Temple note", "text": "Temple architecture in Madhya Pradesh."}, token))
        assert assigned["ok"] is True
        assert assigned["artifact"]["relative_path"].startswith("sources/notes/art-culture/")
        assert (tmp_path / assigned["artifact"]["relative_path"]).is_file()
        reports = json.load(_get(port, "/api/pipeline/reports?subject_id=economy&step=step0"))
        assert reports["count"] == 3
        assert any(item["status"] == "FAILED" for item in reports["reports"])
    finally:
        httpd.shutdown()
        httpd.server_close()

