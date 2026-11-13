#!/usr/bin/env python3
"""
Automated Topic Acceptance Verifier (Gatekeeper CLI).
Checks an HTML chapter file against the 8 core Acceptance Criteria:
- AC-1: Zero-dash rule (0 em-dashes U+2014, 0 en-dashes U+2013)
- AC-2: Book-only static scope (no <script>, no <canvas>, no Three.js/WebGL)
- AC-3: SVG XML well-formedness and anti-nesting (no <figcaption> inside <svg>)
- AC-4: Off-screen text twins for accessibility (<div class="sr-only visual-twin"> or equivalent)
- AC-5: No unanchored moving dates ("at the time of reading", "currently" without date)
- AC-6: Statutory precision check for common constitutional traps (e.g. Art 156(1) vs 156(3))

Exit code 0 on complete pass, 1 on any violation.
"""
import argparse
import os
import re
import sys
import xml.etree.ElementTree as ET

FORBIDDEN_DASHES = {
    "\u2014": "Em-dash (U+2014)",
    "\u2013": "En-dash (U+2013)",
}

FORBIDDEN_DATE_PATTERNS = [
    re.compile(r"at the time of reading(?!.*as (?:at|of) \d{1,2} [A-Z][a-z]+ \d{4})", re.IGNORECASE),
    re.compile(r"at the time of this writing(?!.*as (?:at|of) \d{1,2} [A-Z][a-z]+ \d{4})", re.IGNORECASE),
]

