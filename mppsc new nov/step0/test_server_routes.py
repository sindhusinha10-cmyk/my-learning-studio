"""Focused HTTP regression tests for new and repaired server.py routes across Steps 0-5."""
import hashlib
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


def seed_subject_evidence(root):
    """Amendment 001: the Step 5 gate reads per subject rollups for Steps 0 to 4."""
    step0 = Path(__file__).resolve().parent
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

ROOT = Path(__file__).resolve().parents[1]
STEP0 = ROOT / "step0"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(STEP0) not in sys.path:
    sys.path.insert(0, str(STEP0))

spec = importlib.util.spec_from_file_location("step0_server_routes_mod", STEP0 / "server.py")
server = importlib.util.module_from_spec(spec)
spec.loader.exec_module(server)

from step2.service import Step2Service  # noqa: E402


def _serve(store):
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), server.build_handler(store))
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    return httpd


def _get(port, path):
    return urllib.request.urlopen(f"http://127.0.0.1:{port}{path}", timeout=15)


def _post_json(port, path, body, token):
    data = json.dumps(body).encode("utf-8")
    req = urllib.request.Request(
        f"http://127.0.0.1:{port}{path}",
        data=data,
        headers={"Content-Type": "application/json", "X-Step0-Token": token},
        method="POST",
    )
    return urllib.request.urlopen(req, timeout=15)


def _post_multipart(port, path, subject, filename, file_bytes, token):
    boundary = "----MPPSCTestBoundary7890"
    parts = [
        f"--{boundary}\r\nContent-Disposition: form-data; name=\"subject\"\r\n\r\n{subject}\r\n".encode("utf-8"),
        f"--{boundary}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"{filename}\"\r\nContent-Type: application/octet-stream\r\n\r\n".encode("utf-8"),
        file_bytes,
        f"\r\n--{boundary}--\r\n".encode("utf-8"),
    ]
    body = b"".join(parts)
    req = urllib.request.Request(
        f"http://127.0.0.1:{port}{path}",
        data=body,
        headers={
            "Content-Type": f"multipart/form-data; boundary={boundary}",
            "Content-Length": str(len(body)),
            "X-Step0-Token": token,
        },
        method="POST",
    )
    return urllib.request.urlopen(req, timeout=15)


def _extract_csrf(port):
    html = _get(port, "/").read().decode("utf-8")
    m = re.search(r'name="csrf-token"\s+content="([^"]+)"', html)
    if not m:
        m = re.search(r'const token = "([^"]+)"', html)
    assert m, "csrf token missing from /"
    return m.group(1)


def test_vault_unlock_lock_and_step0_ingest_note_routes(tmp_path, monkeypatch):
    monkeypatch.setattr(server, "PROJECT", tmp_path)
    monkeypatch.setattr(server, "RUNTIME", tmp_path / "runtime" / "step0")
    (tmp_path / "sources" / "pdfs").mkdir(parents=True)
    (tmp_path / "sources" / "notes").mkdir(parents=True)

    store = server.Store([tmp_path / "sources" / "pdfs"], tmp_path / "runtime" / "step0", 1)
    httpd = _serve(store)
    port = httpd.server_address[1]
    try:
        token = _extract_csrf(port)

        # Vault init -> unlock -> check /api/ai/status -> lock
        init_res = json.load(_post_json(
            port,
            "/api/vault/init",
            {"passphrase": "correct-horse-battery", "values": {"OPENROUTER_API_KEY": "sk-or-test-12345"}},
            token,
        ))
        assert init_res["configured"] is True

        unlock_res = json.load(_post_json(
            port,
            "/api/vault/unlock",
            {"passphrase": "correct-horse-battery"},
            token,
        ))
        assert unlock_res["unlocked"] is True
        assert "OPENROUTER_API_KEY" in unlock_res["unlocked_entries"]

        ai_status = json.load(_get(port, "/api/ai/status"))
        assert ai_status["vault"]["unlocked"] is True
        assert ai_status["models"]["configured"] is True

        lock_res = json.load(_post_json(port, "/api/vault/lock", {}, token))
        assert lock_res["unlocked"] is False
        server.clear_runtime_secrets()

        # Step 0 coaching note ingest
        note_res = json.load(_post_json(
            port,
            "/api/step0/note",
            {"title": "MP Facts", "text": "Sanchi stupa in Madhya Pradesh.", "subject": "ancient"},
            token,
        ))
        assert note_res["ok"] is True

        # Step 0 multipart PDF upload
        pdf_res = json.load(_post_multipart(
            port,
            "/api/step0/ingest",
            "modern",
            "sample_book.pdf",
            b"%PDF-1.4\n1 0 obj\n<<>>\nendobj\n%%EOF\n",
            token,
        ))
        assert pdf_res["ok"] is True
        assert pdf_res["scan"]["books_found"] == 1
    finally:
        server.clear_runtime_secrets()
        httpd.shutdown()
        httpd.server_close()


