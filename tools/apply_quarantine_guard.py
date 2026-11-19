#!/usr/bin/env python3
"""Neutralize and guard all legacy quarantined scripts."""
import os
from pathlib import Path

GUARD = """# QUARANTINED SCRIPT - DO NOT EXECUTE
# This script has been retired and permanently blocked from execution
# or writing to any canonical book files.
raise RuntimeError("QUARANTINED: Execution blocked. This script is retired.")
"""

qdir = Path('work/quarantine-legacy-scripts')
for p in qdir.glob('*.py'):
    text = p.read_text(encoding='utf-8')
    if not text.startswith('# QUARANTINED SCRIPT'):
        p.write_text(GUARD + '\n' + text, encoding='utf-8')
        print(f"Guarded: {p}")
    else:
        print(f"Already guarded: {p}")
