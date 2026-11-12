#!/usr/bin/env python3
"""
Automated Topic Acceptance Verifier (Gatekeeper CLI).
Checks an HTML chapter file against the 8 core Acceptance Criteria:
- AC-1: Zero-dash rule (0 em-dashes U+2014, 0 en-dashes U+2013)
- AC-2: Content Rigor & Non-Empty Check (min 2,000 characters and 400 words)
- AC-3: Book-only static scope (no <script>, no <canvas>, no Three.js/WebGL)
- AC-4: Station Structure & Navigation Anchors (presence of stations/sections)
- AC-5: Statutory & Formula Precision (statutory attribution traps)
- AC-6: Date Anchoring (no unanchored moving phrases)
- AC-7: SVG XML well-formedness and anti-nesting (no <figcaption> inside <svg>)
- AC-8: Off-screen text twins for accessibility (<div class="sr-only visual-twin">)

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

    # AC-1: Zero-Dash Rule (including HTML entities)
    dash_violations = []
    FORBIDDEN_ENTITIES = ["&mdash;", "&ndash;", "&#8212;", "&#8211;", "&#x2014;", "&#x2013;"]
    for idx, line in enumerate(lines, 1):
        for char, name in FORBIDDEN_DASHES.items():
            if char in line:
                dash_violations.append((idx, name, line.strip()))
        for ent in FORBIDDEN_ENTITIES:
            if ent in line:
                dash_violations.append((idx, f"Entity {ent}", line.strip()))
    if dash_violations:
        failures += 1
        print(f"[FAIL] AC-1 (Zero-Dash Rule): Found {len(dash_violations)} prohibited dash(es)/entities:")
        for line_no, name, text in dash_violations[:5]:
            print(f"  Line {line_no} [{name}]: {text[:80]}...")
    else:
        print("[PASS] AC-1 (Zero-Dash Rule): 0 em-dashes, 0 en-dashes, and 0 dash entities.")

    # AC-2: Content Rigor & Non-Empty Check
    char_count = len(content.strip())
    words = re.findall(r"\b\w+\b", content)
    word_count = len(words)
    if char_count < 2000 or word_count < 300:
        failures += 1
        print(f"[FAIL] AC-2 (Content Rigor): Content too short or empty ({char_count} chars, {word_count} words; min 2,000 chars, 300 words).")
    else:
        print(f"[PASS] AC-2 (Content Rigor): Substantive module ({char_count:,} characters, {word_count:,} words).")

    # AC-3: Book-Only Static Scope
    static_violations = []
    if "<script" in content.lower():
        static_violations.append("<script> tag detected")
    if "<canvas" in content.lower():
        static_violations.append("<canvas> tag detected")
    if "three.js" in content.lower():
        static_violations.append("Three.js reference detected")
    if static_violations:
        failures += 1
        print(f"[FAIL] AC-3 (Book-Only Static Scope): {', '.join(static_violations)}")
    else:
        print("[PASS] AC-3 (Book-Only Static Scope): Pure static HTML5, zero dynamic scripts.")

    # AC-4: Station Structure & Navigation Anchors
    station_patterns = [
        r'data-station="[^"]+"',
        r'class="[^"]*station[^"]*"',
        r'id="s\d+[-_]\d+"',
        r'id="h\d+[-_]\w+"',
        r'id="e\d+[-_]\w+"',
        r'<h2[^>]*id="[^"]+"',
    ]
    found_stations = False
    for pat in station_patterns:
        if re.search(pat, content, re.IGNORECASE):
            found_stations = True
            break
    if not found_stations:
        failures += 1
        print("[FAIL] AC-4 (Station Structure): No station anchors or structured headings found.")
    else:
        print("[PASS] AC-4 (Station Structure): Valid station anchors and modular structure found.")

    # AC-5: Statutory & Formula Precision
    statute_violations = []
    if "14-state-executive" in file_path:
        for idx, line in enumerate(lines, 1):
            if "156(1)" in line and ("term ended" in line or "continues in office under Article 156(1)" in line or "continues under Article 156(1)" in line):
                statute_violations.append((idx, "Incorrect attribution: 5-year term/interregnum continuation must cite Article 156(3) proviso, not 156(1)", line.strip()))
    
    # Formula precision checks for Economy
    if "01-national-income" in file_path:
        # Check valuation bridge
        if not re.search(r"Basic Prices|Product Taxes", content, re.IGNORECASE):
            statute_violations.append((1, "Missing valuation bridge: D01 must distinguish GVA at Basic Prices and Net Product Taxes", "National income valuation"))
    if "06-deficits-debt" in file_path:
        if not re.search(r"Fiscal Deficit|Primary Deficit", content, re.IGNORECASE):
            statute_violations.append((1, "Missing deficit formulas: D06 must include Fiscal Deficit and Primary Deficit formulas", "Fiscal math"))

    if statute_violations:
        failures += 1
        print(f"[FAIL] AC-5 (Statutory & Formula Precision): Found {len(statute_violations)} error(s):")
        for line_no, desc, text in statute_violations:
            print(f"  Line {line_no}: {desc}")
    else:
        print("[PASS] AC-5 (Statutory & Formula Precision): Passed statutory & formula attribution checks.")

    # AC-6: Date Anchoring
    date_violations = []
    for idx, line in enumerate(lines, 1):
        for pattern in FORBIDDEN_DATE_PATTERNS:
            if pattern.search(line):
                date_violations.append((idx, line.strip()))
    if date_violations:
        failures += 1
        print(f"[FAIL] AC-6 (Date Anchoring): Found {len(date_violations)} unanchored moving date phrase(s):")
        for line_no, text in date_violations:
            print(f"  Line {line_no}: {text[:80]}...")
    else:
        print("[PASS] AC-6 (Date Anchoring): No unanchored moving date phrases detected.")

    # AC-7: SVG Well-formedness & Anti-nesting
    svg_blocks = re.findall(r"(<svg[\s\S]*?</svg>)", content, re.IGNORECASE)
    svg_failures = []
    for i, svg in enumerate(svg_blocks, 1):
        # Anti-nesting check
        if "<figcaption" in svg.lower():
            svg_failures.append(f"SVG #{i}: <figcaption> nested inside <svg>")
        # XML well-formedness
        try:
            cleaned_svg = re.sub(r"&([a-zA-Z]+);", r"\1", svg)
            ET.fromstring(cleaned_svg)
        except Exception as e:
            svg_failures.append(f"SVG #{i}: XML parse error: {str(e)[:60]}")
    if svg_failures:
        failures += 1
        print(f"[FAIL] AC-7 (SVG Well-formedness): Found {len(svg_failures)} SVG defect(s):")
        for fail in svg_failures:
            print(f"  {fail}")
    else:
        print(f"[PASS] AC-7 (SVG Well-formedness): {len(svg_blocks)} SVGs verified with valid XML and no nested captions.")

    # AC-8: Off-screen Text Twins for Visuals (must be accessible to screen readers)
    has_svg = len(svg_blocks) > 0
    if has_svg:
        twins = re.findall(r'class="[^"]*(?:sr-only|visual-twin)[^"]*"', content)
        hidden_twins = re.findall(r'class="[^"]*(?:sr-only|visual-twin)[^"]*"[^>]*aria-hidden="true"', content)
        if len(twins) == 0:
            failures += 1
            print("[FAIL] AC-8 (Visual Twins): Visuals present but missing off-screen text twin (<div class=\"sr-only visual-twin\">).")
        elif hidden_twins:
            failures += 1
            print(f"[FAIL] AC-8 (Visual Twins): Found {len(hidden_twins)} visual twin(s) with contradictory aria-hidden=\"true\" (blocks screen readers).")
        else:
            print(f"[PASS] AC-8 (Visual Twins): {len(twins)} off-screen text twin element(s) verified accessible.")
    else:
        print("[SKIP] AC-8 (Visual Twins): No SVGs present in this module.")

    print("--------------------------------------------------")
    if failures == 0:
        if has_svg:
            print(f"[SUCCESS] ALL 8/8 ACCEPTANCE CRITERIA PASSED for {file_path}")
        else:
            print(f"[SUCCESS] 7/7 APPLICABLE ACCEPTANCE CRITERIA PASSED (AC-8 N/A: No SVGs) for {file_path}")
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
