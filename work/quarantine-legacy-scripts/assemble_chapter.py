# QUARANTINED SCRIPT - DO NOT EXECUTE
# This script has been retired and permanently blocked from execution
# or writing to any canonical book files.
raise RuntimeError("QUARANTINED: Execution blocked. This script is retired.")

# history/book/src/assemble_chapter.py
import sys
import os
import re

# Ensure path includes directory
sys.path.append(os.path.dirname(__file__))

import generate_manuscript
import parts_s1_s2
import parts_s3_s4
import parts_s5_s6
import parts_end

def assemble():
    print("Assembling complete production manuscript...")
    
    full_html = "".join([
        generate_manuscript.html_header,
        parts_s1_s2.s1_html,
        parts_s1_s2.s2_html,
        parts_s3_s4.s3_html,
        parts_s3_s4.s4_html,
        parts_s5_s6.s5_html,
        parts_s5_s6.s6_html,
        parts_end.end_html
    ])
    
    # Invariant enforcement: strictly replace any em-dashes and en-dashes
    full_html = full_html.replace('\u2014', ' - ')
    full_html = full_html.replace('\u2013', '-')
    
    # Double check for prohibited citation spam or meta-disclaimers
    # E.g., "(PDF page" or "Spectrum describes" or ".walk"
    prohibited_patterns = [
        r'\(PDF page \d+',
        r'Spectrum describes',
        r'Krishna Reddy supplies',
        r'My inference, marked',
        r'Forward, and marked as forward',
        r'class="walk"',
        r'class=[\'"]walk[\'"]'
    ]
    
    found_violations = []
    for pat in prohibited_patterns:
        matches = re.findall(pat, full_html, re.I)
        if matches:
            found_violations.append((pat, len(matches)))
            
    if found_violations:
        print("WARNING: Prohibited patterns found:", found_violations)
    else:
        print("Check Passed: ZERO citation locators, ZERO meta-disclaimers, ZERO .walk blocks.")
        
    out_file = "history/book/src/16-advent-europeans-expansion-v2.html"
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(full_html)
        
    print(f"Manuscript written to: {out_file}")
    
    # Verify line count and characters
    with open(out_file, "r", encoding="utf-8") as f:
        lines = f.readlines()
        
    print(f"Total lines: {len(lines)}")
    print(f"Total characters: {sum(len(l) for l in lines)}")
    
    em_count = full_html.count('\u2014')
    en_count = full_html.count('\u2013')
    print(f"Invariant Check: Em-dashes: {em_count}, En-dashes: {en_count}")
    
    # Verify all 6 SVGs are linked
    svg_links = re.findall(r'/history/assets/svg/[a-zA-Z0-9_-]+\.svg', full_html)
    print(f"SVG links found ({len(svg_links)}):", set(svg_links))
    
    # Verify all 20 Scene Plates are linked
    img_slots = re.findall(r'h16-\d\d-[a-zA-Z0-9_-]+\.jpg', full_html)
    print(f"Scene plates found ({len(img_slots)}):", sorted(list(set(img_slots))))
    
    # Verify all 6 stations
    stations = re.findall(r'id=[\'"]station-s\d[\'"]', full_html)
    print(f"Stations found ({len(stations)}):", stations)

if __name__ == "__main__":
    assemble()
