"""Milestone 1 tests: migration, catalog scan, transcript registration, preview/download, auth, path safety."""
import hashlib
import os
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from pypdf import PdfWriter
from sqlalchemy import create_engine

BACKEND_DIR = Path(__file__).resolve().parents[1]
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

# create_app() applies alembic migrations on startup, so this module cannot test
# the app honestly without alembic. Skip instead of failing collection or faking
# a pass; backend/tests/test_book_state.py covers the Phase 3 work without alembic.
pytest.importorskip("alembic")

from alembic.autogenerate import compare_metadata  # noqa: E402
from alembic.migration import MigrationContext  # noqa: E402

from step0_backend.app import create_app  # noqa: E402
from step0_backend.config import Root, Settings  # noqa: E402
from step0_backend.models import Base  # noqa: E402

TOKEN = "test-token-123"
AUTH = {"Authorization": f"Bearer {TOKEN}"}


def make_pdf(path: Path, pages: int) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    w = PdfWriter()
    for _ in range(pages):
        w.add_blank_page(width=200, height=200)
    with path.open("wb") as fh:
        w.write(fh)


@pytest.fixture
def env(tmp_path):
    src = tmp_path / "src"
    tr = tmp_path / "tr"
    make_pdf(src / "history" / "modern.pdf", 3)
    make_pdf(src / "economy" / "eco.pdf", 2)
    (tr / "ocr").mkdir(parents=True)
    (tr / "ocr" / "modern.md").write_text("# Modern\n\nसामग्री\n", encoding="utf-8")
    (tr / "ocr" / "bad.txt").write_bytes(b"\xff\xfe\x00broken")
    settings = Settings(db_path=tmp_path / "rt" / "step0.sqlite",
                        source_roots=[Root("src", src.resolve(), None)],
                        transcript_roots=[Root("tr", tr.resolve(), None)], token=TOKEN)
    app = create_app(settings)
    client = TestClient(app)
    return {"client": client, "src": src, "tr": tr, "settings": settings, "app": app}


def scan(client):
    r = client.post("/api/v1/step0/imports/scan", headers=AUTH)
    assert r.status_code == 200, r.text
    return r.json()["summary"]


def test_migrations_match_models(env):
    eng = create_engine(env["settings"].database_url)
    with eng.connect() as conn:
        diff = compare_metadata(MigrationContext.configure(conn), Base.metadata)
    assert diff == []


def test_health_is_open_and_other_routes_need_token(env):
    c = env["client"]
    assert c.get("/api/v1/step0/health").json()["status"] == "ok"
    r = c.get("/api/v1/step0/books")
    assert r.status_code == 401
    assert r.json()["error"]["code"] == "UNAUTHORIZED"
    assert c.get("/api/v1/step0/books", headers={"Authorization": "Bearer wrong"}).status_code == 401


def test_app_refuses_to_start_without_token(tmp_path):
    with pytest.raises(RuntimeError):
        create_app(Settings(db_path=tmp_path / "x.sqlite", token=""))


def test_scan_registers_books_with_hashes_and_pages(env):
    c = env["client"]
    s = scan(c)
    assert s["books"]["new"] == 2
    books = c.get("/api/v1/step0/books", headers=AUTH).json()["items"]
    by_name = {b["filename"]: b for b in books}
    assert by_name["modern.pdf"]["page_count"] == 3
    assert by_name["modern.pdf"]["subject"] == "history"
    expected = hashlib.sha256((env["src"] / "history" / "modern.pdf").read_bytes()).hexdigest()
    assert by_name["modern.pdf"]["sha256"] == expected


def test_rescan_is_idempotent_and_detects_change_and_missing(env):
    c = env["client"]
    scan(c)
    again = scan(c)
    assert again["books"]["new"] == 0 and again["books"]["unchanged"] == 2
    make_pdf(env["src"] / "economy" / "eco.pdf", 5)  # content changes
    os.remove(env["src"] / "history" / "modern.pdf")  # file removed
    s = scan(c)
    assert s["books"]["changed"] == 1
    assert s["books"]["missing"] == 1
    books = {b["filename"]: b for b in c.get("/api/v1/step0/books", headers=AUTH).json()["items"]}
    assert books["eco.pdf"]["status"] == "CHANGED" and books["eco.pdf"]["page_count"] == 5
    assert books["modern.pdf"]["status"] == "MISSING"


