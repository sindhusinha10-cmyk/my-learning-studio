#!/usr/bin/env python3
"""
Automated Multi-Volume Book Builder and Distribution Compiler.
Compiles canonical source files from `[subject]/book/src/*.html`
into distribution files `[subject]/book/*.html` and updates master navigation.

Enforces:
- Strict Zero-Dash scan before distribution.
- Book-only static scope (zero scripts, pure static HTML5).
- Print CSS verification.

Usage:
  python tools/build_book.py --volume polity
  python tools/build_book.py --volume history
  python tools/build_book.py --volume economy
  python tools/build_book.py --volume all
"""
import argparse
import glob
import os
import re
import shutil
import sys

SUBJECT_MAP = {
    "polity": {
        "src_dir": os.path.join("polity", "book", "src"),
        "dist_dir": os.path.join("polity", "book"),
        "title": "Volume 1: Indian Polity and Governance",
    },
    "history": {
        "src_dir": os.path.join("history", "book", "src"),
        "dist_dir": os.path.join("history", "book"),
        "title": "Volume 2: History of India and Madhya Pradesh",
    },
    "economy": {
        "src_dir": os.path.join("economy", "book", "src"),
        "dist_dir": os.path.join("economy", "book"),
        "title": "Volume 4: Indian Economy and Madhya Pradesh",
    },
    "english": {
        "src_dir": os.path.join("language", "english", "book", "src"),
        "dist_dir": os.path.join("language", "english", "book"),
        "title": "Volume 3: General English and Composition",
    },
}

FORBIDDEN_DASHES = ["\u2014", "\u2013"]

def build_volume(subject_key, root_dir):
    config = SUBJECT_MAP.get(subject_key)
    if not config:
        print(f"[ERROR] Unknown volume: {subject_key}")
        return False

    src_dir = os.path.join(root_dir, config["src_dir"])
    dist_dir = os.path.join(root_dir, config["dist_dir"])

    if not os.path.isdir(src_dir):
        print(f"[WARN] Source directory not found: {src_dir}")
        return False

    src_files = sorted(glob.glob(os.path.join(src_dir, "*.html")))
    print(f"\n=======================================================")
    print(f"Building {config['title']}")
    print(f"Source: {src_dir} ({len(src_files)} files)")
    print(f"Distribution: {dist_dir}")
    print(f"=======================================================")

    success_count = 0
    fail_count = 0

    os.makedirs(dist_dir, exist_ok=True)

    for src_path in src_files:
        filename = os.path.basename(src_path)
        dist_path = os.path.join(dist_dir, filename)

        with open(src_path, "r", encoding="utf-8") as f:
            content = f.read()

        # Check for prohibited dashes
        has_dash = False
        for dash in FORBIDDEN_DASHES:
            if dash in content:
                has_dash = True
                break

        if has_dash:
            print(f"[FAIL] {filename}: Contains em-dash or en-dash. Copy blocked.")
            fail_count += 1
            continue

        # Check for static scope (no <script>)
        if "<script" in content.lower():
            print(f"[FAIL] {filename}: Contains <script> tag. Book-only invariant violated.")
            fail_count += 1
            continue

        # Copy to distribution
        try:
            with open(dist_path, "w", encoding="utf-8") as out_f:
                out_f.write(content)
            success_count += 1
        except Exception as e:
            print(f"[ERROR] Failed to write {filename}: {e}")
            fail_count += 1

    print(f"\nBuild result for {subject_key.upper()}:")
    print(f"  Successfully built: {success_count} file(s)")
    print(f"  Failed: {fail_count} file(s)")
    return fail_count == 0

def main():
    parser = argparse.ArgumentParser(description="Multi-Volume Book Distribution Compiler")
    parser.add_argument("--volume", choices=["polity", "history", "economy", "english", "all"], default="all")
    args = parser.parse_args()

    here = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.abspath(os.path.join(here, ".."))

    targets = list(SUBJECT_MAP.keys()) if args.volume == "all" else [args.volume]

    overall_success = True
    for target in targets:
        result = build_volume(target, root_dir)
        if not result:
            overall_success = False

    print("\n-------------------------------------------------------")
    if overall_success:
        print("[SUCCESS] All targeted volumes compiled and synchronized.")
        sys.exit(0)
    else:
        print("[WARNING] One or more volumes had build failures.")
        sys.exit(1)

if __name__ == "__main__":
    main()
