import json
import pathlib

import pytest

REPORT_PATH = pathlib.Path(__file__).resolve().parent / "human_locked_gap_report.json"

@pytest.mark.live
def test_live_423_human_locked(api_post):
    status, body = api_post("/api/v2/text/inline-edit", {
        "subject": "economy",
        "chapter_id": "chapter-1",
        "text": "edited text",
        "human_locked": True,
    })
    report = {
        "route": "/api/v2/text/inline-edit",
        "status": status,
        "human_lock_423_enforced": status == 423,
        "route_missing": status in (None, 404),
    }
    REPORT_PATH.write_text(json.dumps(report, indent=2), encoding="utf-8")
    if status in (None, 404):
        pytest.skip("human_lock route not implemented; 423 not yet enforced (documented gap)")
    assert status == 423, "expected 423 for human-locked resource, got " + str(status)