def test_transcripts_are_registered_unverified_and_not_bound(env):
    c = env["client"]
    s = scan(c)
    assert s["transcripts"]["seen"] == 2
    items = {t["filename"]: t for t in c.get("/api/v1/step0/transcripts", headers=AUTH).json()["items"]}
    assert items["modern.md"]["state"] == "EXISTING_UNVERIFIED"
    assert items["modern.md"]["bound_book_id"] is None
    assert items["bad.txt"]["state"] == "INVALID_UTF8"
    assert items["bad.txt"]["utf8_valid"] is False


def test_name_match_is_candidate_only_not_binding(env):
    c = env["client"]
    scan(c)
    books = c.get("/api/v1/step0/books", headers=AUTH).json()["items"]
    modern = next(b for b in books if b["filename"] == "modern.pdf")
    # 'modern.md' matches 'modern.pdf' by normalized stem; it must remain an unverified candidate.
    assert modern["transcript"]["bound"] is None
    assert modern["transcript"]["candidate_count"] == 1
    body = c.get(f"/api/v1/step0/books/{modern['id']}/transcripts", headers=AUTH).json()
    assert body["bound"] is None and len(body["candidates"]) == 1


def test_preview_is_bounded_and_utf8_safe(env):
    c = env["client"]
    scan(c)
    t = next(t for t in c.get("/api/v1/step0/transcripts", headers=AUTH).json()["items"] if t["filename"] == "modern.md")
    r = c.get(f"/api/v1/step0/transcripts/{t['id']}/preview", params={"limit": 4}, headers=AUTH).json()
    assert r["total_bytes"] == len((env["tr"] / "ocr" / "modern.md").read_bytes())
    assert "\ufffd" not in r["text"]
    full = c.get(f"/api/v1/step0/transcripts/{t['id']}/preview", headers=AUTH).json()
    assert full["text"] == (env["tr"] / "ocr" / "modern.md").read_bytes().decode("utf-8") and full["eof"] is True


def test_download_returns_exact_bytes_with_hash(env):
    c = env["client"]
    scan(c)
    t = next(t for t in c.get("/api/v1/step0/transcripts", headers=AUTH).json()["items"] if t["filename"] == "modern.md")
    r = c.get(f"/api/v1/step0/transcripts/{t['id']}/download", headers=AUTH)
    assert r.status_code == 200
    assert r.content == (env["tr"] / "ocr" / "modern.md").read_bytes()
    assert r.headers["X-Content-SHA256"] == t["sha256"]


def test_stale_file_is_refused_until_rescanned(env):
    c = env["client"]
    scan(c)
    t = next(t for t in c.get("/api/v1/step0/transcripts", headers=AUTH).json()["items"] if t["filename"] == "modern.md")
    (env["tr"] / "ocr" / "modern.md").write_text("edited", encoding="utf-8")
    r = c.get(f"/api/v1/step0/transcripts/{t['id']}/download", headers=AUTH)
    assert r.status_code == 409 and r.json()["error"]["code"] == "STALE_CATALOG"


def test_unknown_ids_and_planned_routes(env):
    c = env["client"]
    assert c.get("/api/v1/step0/books/bk_nope", headers=AUTH).status_code == 404
    assert c.get("/api/v1/step0/transcripts/tr_nope/preview", headers=AUTH).status_code == 404
    r = c.post("/api/v1/step0/books/bk_nope/conversions", headers=AUTH)
    assert r.status_code == 501 and r.json()["error"]["code"] == "NOT_IMPLEMENTED"


def test_traversal_and_symlink_are_refused(env, tmp_path):
    from step0_backend.inventory import PathRefused, safe_file
    root = Root("tr", env["tr"].resolve(), None)
    with pytest.raises(PathRefused):
        safe_file(root, "../src/history/modern.pdf")
    with pytest.raises(PathRefused):
        safe_file(root, "/etc/passwd")
    outside = tmp_path / "outside.md"
    outside.write_text("secret", encoding="utf-8")
    link = env["tr"] / "ocr" / "link.md"
    try:
        os.symlink(outside, link)
    except (OSError, NotImplementedError) as exc:
        pytest.skip(f"symlink creation not permitted on this host: {exc}")
    with pytest.raises(PathRefused):
        safe_file(root, "ocr/link.md")
    scan(env["client"])  # scanner must skip symlinks, not register them
    names = [t["filename"] for t in env["client"].get("/api/v1/step0/transcripts", headers=AUTH).json()["items"]]
    assert "link.md" not in names


def test_scan_events_recorded(env):
    c = env["client"]
    scan(c)
    ev = c.get("/api/v1/step0/imports/events", headers=AUTH).json()["items"]
    assert ev and ev[0]["kind"] == "scan"
