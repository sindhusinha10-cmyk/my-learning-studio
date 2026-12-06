# -*- coding: utf-8 -*-
"""Unit and integration tests for step0/dash_sanitizer.py.

Dash codepoints are referenced only by escape so this test file contains no
literal U+2013/U+2014 characters.
"""

import json
import sys
from pathlib import Path

import pytest

STEP0_DIR = Path(__file__).resolve().parent.parent
if str(STEP0_DIR.parent) not in sys.path:
    sys.path.insert(0, str(STEP0_DIR.parent))
if str(STEP0_DIR) not in sys.path:
    sys.path.insert(0, str(STEP0_DIR))

import dash_sanitizer  # noqa: E402

EN = "\u2013"
EM = "\u2014"


class TestSanitizeText:
    def test_en_dash_replaced(self):
        assert dash_sanitizer.sanitize_text("a" + EN + "b") == "a-b"

    def test_em_dash_replaced(self):
        assert dash_sanitizer.sanitize_text("a" + EM + "b") == "a-b"

    def test_both_dashes_replaced(self):
        text = "x" + EN + "y" + EM + "z" + EN + "w"
        assert dash_sanitizer.sanitize_text(text) == "x-y-z-w"

    def test_multiple_adjacent_dashes(self):
        assert dash_sanitizer.sanitize_text(EM + EM + EN) == "---"

    def test_hyphens_untouched(self):
        text = "well-known a-b c-d"
        assert dash_sanitizer.sanitize_text(text) == text

    def test_other_unicode_untouched(self):
        text = "cafe\u0301 \u00e9\u00e8 \u2018quoted\u2019 \u201c x \u201d \u2026 \u00a0"
        # Curly quotes (\u2018\u2019\u201c\u201d) and ellipsis are NOT dashes
        # under this sanitizer's scope and must survive unchanged.
        assert dash_sanitizer.sanitize_text(text) == text

    def test_empty_string_safe(self):
        assert dash_sanitizer.sanitize_text("") == ""

    def test_idempotent(self):
        once = dash_sanitizer.sanitize_text("a" + EM + "b" + EN + "c")
        assert dash_sanitizer.sanitize_text(once) == once

    def test_newlines_preserved(self):
        text = "line1" + EN + "\nline2" + EM + "\r\nline3"
        assert dash_sanitizer.sanitize_text(text) == "line1-\nline2-\r\nline3"


class TestSanitizeFile:
    def test_writes_back_and_counts(self, tmp_path):
        p = tmp_path / "book.md"
        original = "Title" + EM + " intro" + EN + "\nbody" + EM
        p.write_text(original, encoding="utf-8", newline="")
        result = dash_sanitizer.sanitize_file(p)
        assert result["changed"] is True
        assert result["replaced"] == 3
        assert p.read_text(encoding="utf-8") == "Title- intro-\nbody-"

    def test_no_write_when_clean(self, tmp_path):
        p = tmp_path / "clean.md"
        original = "Title - intro\nbody with hyphenated-word"
        p.write_text(original, encoding="utf-8", newline="")
        mtime_before = p.stat().st_mtime_ns
        result = dash_sanitizer.sanitize_file(p)
        assert result["changed"] is False
        assert result["replaced"] == 0
        assert p.read_text(encoding="utf-8") == original
        # content identical; no rewrite happened
        assert p.stat().st_mtime_ns == mtime_before


class TestDryRunIntegration:
    def test_dry_run_reports_without_writing(self, tmp_path, monkeypatch):
        book_md = tmp_path / "book.md"
        content = "Some text" + EN + " more" + EM + " tail" + EN
        book_md.write_text(content, encoding="utf-8", newline="")

        index = {
            "books": [
                {
                    "book_id": "testbook01",
                    "title": "Test Book",
                    "subject": "history/modern",
                    "relative_path": "history/modern/Test Book.pdf",
                    "md_ready": True,
                    "md_path": str(book_md),
                },
                {
                    "book_id": "otherbook1",
                    "title": "Excluded By Subject",
                    "subject": "economy",
                    "relative_path": "economy/Other.pdf",
                    "md_ready": True,
                    "md_path": str(book_md),
                },
                {
                    "book_id": "notready01",
                    "title": "Not Ready",
                    "subject": "history/modern",
                    "relative_path": "history/modern/NotReady.pdf",
                    "md_ready": False,
                    "md_path": str(book_md),
                },
            ]
        }
        index_path = tmp_path / "book_md_index.json"
        index_path.write_text(json.dumps(index), encoding="utf-8")

        report_path = tmp_path / "report.json"
        summary = dash_sanitizer.run(
            dry_run=True,
            subject="modern-history",
            report_path=report_path,
            index_path=index_path,
        )

        # Only the history/ book is scanned under the subject filter.
        assert summary["files_scanned"] == 1
        assert summary["files_changed"] == 0  # dry run never reports writes
        assert summary["total_replacements"] == 3
        assert summary["dry_run"] is True
        assert not report_path.exists()  # dry run writes no report
        assert book_md.read_text(encoding="utf-8") == content  # file untouched


class TestSelectEntries:
    def test_missing_md_path_file_excluded(self, tmp_path):
        index = {
            "books": [
                {
                    "book_id": "ghost01",
                    "subject": "history/modern",
                    "relative_path": "history/modern/Ghost.pdf",
                    "md_ready": True,
                    "md_path": str(tmp_path / "missing" / "book.md"),
                }
            ]
        }
        assert dash_sanitizer.select_entries(index, subject="modern-history") == []

    def test_subject_filter_prefix(self):
        index = {
            "books": [
                {"book_id": "a", "md_ready": True, "relative_path": "history/x.pdf", "md_path": ""},
                {"book_id": "b", "md_ready": True, "relative_path": "history/y.pdf", "md_path": ""},
            ]
        }
        # md_path missing -> all excluded regardless of filter
        assert dash_sanitizer.select_entries(index, subject="modern-history") == []
        index["books"][0]["md_path"] = __file__
        assert len(dash_sanitizer.select_entries(index, subject="modern-history")) == 1


if __name__ == "__main__":
    pytest.main([__file__, "-q"])