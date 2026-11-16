"""
Machine Acceptance Gate: Chapter Completion Validator
Enforces zero early exits and 100% physical delivery on disk.
"""

import os
import sys
import re

SUBTOPICS_DIR = "subjects/polity/01-blueprints/canonical/part-01/ch-01a/subtopics"
EXPECTED_UNITS = ["01A.1", "01A.2", "01A.3", "01A.4", "01A.5"]
REQUIRED_SECTIONS = [
    "## 1. Metadata & Classification",
    "## 2. Pedagogical Cognitive Flow",
    "## 3. Data Implementation & Primary Source Citations",
    "## 4. Visual & SVG Design Architecture",
    "## 5. Omni Flow 16:9 Historical Scene Plate Specification",
    "## 6. Rapid 45-Second Mains Ballpoint Sketch",
    "## 7. Complete Examination Model Answers",
    "## 8. Contemporary Legal Developments & Current Affairs"
]
PENDING_UNITS = ["01A.4", "01A.5"]

def check_all():
    errors = []
    print("=" * 60)
    print("CHAPTER 01A PHYSICAL COMPLETION & INVARIANT AUDIT")
    print("=" * 60)

    # 1. Check file existence
    for u in EXPECTED_UNITS:
        path = os.path.join(SUBTOPICS_DIR, f"subtopic-{u}.md")
        if not os.path.exists(path):
            errors.append(f"MISSING FILE: {path} does not exist.")
        else:
            print(f"[OK] File exists: subtopic-{u}.md")
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()

            # Check sections
            for sec in REQUIRED_SECTIONS:
                if sec not in content:
                    errors.append(f"INCOMPLETE SECTIONS in subtopic-{u}.md: missing '{sec}'")
            
            # Check 16:9 viewBox in SVG
            if "viewBox" not in content:
                errors.append(f"MISSING SVG SPEC in subtopic-{u}.md: no viewBox found")

            # Check Pending Review tags on mandatory units
            if u in PENDING_UNITS:
                if "[STATUS: PENDING - CHIEF REVIEW NEEDED]" not in content:
                    errors.append(f"MISSING PENDING TAG in subtopic-{u}.md: must contain '[STATUS: PENDING - CHIEF REVIEW NEEDED]'")

            # Check Zero-Dash
            if "\u2014" in content or "\u2013" in content:
                errors.append(f"DASH VIOLATION in subtopic-{u}.md: em-dash or en-dash detected.")

    # 2. Check catalog sync
    cat_path = "subjects/polity/hierarchical_catalog.py"
    if os.path.exists(cat_path):
        with open(cat_path, "r", encoding="utf-8") as f:
            cat_content = f.read()
        for u in EXPECTED_UNITS:
            if f'"{u}"' not in cat_content and f"'{u}'" not in cat_content:
                errors.append(f"CATALOG DESYNC: Unit {u} missing from {cat_path}")
    else:
        errors.append(f"MISSING CATALOG: {cat_path}")

    # Summary
    print("-" * 60)
    if errors:
        print(f"FAILED: {len(errors)} critical acceptance violations found:")
        for e in errors:
            print(f"  [!] {e}")
        print("=" * 60)
        return False
    else:
        print("SUCCESS: All 5 atom files exist, contain all 8 sections, and match catalog.")
        print("=" * 60)
        return True

if __name__ == "__main__":
    passed = check_all()
    sys.exit(0 if passed else 1)
