"""Unit tests for step0_guards (Wave 1, lane/deepai-backend)."""

from __future__ import annotations

import json
import tempfile
from pathlib import Path

import pytest

import step0_guards as guards


class TestZeroPageBlocker:
    def test_pages_done_zero_blocks(self):
        blocked, reason = guards.zero_page_blocker(0, 10)
        assert blocked is True
        assert reason == "ZERO_PAGES"

    def test_pages_done_none_is_unknown_not_blocked(self):
        # None = no evidence (for example missing pages.json), not proof of zero.
        blocked, reason = guards.zero_page_blocker(None, 10)
        assert blocked is False

    def test_total_pages_zero_blocks(self):
        blocked, reason = guards.zero_page_blocker(5, 0)
        assert blocked is True

    def test_total_pages_none_is_unknown_not_blocked(self):
        blocked, reason = guards.zero_page_blocker(5, None)
        assert blocked is False

    def test_positive_pages_passes(self):
        blocked, reason = guards.zero_page_blocker(5, 10)
        assert blocked is False
        assert reason == ""


class TestAssessExtraction:
    def test_stub_md_too_small(self):
        # md < 500 bytes with pages > 0 -> NEEDS_OCR
        needs, reason = guards.assess_extraction(400, 3, 3)
        assert needs is True
        assert reason == "STUB_MD_TOO_SMALL"

    def test_stub_md_passes_at_500(self):
        needs, reason = guards.assess_extraction(500, 3, 3)
        assert needs is False

    def test_density_floor_triggers_at_5_pages(self):
        # 5 pages at 150 bytes/page = 750 bytes total, floor is 200
        needs, reason = guards.assess_extraction(750, 5, 5)
        assert needs is True
        assert reason.startswith("LOW_DENSITY_BPP_")

    def test_density_floor_passes_at_200_bpp(self):
        needs, reason = guards.assess_extraction(1000, 5, 5)
        assert needs is False

    def test_density_not_checked_below_min_pages(self):
        # 550 bytes over 3 pages = 183 bytes/page (below the 200 floor) but the
        # density check only applies from MIN_PAGES_FOR_DENSITY_CHECK = 5 pages.
        needs, reason = guards.assess_extraction(550, 3, 3)
        assert needs is False

    def test_missing_pages_json_unknown_not_zero(self):
        # pages_done=None treated as unknown, not zero
        needs, reason = guards.assess_extraction(1000, None, 10)
        assert needs is False

    def test_unreadable_md_unknown_not_stub(self):
        # md_bytes=None (file not on this host) is unknown, not a 0-byte stub
        needs, reason = guards.assess_extraction(None, 3, 3)
        assert needs is False

    def test_pages_zero_but_not_called_because_zero_page_blocker_first(self):
        # This function assumes zero_page_blocker already passed
        # If somehow called with pages=0, it returns False (stub check needs pd>0)
        needs, reason = guards.assess_extraction(100, 0, 10)
        assert needs is False


class TestDetectBrokenCMap:
    def test_clean_ascii_passes(self):
        text = "This is a normal English text with enough words and vowels."
        broken, metrics = guards.detect_broken_cmap(text)
        assert broken is False
        assert metrics["weird_ratio"] == 0.0

    def test_devanagari_passes(self):
        text = "यह एक सामान्य हिंदी पाठ है जिसमें शब्द और स्वर हैं।"
        broken, metrics = guards.detect_broken_cmap(text)
        assert broken is False

    def test_high_weird_ratio_flags(self):
        # Symbol soup: mostly non-ASCII non-Devanagari
        text = "".join(chr(0x2000 + i) for i in range(200))  # general punctuation block
        broken, metrics = guards.detect_broken_cmap(text)
        assert broken is True
        assert metrics["weird_ratio"] > guards.WEIRD_RATIO_THRESHOLD

    def test_low_ok_frac_flags(self):
        # Tokens without vowels (consonant gibberish)
        text = "bcd fgh jkl mnp qrs tvx zzz " * 20
        broken, metrics = guards.detect_broken_cmap(text)
        assert broken is True
        assert metrics["ok_frac"] < guards.OK_FRAC_THRESHOLD

    def test_pua_chars_flags(self):
        text = "normal text " + "" * 50
        broken, metrics = guards.detect_broken_cmap(text)
        assert broken is True
        assert metrics["pua_ratio"] > guards.PUA_RATIO_THRESHOLD

    def test_control_chars_flags(self):
        text = "a\x01b\x02c\x03d" * 100
        broken, metrics = guards.detect_broken_cmap(text)
        assert broken is True
        assert metrics["control_ratio"] > guards.CONTROL_RATIO_THRESHOLD

    def test_high_fffd_alone_not_enough(self):
        # High FFFD but fully readable tokens: replacement chars do not decide alone.
        text = "banana orange image " * 30 + "�" * 50
        broken, metrics = guards.detect_broken_cmap(text)
        assert metrics["fffd_ratio"] > guards.FFFD_RATIO_THRESHOLD
        assert metrics["ok_frac"] >= 0.95
        assert broken is False

    def test_file_path_input(self):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False, encoding="utf-8") as f:
            f.write("clean readable text with vowels and words")
            path = f.name
        try:
            broken, metrics = guards.detect_broken_cmap(path)
            assert broken is False
        finally:
            Path(path).unlink()


