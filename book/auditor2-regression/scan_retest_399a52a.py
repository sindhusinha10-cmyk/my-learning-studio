#!/usr/bin/env python3
"""Narrow source regression checks. A clean result is not book acceptance."""
import argparse
import csv
from html.parser import HTMLParser
from pathlib import Path
import re
import sys
import unittest
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]


class Headings(HTMLParser):
    def __init__(self):
        super().__init__()
        self.current = None
        self.errors = []

    def handle_starttag(self, tag, attrs):
        if re.fullmatch(r"h[1-6]", tag):
            if self.current:
                self.errors.append(f"unclosed {self.current[0]} at line {self.current[1]}")
            self.current = (tag, self.getpos()[0])

    def handle_endtag(self, tag):
        if re.fullmatch(r"h[1-6]", tag):
            if not self.current or self.current[0] != tag:
                self.errors.append(f"unmatched {tag} at line {self.getpos()[0]}")
            else:
                self.current = None

    def finish(self):
        if self.current:
            self.errors.append(f"unclosed {self.current[0]} at line {self.current[1]}")
        return self.errors


def heading_errors(source):
    parser = Headings()
    parser.feed(source)
    return parser.finish()


def svg_errors(source):
    errors = []
    for number, match in enumerate(re.finditer(r"<svg\b.*?</svg\s*>", source, re.I | re.S), 1):
        try:
            ET.fromstring(match.group())
        except ET.ParseError as exc:
            errors.append(f"SVG {number}: {exc}")
    return errors


def content_error(source):
    return "empty or whitespace-only source" if not source.strip() else None


def english_markers(source):
    """Locate known bad strings, not a general answer-key or language verifier."""
    patterns = {
        "European answer keyed an": r"answer\s*:\s*(?:</?b>)?\s*\(b\)\s*an\b",
        "unresolved trap placeholder": r"\b(?:see\s+(?:trap|rule)s?\s+\d|phonetic\s+trap\s+detail\s+\d|phonetic\s+(?:traps|rules)\s+\d+\s+to\s+\d+)",
        "number-only between rule": r"use\s+<b>between</b>\s+for\s+two\s+entities",
        "duplicated sign stem": r"got\s+him\s*<u>\s*__\s*</u>\s*sign\b",
    }
    return [name for name, pattern in patterns.items() if re.search(pattern, source, re.I)]


class FixtureTests(unittest.TestCase):
    def test_empty_file_positive_and_negative(self):
        self.assertIsNone(content_error("<h2>Content</h2>"))
        self.assertIsNotNone(content_error(""))
        self.assertIsNotNone(content_error(" \n\t"))

    def test_headings_positive_and_negative(self):
        self.assertFalse(heading_errors("<h2>Title</h2><p>Text</p>"))
        self.assertTrue(heading_errors("<h2>Title</p><h3>Next</h3>"))
        self.assertTrue(heading_errors("<div>Question</h3>"))

    def test_svg_positive_and_negative(self):
        self.assertFalse(svg_errors('<svg xmlns="http://www.w3.org/2000/svg"><text>A &amp; B</text></svg>'))
        self.assertTrue(svg_errors('<svg xmlns="http://www.w3.org/2000/svg"><text>A & B</text></svg>'))

    def test_known_english_markers(self):
        self.assertFalse(english_markers("Answer: (a) a. She is a European."))
        self.assertIn("European answer keyed an", english_markers("Answer: (b) an. European"))
        self.assertIn("unresolved trap placeholder", english_markers("See traps 7 to 15"))
        self.assertIn("unresolved trap placeholder", english_markers("Phonetic trap detail 6"))
        self.assertIn("unresolved trap placeholder", english_markers("Phonetic traps 7 to 15"))
        self.assertIn("number-only between rule", english_markers("Use <b>between</b> for two entities"))
        self.assertIn("duplicated sign stem", english_markers("I got him <u>__</u> sign"))


def scan():
    results = []
    ledger = ROOT / "economy/work/STATION-COVERAGE-LEDGER-01.tsv"
    required = set()
    if not ledger.is_file():
        results.append((ledger.relative_to(ROOT), "MISSING", "station ledger not found"))
    else:
        with ledger.open(encoding="utf-8", newline="") as stream:
            for row in csv.DictReader(stream, delimiter="\t"):
                if row.get("required_home"):
                    required.add(ROOT / row["required_home"])
        if not required:
            results.append((ledger.relative_to(ROOT), "MISSING", "station ledger has no required homes"))
    existing = set((ROOT / "economy/book/src").glob("*.html"))
    for path in sorted(existing | required):
        if not path.is_file():
            results.append((path.relative_to(ROOT), "MISSING", "required Economy source not found"))
            continue
        source = path.read_text(encoding="utf-8")
        empty = content_error(source)
        if empty:
            results.append((path.relative_to(ROOT), "EMPTY", empty))
            continue
        for error in heading_errors(source):
            results.append((path.relative_to(ROOT), "HEADING", error))
        for error in svg_errors(source):
            results.append((path.relative_to(ROOT), "SVG_XML", error))
    for name in ("07-articles-determiners-modifiers.html", "08-sentence-correction.html"):
        path = ROOT / "language/english/book/src" / name
        if not path.exists():
            results.append((path.relative_to(ROOT), "MISSING", "file not found"))
            continue
        source = path.read_text(encoding="utf-8")
        empty = content_error(source)
        if empty:
            results.append((path.relative_to(ROOT), "EMPTY", empty))
            continue
        for error in english_markers(source):
            results.append((path.relative_to(ROOT), "KNOWN_ENGLISH", error))
        if name.startswith("07-") and not re.search(r"<svg\b", source, re.I):
            results.append((path.relative_to(ROOT), "VISUAL", "G06 has no inline SVG; assess appropriate visual and twin"))
    for path, kind, detail in results:
        print(f"{kind}: {path}: {detail}")
    print(f"\n{len(results)} narrow finding(s); other content still requires independent review")
    return 1 if results else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--selftest", action="store_true", help="run positive and negative fixtures only")
    args = parser.parse_args()
    if args.selftest:
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(FixtureTests)
        return 0 if unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful() else 1
    return scan()


if __name__ == "__main__":
    sys.exit(main())
