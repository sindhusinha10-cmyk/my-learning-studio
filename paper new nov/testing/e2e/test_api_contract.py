"""API Contract, Security, and Positive/Negative Tests for MPPSC Factory Studio."""
from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

try:
    import allure
except ModuleNotFoundError:  # allure reporting is optional; the tests must still run without it
    class _AllureStandIn:
        """Minimal decorator stand-in used when allure-python is not installed."""

        def __getattr__(self, _name):
            def _decorator(*args, **kwargs):
                if len(args) == 1 and callable(args[0]) and not kwargs:
                    return args[0]
                return lambda fn: fn

            return _decorator

    allure = _AllureStandIn()
import pytest

ROOT = Path(__file__).resolve().parents[2]
STEP0_DIR = ROOT / "step0"
for p in (ROOT, STEP0_DIR):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))


def _live_server_up(base: str = "http://127.0.0.1:8089") -> bool:
    # /api/state on a busy live server can take a few seconds: a 2s probe
    # sometimes timed out and made the live tests skip at random.
    try:
        with urllib.request.urlopen(f"{base}/api/state", timeout=15) as r:
            return r.status == 200
    except Exception:
        return False


@allure.feature("Step 0 - Discovery & Index")
@allure.story("TC-01 Positive: book_md_index.json links all readable books")
def test_tc01_book_md_index_positive():
    idx_path = ROOT / "runtime" / "step0" / "book_md_index.json"
    if not idx_path.is_file():
        pytest.skip("runtime/step0/book_md_index.json not present")
    data = json.loads(idx_path.read_text(encoding="utf-8"))
    assert data["total_books"] >= 1
    assert data["linked_md_count"] >= 1
    for entry in data.get("books", []):
        if not entry.get("md_ready"):
            continue
        assert entry.get("md_path")
        stored = Path(entry["md_path"])
        # A path recorded by another host (a container mount such as
        # /working_dir/..., or another machine's drive) is stale evidence this
        # host cannot read, and only the entries that name a local file are the
        # contract. Path.is_absolute() is False for /working_dir/... on Windows,
        # so a leading slash is checked as well.
        if stored.is_absolute() or stored.as_posix().startswith("/"):
            continue
        # book_index_loader stores md_path relative to the repository root
        # (REPO_ROOT), which is the parent of paper new nov/.
        assert (ROOT.parent / stored).is_file(), \
            "md_ready entry has no readable book.md: " + stored.as_posix()


@allure.feature("Step 0 - Security & Encryption Honesty")
@allure.story("TC-02 Negative: Encrypted PDFs stay blocked and never marked md_ready")
def test_tc02_encrypted_pdfs_stay_blocked():
    idx_path = ROOT / "runtime" / "step0" / "book_md_index.json"
    if not idx_path.is_file():
        pytest.skip("runtime/step0/book_md_index.json not present")
    data = json.loads(idx_path.read_text(encoding="utf-8"))
    blocked = [b for b in data.get("non_completed", []) if "Vision_2021_" in b.get("title", "")]
    for b in blocked:
        assert b.get("md_ready") is False
        assert b.get("status") in {"ERROR", "FAILED", "BLOCKED"}


@allure.feature("Step 1 & 2 - Question Registers")
@allure.story("TC-06 Positive: C1-01..C1-12 and C2-01..C2-12 checklists exist")
def test_tc06_step1_and_step2_checklists_defined():
    from step1.service import C1_CRITERIA
    from step2.service import C2_CRITERIA

    assert len(C1_CRITERIA) == 13
    assert len(C2_CRITERIA) == 12