class TestDuplicateSourceDecision:
    def test_duplicate_detected(self):
        existing = {"economy|abc123": {"book_id": "existing-book"}}
        dup, reason = guards.duplicate_source_decision("abc123", "economy", existing)
        assert dup is True
        assert reason == "DUPLICATE_SOURCE:existing-book"

    def test_different_subject_not_duplicate(self):
        existing = {"economy|abc123": {"book_id": "existing-book"}}
        dup, reason = guards.duplicate_source_decision("abc123", "polity", existing)
        assert dup is False

    def test_different_sha_not_duplicate(self):
        existing = {"economy|abc123": {"book_id": "existing-book"}}
        dup, reason = guards.duplicate_source_decision("def456", "economy", existing)
        assert dup is False

    def test_empty_inputs_not_duplicate(self):
        dup, reason = guards.duplicate_source_decision("", "economy", {})
        assert dup is False
        dup, reason = guards.duplicate_source_decision("abc123", "", {})
        assert dup is False


class TestApplyGuardsToEntry:
    def test_zero_page_downgrades_completed(self):
        entry = {
            "book_id": "test",
            "status": "COMPLETED",
            "md_ready": True,
            "pages_done": 0,
            "total_pages": 10,
            "md_path": "nonexistent.md",
        }
        guards.apply_guards_to_entry(entry)
        assert entry["md_ready"] is False
        assert entry["status"] == "NEEDS_OCR"
        assert entry["quarantine_reason"] == "ZERO_PAGES"

    def test_stub_md_downgrades_completed(self):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".md", delete=False, encoding="utf-8") as f:
            f.write("# Tiny\n")
            path = f.name
        try:
            entry = {
                "book_id": "test",
                "status": "COMPLETED",
                "md_ready": True,
                "pages_done": 3,
                "total_pages": 3,
                "md_path": path,
            }
            guards.apply_guards_to_entry(entry)
            assert entry["md_ready"] is False
            assert entry["status"] == "NEEDS_OCR"
            assert entry["quarantine_reason"] == "STUB_MD_TOO_SMALL"
        finally:
            Path(path).unlink()

    def test_broken_cmap_quarantines(self):
        # Dense enough to pass the bytes/page floor, garbled enough to fail CMap.
        with tempfile.NamedTemporaryFile(mode="w", suffix=".md", delete=False, encoding="utf-8") as f:
            f.write("".join(chr(0x2000 + i) for i in range(3000)))
            path = f.name
        try:
            entry = {
                "book_id": "test",
                "status": "COMPLETED",
                "md_ready": True,
                "pages_done": 10,
                "total_pages": 10,
                "md_path": path,
            }
            guards.apply_guards_to_entry(entry)
            assert entry["md_ready"] is False
            assert entry["status"] == "QUARANTINED_BROKEN_CMAP"
            assert entry["quarantine_reason"] == "BROKEN_CMAP"
            assert "cmap_metrics" in entry
        finally:
            Path(path).unlink()

    def test_clean_entry_unchanged(self):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".md", delete=False, encoding="utf-8") as f:
            f.write("# Real Book\n\n" + "This is a real book with enough text and vowels. " * 100)
            path = f.name
        try:
            entry = {
                "book_id": "test",
                "status": "COMPLETED",
                "md_ready": True,
                "pages_done": 10,
                "total_pages": 10,
                "md_path": path,
            }
            original_status = entry["status"]
            guards.apply_guards_to_entry(entry)
            assert entry["md_ready"] is True
            assert entry["status"] == original_status
        finally:
            Path(path).unlink()


if __name__ == "__main__":
    pytest.main([__file__, "-v"])