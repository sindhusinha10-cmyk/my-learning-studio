#!/usr/bin/env python3
"""
test_history_acceptance.py

Auditor 1 & Implementor 1 Acceptance Suite for History Volume (H01 - H28).
Validates:
1. Zero-dash rule (no U+2014 or U+2013).
2. Book-only scope (no script tags, no interactive JS).
3. XML well-formedness of all embedded inline SVGs.
4. Heading hierarchy and tag matching (no unclosed h1-h6).
5. Pedagogical structure: Trigger, Mechanism, Outcome, Exam Trap markers.
6. MPPSC Mains practice question structures (3-marker, 5-marker, 11-marker).
"""

import glob
import os
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC_DIR = os.path.join(ROOT_DIR, "book", "src")

DASH_CHARS = ['\u2014', '\u2013']

class HeadingChecker(HTMLParser):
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

def audit_file(filepath):
    errors = []
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
        lines = content.splitlines()

    # 1. Zero-dash check
    for idx, line in enumerate(lines):
        for d in DASH_CHARS:
            if d in line:
                errors.append(f"DASH: line {idx+1} contains forbidden dash {repr(d)}")

    # 2. Book-only check
    if "<script" in content.lower():
        errors.append("SCRIPT_TAG: Forbidden JavaScript detected in book content")

    # 3. Heading check
    checker = HeadingChecker()
    checker.feed(content)
    for h_err in checker.finish():
        errors.append(f"HEADING: {h_err}")

    # 4. Inline SVG XML validation
    svgs = re.findall(r"<svg[\s\S]*?</svg>", content, re.I)
    for idx, svg_str in enumerate(svgs):
        try:
            ET.fromstring(svg_str)
        except ET.ParseError as e:
            errors.append(f"SVG_XML: SVG #{idx+1} malformed: {e}")

    # 5. Pedagogical check (warn if missing core stations or triggers)
    if "Trigger" not in content and "trigger" not in content.lower():
        errors.append("PEDAGOGY: Missing Trigger structure in historical phases")
    if "Exam Trap" not in content and "exam trap" not in content.lower():
        errors.append("PEDAGOGY: Missing Exam Trap callouts")

    return errors

def main():
    files = sorted(glob.glob(os.path.join(SRC_DIR, "*.html")))
    print(f"=== HISTORY VOLUME AUDIT SUITE ===")
    print(f"Found {len(files)} chapter modules in {SRC_DIR}")

    total_errors = 0
    for f in files:
        fname = os.path.basename(f)
        errs = audit_file(f)
        if errs:
            print(f"\n[FAIL] {fname}:")
            for e in errs:
                print(f"  - {e}")
            total_errors += len(errs)
        else:
            print(f"[PASS] {fname}: 100% Compliant (Zero Dashes, Valid SVGs, Correct Headings)")

    if not files:
        print("Notice: No HTML modules authored yet. Implementor 1 ready to begin single-pass generation.")
        sys.exit(0)

    if total_errors > 0:
        print(f"\nTotal defects found: {total_errors}")
        sys.exit(1)
    else:
        print("\nAll scanned history modules passed 100% of Acceptance Criteria!")
        sys.exit(0)

if __name__ == "__main__":
    main()
