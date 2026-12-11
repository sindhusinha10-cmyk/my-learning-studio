"""Current-affairs Markdown lint contract.

Read-only: work/subjects/*/current/*.md files are not modified. Scans the three
current-affairs plan files and enforces sequential <!-- page: N --> markers,
valid #/##/### heading hierarchy, at least 5 official https:// source URLs per
file, and ZERO U+2013/U+2014 dashes. Also reports dash presence across the
work/subjects/ and paper new nov/ trees.
"""
from __future__ import annotations

import glob
import os
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
CURRENT_GLOB = str(ROOT / "work" / "subjects" / "*" / "current" / "*.md")

EN_DASH = "\u2013"
EM_DASH = "\u2014"


def _current_files():
    return sorted(glob.glob(CURRENT_GLOB))


def _read_text(path):
    with open(path, "r", encoding="utf-8", errors="replace") as handle:
        return handle.read()


@pytest.mark.parametrize("path", _current_files())
def test_current_file_has_sequential_page_markers(path):
    text = _read_text(path)
    markers = re.findall(r"<!--\s*page:\s*(\d+)\s*-->", text)
    assert markers, f"{path}: no <!-- page: N --> markers found"
    numbers = [int(m) for m in markers]
    assert numbers == sorted(numbers), f"{path}: page markers not sequential: {numbers}"


HEADING_RE = re.compile(r"^(#{1,3})\s", re.MULTILINE)


@pytest.mark.parametrize("path", _current_files())
def test_current_file_heading_hierarchy(path):
    text = _read_text(path)
    headings = HEADING_RE.findall(text)
    assert headings, f"{path}: no #/##/### headings found"
    seen_h1 = seen_h2 = False
    for mark in headings:
        level = len(mark)
        if level == 1:
            seen_h1 = True
        elif level == 2:
            assert seen_h1, f"{path}: H2 before any H1"
            seen_h2 = True
        elif level == 3:
            assert seen_h2, f"{path}: H3 before any H2"


URL_RE = re.compile(r"https://[^\s\"'<>)]+")


@pytest.mark.parametrize("path", _current_files())
def test_current_file_has_official_source_urls(path):
    text = _read_text(path)
    urls = URL_RE.findall(text)
    assert len(urls) >= 5, f"{path}: only {len(urls)} https:// source URLs (need >= 5)"


def test_current_files_zero_dashes():
    for path in _current_files():
        text = _read_text(path)
        assert EN_DASH not in text, f"{path}: contains U+2013 en-dash"
        assert EM_DASH not in text, f"{path}: contains U+2014 em-dash"


def test_repo_zero_dashes_across_subjects_and_paper_new_nov():
    trees = [ROOT / "work" / "subjects", ROOT / "paper new nov"]
    skip_dirs = {"node_modules", "dist", "runtime", "reports", "Python", ".git", "__pycache__", ".venv", "allure-results"}
    violations = []
    for tree in trees:
        if not tree.is_dir():
            continue
        for dirpath, dirnames, filenames in os.walk(tree):
            # prune generated/third-party directories
            dirnames[:] = [d for d in dirnames if d not in skip_dirs]
            for name in filenames:
                p = os.path.join(dirpath, name)
                try:
                    text = _read_text(p)
                except (OSError, UnicodeDecodeError):
                    continue
                if EN_DASH in text or EM_DASH in text:
                    violations.append(p)
    assert not violations, f"{len(violations)} authored files contain dashes: {violations[:10]}"
