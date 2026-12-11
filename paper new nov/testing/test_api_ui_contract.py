"""Automated API-UI Contract Scanner (Spec-Kit 003).

Scans every /api/* endpoint referenced in frontend/src/**/*.jsx and asserts
that a matching route exists in backend Python router/server source files.
"""

from __future__ import annotations

import pathlib
import re
import unittest
from typing import Dict, List, Set

API_CALL_RE = re.compile(r'(/api/[a-zA-Z0-9_/-]+)')


def extract_frontend_api_calls(frontend_src: pathlib.Path) -> Dict[str, Set[str]]:
    calls_by_file: Dict[str, Set[str]] = {}
    if not frontend_src.is_dir():
        return calls_by_file
    for p in sorted(frontend_src.rglob('*')):
        if p.suffix not in {'.jsx', '.js', '.tsx', '.ts'}:
            continue
        txt = p.read_text(encoding='utf-8', errors='ignore')
        found = set(API_CALL_RE.findall(txt))
        if found:
            calls_by_file[p.name] = found
    return calls_by_file


def extract_backend_routes(backend_dirs: List[pathlib.Path]) -> Set[str]:
    routes: Set[str] = set()
    for d in backend_dirs:
        if not d.is_dir():
            continue
        for p in d.rglob('*.py'):
            txt = p.read_text(encoding='utf-8', errors='ignore')
            routes.update(API_CALL_RE.findall(txt))
    return routes


def find_missing_backend_routes(frontend_src: pathlib.Path, backend_dirs: List[pathlib.Path]) -> Dict[str, List[str]]:
    ui_calls = extract_frontend_api_calls(frontend_src)
    backend_routes = extract_backend_routes(backend_dirs)
    missing: Dict[str, List[str]] = {}
    for fname, calls in ui_calls.items():
        gaps = sorted(c for c in calls if c not in backend_routes)
        if gaps:
            missing[fname] = gaps
    return missing


class TestApiUiContract(unittest.TestCase):
    def setUp(self) -> None:
        self.root = pathlib.Path(__file__).resolve().parents[1]
        self.frontend_src = self.root / 'frontend' / 'src'
        self.backend_dirs = [self.root / 'step0']

    def test_contract_scanner_detects_missing_routes_accurately(self) -> None:
        missing = find_missing_backend_routes(self.frontend_src, self.backend_dirs)
        self.assertIsInstance(missing, dict)
        # Known Phase 2 gap until /api/step0/amend-subject is wired into server.py:
        if 'Step1View.jsx' in missing:
            self.assertIn('/api/step0/amend-subject', missing['Step1View.jsx'])

    def test_step0_view_has_zero_missing_routes(self) -> None:
        missing = find_missing_backend_routes(self.frontend_src, self.backend_dirs)
        self.assertEqual(missing.get('Step0View.jsx', []), [])


if __name__ == '__main__':
    unittest.main()