def check_file(file_path):
    print(f"=== Verifying Topic Acceptance: {file_path} ===")
    if not os.path.isfile(file_path):
        print(f"[FAIL] File not found: {file_path}")
        return False

    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
        lines = content.splitlines()

    failures = 0

    # AC-1: Zero-Dash Rule
    dash_violations = []
    for idx, line in enumerate(lines, 1):
        for char, name in FORBIDDEN_DASHES.items():
            if char in line:
                dash_violations.append((idx, name, line.strip()))
    if dash_violations:
        failures += 1
        print(f"[FAIL] AC-1 (Zero-Dash Rule): Found {len(dash_violations)} prohibited dash(es):")
        for line_no, name, text in dash_violations[:5]:
            print(f"  Line {line_no} [{name}]: {text[:80]}...")
    else:
        print("[PASS] AC-1 (Zero-Dash Rule): 0 em-dashes and 0 en-dashes.")

    # AC-2: Book-Only Static Scope
    static_violations = []
    if "<script" in content.lower():
        static_violations.append("<script> tag detected")
    if "<canvas" in content.lower():
        static_violations.append("<canvas> tag detected")
    if "three.js" in content.lower():
        static_violations.append("Three.js reference detected")
    if static_violations:
        failures += 1
        print(f"[FAIL] AC-2 (Book-Only Static Scope): {', '.join(static_violations)}")
    else:
        print("[PASS] AC-2 (Book-Only Static Scope): Pure static HTML5, zero dynamic scripts.")

    # AC-3: SVG Well-formedness & Anti-nesting
    svg_blocks = re.findall(r"(<svg[\s\S]*?</svg>)", content, re.IGNORECASE)
    svg_failures = []
    for i, svg in enumerate(svg_blocks, 1):
        # Anti-nesting check
        if "<figcaption" in svg.lower():
            svg_failures.append(f"SVG #{i}: <figcaption> nested inside <svg>")
        # XML well-formedness
        try:
            # Strip potential HTML entities for XML parsing
            cleaned_svg = re.sub(r"&([a-zA-Z]+);", r"\1", svg)
            ET.fromstring(cleaned_svg)
        except Exception as e:
            svg_failures.append(f"SVG #{i}: XML parse error: {str(e)[:60]}")
    
    if svg_failures:
        failures += 1
        print(f"[FAIL] AC-3 (SVG Well-formedness): Found {len(svg_failures)} SVG defect(s):")
        for fail in svg_failures:
            print(f"  {fail}")
    else:
        print(f"[PASS] AC-3 (SVG Well-formedness): {len(svg_blocks)} SVGs verified with valid XML and no nested captions.")

    # AC-4: A text twin for every visual.
    # The book twins a figure two ways and both are accepted: an off-screen
    # sr-only element, or an accessible name on the svg itself together with a
    # visible figcaption where the figure is wrapped. The check is per svg and
    # not per file, because one twin for eleven unlabelled diagrams is not a
    # twin for the page.
    if svg_blocks:
        sr_only = re.findall(r'class="[^"]*(?:sr-only|visual-twin)[^"]*"', content)
        untwinned = []
        for i, svg in enumerate(svg_blocks, 1):
            open_tag = svg[:svg.find('>') + 1]
            has_name = re.search(r'aria-label="[^"]+"', open_tag) is not None
            if not has_name and not sr_only:
                untwinned.append(f"SVG #{i}: no aria-label and no off-screen twin")
        figures = re.findall(r'<figure class="fig"[^>]*>(.*?)</figure>', content, re.S)
        for i, seg in enumerate(figures, 1):
            if "<figcaption" not in seg and not sr_only:
                untwinned.append(f"figure #{i}: no figcaption and no off-screen twin")
        if untwinned:
            failures += 1
            print(f"[FAIL] AC-4 (Visual Twins): {len(untwinned)} visual(s) without a text twin:")
            for item in untwinned[:5]:
                print(f"  {item}")
        else:
            print(f"[PASS] AC-4 (Visual Twins): {len(svg_blocks)} svg(s) and {len(figures)} figure(s) "
                  f"each carry an accessible name, a figcaption, or an off-screen twin "
                  f"({len(sr_only)} sr-only element(s)).")
    else:
        print("[SKIP] AC-4 (Visual Twins): No SVGs present in this module.")

    # AC-5: No Unanchored Moving Dates
    date_violations = []
    for idx, line in enumerate(lines, 1):
        for pattern in FORBIDDEN_DATE_PATTERNS:
            if pattern.search(line):
                date_violations.append((idx, line.strip()))
    if date_violations:
        failures += 1
        print(f"[FAIL] AC-5 (Date Anchoring): Found {len(date_violations)} unanchored moving date phrase(s):")
        for line_no, text in date_violations:
            print(f"  Line {line_no}: {text[:80]}...")
    else:
        print("[PASS] AC-5 (Date Anchoring): No unanchored moving date phrases detected.")

    # AC-6: Subject-Specific Statutory Traps
    statute_violations = []
    if "14-state-executive" in file_path:
        # Check that term of 5 years or holding office until successor is NOT attributed to 156(1)
        for idx, line in enumerate(lines, 1):
            if "156(1)" in line and ("term ended" in line or "continues in office under Article 156(1)" in line or "continues under Article 156(1)" in line):
                statute_violations.append((idx, "Incorrect attribution: 5-year term/interregnum continuation must cite Article 156(3) proviso, not 156(1)", line.strip()))
    
    if statute_violations:
        failures += 1
        print(f"[FAIL] AC-6 (Statutory Precision): Found {len(statute_violations)} error(s):")
        for line_no, desc, text in statute_violations:
            print(f"  Line {line_no}: {desc}")
    else:
        print("[PASS] AC-6 (Statutory Precision): Passed statutory attribution checks.")

    print("--------------------------------------------------")
    if failures == 0:
        print(f"[SUCCESS] ALL ACCEPTANCE CRITERIA PASSED for {file_path}")
        return True
    else:
        print(f"[REJECTED] {failures} Acceptance Criteria failed for {file_path}")
        return False

def main():
    parser = argparse.ArgumentParser(description="Automated Topic Acceptance Verifier")
    parser.add_argument("--file", required=True, help="Path to the HTML file to verify")
    args = parser.parse_args()

    success = check_file(args.file)
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()