def test_step2_ai_place_and_step3_to_step5_routes(tmp_path, monkeypatch):
    monkeypatch.setattr(server, "PROJECT", tmp_path)
    monkeypatch.setattr(server, "RUNTIME", tmp_path / "runtime" / "step0")
    monkeypatch.setattr(server, "_get_step2_service_instance", lambda: Step2Service(tmp_path))

    # Accept Step 1 gate in tmp_path
    acc_dir = tmp_path / "runtime" / "step1" / "accepted" / "hash1"
    acc_dir.mkdir(parents=True)
    (tmp_path / "runtime" / "step1" / "skeleton.json").write_text(
        json.dumps({"nodes": [{"id": "n1", "title": "MP Heritage", "level": 1, "status": "COVERED"}]}),
        encoding="utf-8",
    )
    (acc_dir / "acceptance.json").write_text(
        json.dumps({"acceptance_status": "ACCEPTED_M4", "is_accepted_toc": True, "accepted_at": "2026-01-01T00:00:00Z"}),
        encoding="utf-8",
    )

    store = server.Store([tmp_path / "sources" / "pdfs"], tmp_path / "runtime" / "step0", 1)
    httpd = _serve(store)
    port = httpd.server_address[1]
    try:
        token = _extract_csrf(port)

        # Step 2 Lane B prompt dispatch & proposals retrieval
        prop = json.load(_post_json(
            port,
            "/api/step2/ai-place",
            {"book_id": "b1", "lane": "B", "node_id": "n1", "mode": "file", "prompt_kind": "step2-placement"},
            token,
        ))
        assert prop["lane"] == "B"
        listed = json.load(_get(port, "/api/step2/proposals?book_id=b1"))
        assert len(listed["proposals"]) == 1

        # Step 3 generate & check
        gen = json.load(_post_json(
            port,
            "/api/step3/generate",
            {
                "chapter_data": {
                    "chapter_id": "ch01",
                    "title": "Madhya Pradesh Heritage",
                    "sections": [
                        {"type": "text", "content": "Sanchi stupa in Madhya Pradesh was surveyed as of 2024."},
                    ],
                }
            },
            token,
        ))
        assert gen["ok"] is True
        assert "ch01.html" in gen["generated"]

        chk = json.load(_post_json(port, "/api/step3/check", {}, token))
        assert chk["ok"] is True

        # Step 4 assemble
        asm = json.load(_post_json(port, "/api/step4/assemble", {"book_title": "Test MPPSC Book"}, token))
        assert asm["ok"] is True
        assert (tmp_path / "runtime" / "step4" / "book.html").is_file()

        # Step 5 manifest -> HELD_STEP3 before owner sign-off (fail-closed)
        seed_subject_evidence(tmp_path)
        s5_manifest = json.load(_post_json(port, "/api/step5/manifest", {}, token))
        assert s5_manifest["verdict"] == "HELD_STEP3"

        # Step 5 explicit sign-off -> ACCEPTED
        s5_signed = json.load(_post_json(port, "/api/step5/sign-off", {"signed_by": "Owner"}, token))
        assert s5_signed["verdict"] == "ACCEPTED"

        # Revoke sign-off -> HELD_STEP3 again
        s5_revoked = json.load(_post_json(port, "/api/step5/sign-off", {"revoke": True}, token))
        assert s5_revoked["verdict"] == "HELD_STEP3"
    finally:
        httpd.shutdown()
        httpd.server_close()


def _post_status(port, path, body, token):
    """Return (http_status, parsed_json) for a POST that may be rejected."""
    try:
        response = _post_json(port, path, body, token)
        return response.status, json.load(response)
    except urllib.error.HTTPError as exc:
        return exc.code, json.loads(exc.read().decode("utf-8"))


def test_subject_step_routes_guard_inputs_and_never_auto_accept(tmp_path, monkeypatch):
    """The subject Step 2-5 routes reject bad input and keep the Owner gate closed."""
    monkeypatch.setattr(server, "PROJECT", tmp_path)
    monkeypatch.setattr(server, "RUNTIME", tmp_path / "runtime" / "step0")
    store = server.Store([tmp_path / "sources" / "pdfs"], tmp_path / "runtime" / "step0", 1)
    httpd = _serve(store)
    port = httpd.server_address[1]
    try:
        token = _extract_csrf(port)

        bad, body = _post_status(port, "/api/step2/assemble", {"subject": "Bad Subject!"}, token)
        assert bad == 400 and "error" in body

        bad, body = _post_status(port, "/api/step3/teach", {"subject": "modern-history"}, token)
        assert bad == 400 and "step2/assemble" in body["error"]

        bad, body = _post_status(port, "/api/step4/book", {"subject": "modern-history"}, token)
        assert bad == 400 and "step3/teach" in body["error"]

        ok, release = _post_status(port, "/api/step5/release", {"subject": "modern-history"}, token)
        assert ok == 200
        assert release["subject"] == "modern-history"
        assert release["acceptance"] is False
        assert release["owner_gate_auto_accepted"] is False
        assert release["verdict"] in ("REJECTED", "HELD_STEP3")
        assert (tmp_path / "runtime" / "reports" / "subjects" / "modern-history"
                / "step5" / "final_verdict.json").is_file()
    finally:
        httpd.shutdown()
        httpd.server_close()



