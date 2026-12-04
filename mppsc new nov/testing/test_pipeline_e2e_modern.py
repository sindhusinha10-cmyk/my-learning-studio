"""Functional End-to-End Tests for Modern History Pipeline (Steps 2 -> 5)."""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

import allure
import pytest

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


@allure.feature("Step 2 - Strict Gating")
@allure.story("TC-07 Negative: Step 2 rejects execution when Step 1 is not accepted")
def test_tc07_step2_gate_blocks_unaccepted_step1(tmp_path: Path):
    from step2.service import GateError, Step2Service

    svc = Step2Service(tmp_path)
    ok, reason = svc.check_gate("modern_test_book")
    assert ok is False and "STEP1_NOT_ACCEPTED" in reason
    with pytest.raises(GateError, match="STEP1_NOT_ACCEPTED"):
        svc._require_gate("modern_test_book")


@allure.feature("Step 3 - Quality & Negative Checkers")
@allure.story("TC-09 Negative: Em-dash and missing MP coverage are flagged by checkers")
def test_tc09_step3_checkers_flag_em_dash_and_missing_mp():
    from step3.checkers.run_all import run_all_checkers

    bad_chapter = {
        "chapter_id": "bad_01",
        "title": "Bad Chapter \u2014 Dash",
        "sections": [{"type": "text", "content": "Generic text without local grounding."}],
    }
    res = run_all_checkers(chapter_data=bad_chapter, chapter_html="<html><body>\u2014</body></html>")
    assert res["ok"] is False


@allure.feature("Modern History E2E - Steps 3 to 5")
@allure.story("TC-08/10/11 Positive & Negative: Write -> Revise -> Visuals -> Assemble -> Fail-Closed Gate -> Owner Sign-off")
def test_tc08_10_11_modern_history_e2e_flow(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    from step3 import revisions
    from step4 import visual_options
    from step4.assemble import build_book
    from step5.acceptance_gate import evaluate

    chapters_dir = tmp_path / "runtime" / "step3" / "chapters"
    revs_dir = tmp_path / "runtime" / "step3" / "revisions"
    monkeypatch.setattr(revisions, "REVISIONS_DIR", revs_dir)
    step4_dir = tmp_path / "runtime" / "step4"
    step4_dir.mkdir(parents=True, exist_ok=True)
    monkeypatch.setattr(visual_options, "STEP4_DIR", step4_dir)
    monkeypatch.setattr(visual_options, "DECISIONS_PATH", step4_dir / "visual_decisions.json")

    chapter_data = {
        "chapter_id": "modern_1857_mp",
        "title": "Revolt of 1857 and Madhya Pradesh",
        "summary": "Causes, course, and Madhya Pradesh centers of the 1857 uprising.",
        "sections": [
            {
                "type": "text",
                "title": "Triggers and MP Centers",
                "content": (
                    "In 1857, Neemuch, Mhow, Sagar, and Mandla in Madhya Pradesh saw major uprisings. "
                    "Rani Avantibai of Ramgarh and Tatya Tope led key resistance campaigns."
                ),
            },
            {
                "type": "history_connect",
                "title": "Madhya Pradesh Connect",
                "content": "Jhansi and Gwalior shaped central Indian strategy in 1857-1858.",
            },
            {
                "type": "current_affairs",
                "title": "Recent Commemorations",
                "content": "As of 2024 and As of 2026, heritage memorials in Madhya Pradesh highlight 1857 heroes.",
            },
        ],
        "exam_companion": {"notes": ["Verify 1857 Neemuch cantonment date (3 June 1857)."]},
    }

    rev = revisions.revise_chapter(
        chapter_id="modern_1857_mp",
        chapter_data=chapter_data,
        owner_comment="Round 1: verify MP centers and dates.",
        round_no=1,
        out_dir=str(chapters_dir),
    )
    assert rev["round"] == 1
    ch_path = chapters_dir / "modern_1857_mp.html"
    assert ch_path.is_file()

    # Step 4: Visual selection + static book assembly
    cands = visual_options.get_visual_candidates("modern_1857_mp")
    first_cand_id = cands[0]["id"]
    vis = visual_options.select_visual_options(
        topic_id="modern_1857_mp",
        selected_ids=[first_cand_id],
        comment="Selected primary visual option.",
        mode="pick",
    )
    assert vis["topic_id"] == "modern_1857_mp"

    book_out = tmp_path / "runtime" / "step4" / "book.html"
    built = build_book(input_dir=chapters_dir, output_path=book_out, book_title="Modern History E2E Test")
    assert Path(built).is_file()
    book_sha = hashlib.sha256(book_out.read_bytes()).hexdigest()

    # Step 5 Negative (TC-10): Without owner_acceptance.json -> HELD_STEP3
    runtime_dir = tmp_path / "runtime"
    (runtime_dir / "step5").mkdir(parents=True, exist_ok=True)
    (runtime_dir / "step3" / "checker_results.json").write_text(
        json.dumps({"ok": True, "checkers": [{"name": "section_10", "ok": True}]}),
        encoding="utf-8",
    )
    (runtime_dir / "step5" / "manifest.json").write_text(
        json.dumps({"runtime/step4/book.html": book_sha}),
        encoding="utf-8",
    )
    held = evaluate(tmp_path)
    assert held["verdict"] == "HELD_STEP3", held

    # Step 5 Positive (TC-11): With explicit Owner sign-off -> ACCEPTED
    (runtime_dir / "step5" / "owner_acceptance.json").write_text(
        json.dumps({
            "status": "signed",
            "signed_by": "Owner",
            "signed_at": "2026-12-04T00:00:00Z",
            "artifact_sha256": book_sha,
        }),
        encoding="utf-8",
    )
    accepted = evaluate(tmp_path)
    assert accepted["verdict"] == "ACCEPTED", accepted
