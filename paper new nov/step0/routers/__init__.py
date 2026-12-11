"""Modular router helpers for Step 0 server slim-down.

Exports standalone, stdlib-only helper functions so `step0/server.py` and CLI
utilities can import them without altering existing HTTP routes or Port 8089.
"""
from __future__ import annotations

from .system_health import (
    detect_duplicate_drive_filenames,
    inspect_frontend_dist_freshness,
    scaffold_subject_workspace,
    verify_geo_catalog,
)

__all__ = [
    "inspect_frontend_dist_freshness",
    "detect_duplicate_drive_filenames",
    "scaffold_subject_workspace",
    "verify_geo_catalog",
]