def _prepared_toc_sha(entries):
    """The exact hash the prepared-toc route recomputes for the artifact."""
    return hashlib.sha256(
        json.dumps(entries, sort_keys=True, ensure_ascii=False).encode("utf-8")
    ).hexdigest()


def _prepared_toc_fixture(tmp_path):
    """Write a prepared TOC artifact for one subject and return its entries."""
    subject = "modern-history"
    root = tmp_path / "runtime" / "step1" / subject
    root.mkdir(parents=True)
    entries = [
        {"id": "n1", "title": "Revolt of 1857", "level": 1, "book_id": "b1",
         "sheet_start": 1, "sheet_end": 4},
        {"id": "n2", "title": "Sanchi Stupa", "level": 1, "book_id": "b1",
         "sheet_start": 5, "sheet_end": 9},
    ]
    (root / "toc.json").write_text(
        json.dumps({"toc": entries, "books": [{"book_id": "b1"}]}), encoding="utf-8")
    (root / "skeleton.json").write_text(
        json.dumps({"nodes": [{"id": "n1"}, {"id": "n2"}]}), encoding="utf-8")
    return subject, root, entries


def _write_acceptance(root, run_name, payload):
    acc_dir = root / "accepted" / run_name
    acc_dir.mkdir(parents=True)
    (acc_dir / "acceptance.json").write_text(json.dumps(payload), encoding="utf-8")


def test_prepared_toc_accepts_only_the_signed_hash(tmp_path, monkeypatch):
    """A handoff whose prepared hash matches the artifact still reads as accepted."""
    monkeypatch.setattr(server, "PROJECT", tmp_path)
    monkeypatch.setattr(server, "RUNTIME", tmp_path / "runtime" / "step0")
    subject, root, entries = _prepared_toc_fixture(tmp_path)
    _write_acceptance(root, "b" * 64, {
        "acceptance_status": "ACCEPTED_M4",
        "is_accepted_toc": True,
        "accepted_by": "Owner",
        "subject_slug": subject,
        "prepared_toc_sha256": _prepared_toc_sha(entries),
    })
    store = server.Store([tmp_path / "sources" / "pdfs"], tmp_path / "runtime" / "step0", 1)
    httpd = _serve(store)
    port = httpd.server_address[1]
    try:
        payload = json.load(_get(port, "/api/step1/prepared-toc?subject=" + subject))
        assert payload["prepared_toc_sha256"] == _prepared_toc_sha(entries)
        assert payload["is_accepted"] is True
        assert payload["acceptance_stale"] is False
        assert payload["acceptance"] is not None
    finally:
        httpd.shutdown()
        httpd.server_close()


def test_prepared_toc_marks_a_stale_hash_acceptance_not_accepted(tmp_path, monkeypatch):
    """An acceptance recorded against different bytes must not keep the gate open."""
    monkeypatch.setattr(server, "PROJECT", tmp_path)
    monkeypatch.setattr(server, "RUNTIME", tmp_path / "runtime" / "step0")
    subject, root, entries = _prepared_toc_fixture(tmp_path)
    _write_acceptance(root, "c" * 64, {
        "acceptance_status": "ACCEPTED_M4",
        "is_accepted_toc": True,
        "accepted_by": "Owner",
        "subject_slug": subject,
        "prepared_toc_sha256": "f" * 64,
    })
    assert "f" * 64 != _prepared_toc_sha(entries)
    store = server.Store([tmp_path / "sources" / "pdfs"], tmp_path / "runtime" / "step0", 1)
    httpd = _serve(store)
    port = httpd.server_address[1]
    try:
        payload = json.load(_get(port, "/api/step1/prepared-toc?subject=" + subject))
        assert payload["is_accepted"] is False
        assert payload["acceptance_stale"] is True
        assert payload["acceptance"] is None
        assert isinstance(payload["acceptance_stale_reason"], str)
        assert payload["acceptance_stale_reason"]
    finally:
        httpd.shutdown()
        httpd.server_close()
