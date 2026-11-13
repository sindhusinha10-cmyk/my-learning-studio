# tools/check_temp_isolation.py
# Automated Temp Isolation and Production Cleanliness Checker
# Enforces Universal Temp Folder Rule and prevents scratch file leakage into production.
# Strictly adheres to Zero-Dash Invariant (0 em-dashes, 0 en-dashes).

import os
import sys
import re

DEFAULT_TARGET = "polity-New"

REQUIRED_PILLARS = [
    "00-specs",
    "01-blueprints",
    "02-research-and-data",
    "03-visuals-pipeline",
    "04-analysis-and-audits",
    "05-communication",
    "06-production-src",
    "07-exam-vault"
]

SCRATCH_EXTENSIONS = {".tmp", ".temp", ".scratch", ".bak", ".swp"}
SCRATCH_PATTERNS = [re.compile(r"^temp_.*", re.IGNORECASE), re.compile(r".*_scratch\..*", re.IGNORECASE)]

def check_temp_isolation(target_dir=DEFAULT_TARGET):
    errors = []
    warnings = []
    
    if not os.path.exists(target_dir):
        return False, [f"Target directory '{target_dir}' does not exist."]

    # Rule 1: Every required pillar must contain a temp/ folder
    for pillar in REQUIRED_PILLARS:
        pillar_path = os.path.join(target_dir, pillar)
        if os.path.exists(pillar_path):
            temp_path = os.path.join(pillar_path, "temp")
            if not os.path.exists(temp_path) or not os.path.isdir(temp_path):
                errors.append(f"Missing required temp folder: {temp_path}")
        else:
            warnings.append(f"Pillar directory not yet initialized: {pillar_path}")

    # Rule 2: No scratch files outside of temp/ directories
    for root, dirs, files in os.walk(target_dir):
        rel_root = os.path.relpath(root, target_dir)
        is_in_temp = "temp" in rel_root.split(os.sep)

        for f in files:
            ext = os.path.splitext(f)[1].lower()
            file_path = os.path.join(root, f)

            # If file has scratch extension or pattern outside temp, raise error
            if not is_in_temp:
                if ext in SCRATCH_EXTENSIONS or any(p.match(f) for p in SCRATCH_PATTERNS):
                    errors.append(f"Scratch file leaking outside temp folder: {file_path}")

            # Rule 3: Production source files must never contain links or references to temp/
            if "06-production-src" in rel_root.split(os.sep) and ext in {".html", ".css", ".js"}:
                try:
                    with open(file_path, "r", encoding="utf-8") as src_file:
                        content = src_file.read()
                        if re.search(r"(/temp/|\\temp\\|[\"']\.\.?/[^\"']*temp/)", content, re.IGNORECASE):
                            errors.append(f"Production file references a temp path: {file_path}")
                except Exception as e:
                    errors.append(f"Could not read production file {file_path}: {e}")

    return len(errors) == 0, errors

def main():
    target = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_TARGET
    success, errors = check_temp_isolation(target)
    
    if success:
        print(f"PASS: Temp-isolation verified for '{target}'. All temporary files strictly isolated.")
        sys.exit(0)
    else:
        print(f"FAIL: Temp-isolation violations detected in '{target}':")
        for err in errors:
            print(f"  - {err}")
        sys.exit(1)

if __name__ == "__main__":
    main()