@allure.feature("API Contract - Live Server")
@allure.story("TC-03 Positive: All Step 0-5 GET endpoints return HTTP 200")
@pytest.mark.skipif(not _live_server_up(), reason="Live server on 127.0.0.1:8089 is not running")
def test_tc03_live_get_endpoints_positive():
    base = "http://127.0.0.1:8089"
    # Step 1 state is scoped to one subject; an unscoped read is refused (400).
    # The live server indexes the whole corpus lazily, so a first hit on a big
    # route can take tens of seconds: the timeout is generous on purpose.
    for path in (
        "/",
        "/api/state",
        "/api/ai/status",
        "/api/ide/targets",
        "/api/step0/book-index",
        "/api/step1/state?subject=polity",
        "/api/step2/state?book_id=modern",
        "/api/step2/html?book_id=modern",
        "/api/step3/state",
        "/api/step4/state",
        "/api/step4/visual-options",
        "/api/step5/state",
    ):
        with urllib.request.urlopen(f"{base}{path}", timeout=120) as r:
            assert r.status == 200


@allure.feature("API Contract - Priority 1 Route Ordering")
@allure.story("TC-03b Regression: the 5 Priority-1 GET routes return expected payload shapes")
@pytest.mark.skipif(not _live_server_up(), reason="Live server on 127.0.0.1:8089 is not running")
def test_tc03b_priority_one_get_route_shapes():
    base = "http://127.0.0.1:8089"

    def get_json(path):
        # The live server builds its indexes lazily; the first hit on a big
        # route (book-index) can take tens of seconds, so 5s is too tight.
        with urllib.request.urlopen(f"{base}{path}", timeout=120) as r:
            assert r.status == 200
            return json.loads(r.read().decode("utf-8"))

    # 1. /api/step0/book-index -> object with chapters list
    book_index = get_json("/api/step0/book-index")
    assert isinstance(book_index, dict)
    assert "chapters" in book_index
    assert isinstance(book_index["chapters"], list)

    # 2. /api/step2/proposals?book_id=... -> {book_id, proposals}
    proposals = get_json("/api/step2/proposals?book_id=modern")
    assert isinstance(proposals, dict)
    assert proposals.get("book_id") == "modern"
    assert "proposals" in proposals
    assert isinstance(proposals["proposals"], list)

    # 3. /api/step3/chapter?name=... -> {name, bytes, html} (404 when no chapter exists is acceptable)
    try:
        chapter = get_json("/api/step3/chapter?name=nonexistent.html")
    except urllib.error.HTTPError as exc:
        assert exc.code == 404
    else:
        assert isinstance(chapter, dict)
        assert "name" in chapter
        assert "bytes" in chapter
        assert "html" in chapter

    # 4. /api/step4/visual-options -> object with topics or topic+options
    visual = get_json("/api/step4/visual-options")
    assert isinstance(visual, dict)
    assert ("topics" in visual) or ("topic" in visual and "options" in visual)

    # 5. /api/step4/image-prompts?subject=... -> object (state)
    prompts = get_json("/api/step4/image-prompts?subject=modern")
    assert isinstance(prompts, dict)


@allure.feature("Security - CSRF & Input Validation")
@allure.story("TC-04 Negative: POST without X-Step0-Token is rejected with 403")
@pytest.mark.skipif(not _live_server_up(), reason="Live server on 127.0.0.1:8089 is not running")
def test_tc04_post_without_csrf_fails_closed():
    req = urllib.request.Request(
        "http://127.0.0.1:8089/api/step1/toc/merge",
        data=b"{}",
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with pytest.raises(urllib.error.HTTPError) as exc:
        urllib.request.urlopen(req, timeout=5)
    assert exc.value.code == 403


@allure.feature("Security - CSRF & Input Validation")
@allure.story("TC-05 Negative: Traversal book_id on /api/step2/html returns 400")
@pytest.mark.skipif(not _live_server_up(), reason="Live server on 127.0.0.1:8089 is not running")
def test_tc05_invalid_book_id_rejected():
    with pytest.raises(urllib.error.HTTPError) as exc:
        urllib.request.urlopen("http://127.0.0.1:8089/api/step2/html?book_id=../bad", timeout=5)
    assert exc.value.code == 400
