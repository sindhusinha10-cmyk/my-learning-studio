"""Pytest collection guard for the release bundle.

test_full.py and test_full_workflow.py are ad-hoc manual smoke scripts, not
tests: at import they launch a server from a hardcoded F: drive path on port
8088. Collected by pytest they fail during import with WinError 267 on this
host. They stay on disk for manual use and are skipped from collection here.
"""
from __future__ import annotations

from pathlib import Path

_AD_HOC_SCRIPTS = {
    str(Path(__file__).resolve().parent / "test_full.py"),
    str(Path(__file__).resolve().parent / "test_full_workflow.py"),
}


def pytest_ignore_collect(collection_path, config):
    try:
        path = str(Path(str(collection_path)).resolve())
    except (OSError, ValueError):
        return None
    if path in _AD_HOC_SCRIPTS:
        return True
    return None
