# tools/deep_inspect_blueprint.py
import urllib.request
import re
import sys

BASE_URL = "http://127.0.0.1:8095"

def check_url(url, checks):
    print(f"\n--- Checking: {url} ---")
    req = urllib.request.Request(url, headers={"User-Agent": "Inspector"})
    with urllib.request.urlopen(req, timeout=5) as resp:
        html = resp.read().decode("utf-8")
    
    # Check zero-dash
    em_dash_count = html.count("\u2014")
    en_dash_count = html.count("\u2013")
    if em_dash_count > 0 or en_dash_count > 0:
        print(f"[FAIL ZERO-DASH] Found {em_dash_count} em-dashes and {en_dash_count} en-dashes!")
        return False
    else:
        print("[PASS ZERO-DASH] 0 em-dashes and 0 en-dashes.")

    all_ok = True
    for label, pattern in checks:
        if isinstance(pattern, str):
            found = pattern in html
        else:
            found = bool(re.search(pattern, html))
        if found:
            print(f"[PASS] {label}")
        else:
            print(f"[FAIL] {label} (pattern: {pattern})")
            all_ok = False
    return all_ok

success = True

# 1. Test Chapter Level
s1 = check_url(f"{BASE_URL}/blueprint?chapter=01&level=chapter", [
    ("Chapter 01 Title", "Chapter 01: Historical Background (1600 to 1947)"),
    ("Thesis statement", "deliberate constitutional grafting"),
    ("Authorities", "CAD Debates (Vol. VII)"),
    ("Topic 01.1 present", "TOPIC 01.1"),
    ("Topic 01.2 present", "TOPIC 01.2"),
    ("Topic 01.3 present", "TOPIC 01.3"),
    ("Topic 01.4 present", "TOPIC 01.4"),
    ("SVG Mindmap", "Master Cognitive Mindmap SVG"),
    ("Scene plate", "Historical political cartoon engraving in vintage editorial style")
])
success = success and s1

# 2. Test Topic Level
s2 = check_url(f"{BASE_URL}/blueprint?chapter=01&level=topic&selected=01.1", [
    ("Topic Title", "Topic 1: The Mercantile Prelude"),
    ("Statutory Authorities", "Royal Charter of 1600"),
    ("Subtopic 01.1.1 Card", "SUBTOPIC 01.1.1"),
    ("Subtopic 01.1.2 Card", "SUBTOPIC 01.1.2"),
    ("Subtopic 01.1.3 Card", "SUBTOPIC 01.1.3"),
    ("Comparative Stepper SVG", "Topic Visual Plan 1"),
    ("Scene plate", "Topic Visual Plan 2")
])
success = success and s2

# 3. Test Subtopic Level
s3 = check_url(f"{BASE_URL}/blueprint?chapter=01&level=subtopic&selected=01.1.1", [
    ("Subtopic Title", "The Royal Charter of 1600 & The Mercantile Monopoly"),
    ("Pillar 1 Catalyst", "1. Historical / Constitutional Catalyst"),
    ("Pillar 2 Mechanism", "2. Statutory Machinery"),
    ("Pillar 3 Outcome", "3. Constitutional Outcome"),
    ("Pillar 4 Exam Trap", "4. Forensic Distinction"),
    ("3-Way Options Header", "3-Way Pedagogical Representation Options"),
    ("Option A", "OPTION A"),
    ("Option B", "OPTION B"),
    ("Option C", "OPTION C"),
    ("Recommendation Prelims", "Recommended for Prelims Quick Recall"),
    ("Recommendation 5-Marker", "Recommended for 5-Marker Comparison"),
    ("Recommendation 11-Marker", "Recommended for 11-Marker Structural Synthesis"),
    ("CTA button", "Open Sub-Atomic Live Page Preview")
])
success = success and s3

# 4. Test Atom Level
s4 = check_url(f"{BASE_URL}/blueprint?chapter=01&level=atom&selected=01.1.1&option=A", [
    ("Sidebar Atom 01.1.1", "Atom 01.1.1"),
    ("Sidebar Atom 01.1.2", "Atom 01.1.2"),
    ("Sidebar Atom 01.1.3", "Atom 01.1.3"),
    ("Sidebar Atom 01.2.1", "Atom 01.2.1"),
    ("Sidebar Atom 01.3.7", "Atom 01.3.7"),
    ("Sidebar Atom 01.4.3", "Atom 01.4.3"),
    ("Option Switcher", "Pedagogical Visual Presentation (Option A)"),
    ("SVG Rendered", "<svg viewBox=\"0 0 1000 600\""),
    ("Accessible Twin", "Accessible Semantic Text Twin"),
    ("Scene Plate Card", "16:9 Historical Scene Plate Card"),
    ("45-Second Exam Sketch", "45-Second Exam Hall Ballpoint Sketch"),
    ("MP Regional Footprint", "Madhya Pradesh Regional"),
    ("3-Marker Answer", "3-Marker Model Answer"),
    ("5-Marker Answer", "5-Marker Model Answer"),
    ("11-Marker Answer", "11-Marker Model Answer")
])
success = success and s4

if success:
    print("\n=======================================================")
    print("ALL 4 TIERS CONFIRMED FULLY VERIFIED, CLEAN & ZERO-DASH!")
    print("=======================================================")
    sys.exit(0)
else:
    print("\nVERIFICATION HAD ISSUES!")
    sys.exit(1)
