"""Shared pytest bootstrap for the Step 0 backend suite.

Puts `paper new nov/step0` on sys.path so tests can import step0_guards,
db_store and routers.factory_v2 without packaging the tree.
"""
from __future__ import annotations

import sys
from pathlib import Path

STEP0_DIR = Path(__file__).resolve().parents[1]
PROJECT_DIR = STEP0_DIR.parent
REPO_ROOT = PROJECT_DIR.parent

for entry in (STEP0_DIR, PROJECT_DIR, REPO_ROOT):
    text = str(entry)
    if text not in sys.path:
        sys.path.insert(0, text)
