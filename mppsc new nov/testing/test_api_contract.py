"""API Contract, Security, and Pipeline Gate Tests for MPPSC Factory Studio."""
from __future__ import annotations

import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
STEP0_DIR = ROOT / "step0"
if str(STEP0_DIR) not in sys.path:
    sys.path.insert(0, str(STEP0_DIR))


def _live_server_up(base: str = "http://127.0.0.1:8089") -> bool:
    try:
        with urllib.request.urlopen(f"{base}/api/state", timeout=2) as r:
            return r.status == 200
    except Exception:
        return False


def test_book_md_index_exists_and_valid():
    idx_path = ROOT / "runtime" / "step0" / "book_md_index.json"
    if not idx_path.is_file():
        pytest.skip("runtime/step0/book_md_index.json not present")
    data = json.loads(idx_path.read_text(encoding="utf-8"))
    assert data["total_books"] >= 1
    assert data["linked_md_count"] <= data["total_books"]
    for entry in data.get("books", []):
        if entry.get("md_ready"):
            assert entry.get("md_path"), f"Missing md_path for {entry.get('book_id')}"


def test_step1_and_step2_checklists_defined():
    sys.path.insert(0, str(ROOT))
    from step1.service import C1_CRITERIA
    from step2.service import C2_CRITERIA

    assert len(C1_CRITERIA) == 12
    assert len(C2_CRITERIA) == 12


@pytest.mark.skipif(not _live_server_up(), reason="Live server on 127.0.0.1:8089 is not running")
def test_live_api_contracts_and_csrf_protection():
    base = "http://127.0.0.1:8089"
    for path in (
        "/",
        "/api/state",
        "/api/ai/status",
        "/api/ide/targets",
        "/api/step0/book-index",
        "/api/step1/state",
        "/api/step2/state?book_id=modern",
        "/api/step3/state",
        "/api/step4/state",
        "/api/step4/visual-options",
        "/api/step5/state",
    ):
        with urllib.request.urlopen(f"{base}{path}", timeout=5) as r:
            assert r.status == 200

    # Mutating POST without X-Step0-Token must fail closed with 403
    req = urllib.request.Request(
        f"{base}/api/step1/toc/merge",
        data=b"{}",
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with pytest.raises(urllib.error.HTTPError) as exc:
        urllib.request.urlopen(req, timeout=5)
    assert exc.value.code == 403
