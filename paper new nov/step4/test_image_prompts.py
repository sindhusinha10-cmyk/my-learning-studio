"""Unit tests for step4/image_prompts.py (Step 4 Image Prompt Manager)."""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from step4 import image_prompts as ip  # noqa: E402


@pytest.fixture(autouse=True)
def isolated_state(tmp_path, monkeypatch):
    monkeypatch.setattr(ip, "PROMPTS_PATH", tmp_path / "image_prompts.json")
    monkeypatch.setattr(ip, "IMAGES_DIR", tmp_path / "images")
    monkeypatch.setattr(ip, "STEP4_DIR", tmp_path)


def test_batch_size_and_cap():
    state = ip.ensure_batches("modern-history", 100)
    total = sum(len(b["prompts"]) for b in state["batches"])
    assert total == 100
    assert all(len(b["prompts"]) <= ip.BATCH_SIZE for b in state["batches"])
    assert len(state["batches"]) == 5


def test_cap_rejects_over_100():
    state = ip.ensure_batches("modern-history", 500)
    total = sum(len(b["prompts"]) for b in state["batches"])
    assert total <= ip.MAX_PROMPTS_PER_STEP


def test_done_unlocks_next_prompt():
    state = ip.ensure_batches("s", 20)
    prompts = state["batches"][0]["prompts"]
    first, second = prompts[0], prompts[1]
    assert first["locked_next"] is False
    # Simulate locking the second prompt, then done on the first.
    second["locked_next"] = True
    ip.save_state("s", state)
    ip.mark_done("s", first["id"])
    after = ip.load_state("s")
    refreshed = [p for b in after["batches"] for p in b["prompts"]]
    by_id = {p["id"]: p for p in refreshed}
    assert by_id[first["id"]]["status"] == "done"
    assert by_id[second["id"]]["locked_next"] is False


def test_copy_sets_flag():
    state = ip.ensure_batches("s", 20)
    pid = state["batches"][0]["prompts"][0]["id"]
    ip.mark_copied("s", pid)
    after = ip.load_state("s")
    p = [p for b in after["batches"] for p in b["prompts"]][0]
    assert p["copied"] is True


def test_reject_keeps_arena_eligibility():
    state = ip.ensure_batches("s", 20)
    pid = state["batches"][0]["prompts"][0]["id"]
    ip.mark_rejected("s", pid)
    arena = ip.dynamic_arena_prompt("s")
    assert pid in arena["arena_prompt"]["targets"]


def test_arena_prompt_keywords():
    state = ip.ensure_batches("s", 20)
    ip.mark_rejected("s", state["batches"][0]["prompts"][0]["id"])
    arena = ip.dynamic_arena_prompt("s")
    text = arena["arena_prompt"]["text"]
    for keyword in ip.ARENA_KEYWORDS:
        assert keyword.lower() in text.lower()


def test_arena_prompt_empty_when_all_done():
    state = ip.ensure_batches("s", 20)
    for p in [p for b in state["batches"] for p in b["prompts"]]:
        ip.mark_done("s", p["id"], image_path="x.png")
    arena = ip.dynamic_arena_prompt("s")
    assert arena["arena_prompt"]["targets"] == []


def test_text_rejects_dashes():
    state = ip.ensure_batches("s", 20)
    pid = state["batches"][0]["prompts"][0]["id"]
    with pytest.raises(ValueError):
        ip.set_prompt_text("s", pid, "good text \u2014 bad dash")


def test_state_persists_and_reloads():
    ip.ensure_batches("modern-history", 40)
    reloaded = ip.load_state("modern-history")
    assert reloaded["subject"] == "modern-history"
    assert sum(len(b["prompts"]) for b in reloaded["batches"]) == 40
    assert "sha256" in reloaded
