"""Automated API-UI Contract Scanner (Spec 16 US-25).

Walks frontend/src/**/*.{js,jsx,ts,tsx} and extracts every string literal that
starts with /api/ (single quotes, double quotes and backticks, including paths
passed to postJson/putJson/postForm and template literals). Each literal is
normalized (template interpolations become placeholders, query strings are
dropped) and must match a backend route from EITHER source:

  (a) the OpenAPI schema of the FastAPI v2 app built from
      routers/factory_v2.py:build_fastapi_v2_router (prefix /api/v2), or
  (b) the native route strings scraped from step0/server.py source
      (url.path / post_url.path / self.path equality checks, ``in (...)``
      route tuples, and startswith prefixes - a prefix match counts).

A small explicit allowlist covers genuinely dynamic paths; every entry carries
a comment explaining why it cannot be statically resolved.
"""

from __future__ import annotations

import pathlib
import re
import sys
import tempfile
import unittest
from typing import Dict, List, Set

# ----------------------------------------------------------------------
# Frontend extraction
# ----------------------------------------------------------------------

# Any quoted literal (single, double, backtick) whose content starts with /api/.
# The content is captured up to the matching quote; normalization below trims
# anything that is not part of a path (HTML entities in comments, prose, ...).
FRONTEND_LITERAL_RE = re.compile(r"""(['"`])(/api/[^'"`\n]*)\1""")

# ${...} template interpolation (encodeURIComponent(...), subjectParam, ...)
TEMPLATE_VAR_RE = re.compile(r'\$\{[^}]*\}')

QUERY_RE = re.compile(r'\?.*$')

# Characters allowed in a normalized path. Everything after the first other
# character is dropped: this keeps paths from comments like
# "/api/v2/subjects/&#123;slug&#125;/suggestions" from being read as endpoints.
PATH_CHARS_RE = re.compile(r'[^A-Za-z0-9_/{}\-.]')

MULTI_SLASH_RE = re.compile(r'/{2,}')


def _truncate_to_path(text: str) -> str:
    match = PATH_CHARS_RE.search(text)
    if match:
        text = text[:match.start()]
    return text


def _clean(text: str) -> str:
    text = _truncate_to_path(text)
    text = MULTI_SLASH_RE.sub('/', text)
    if len(text) > 1 and text.endswith('/'):
        text = text.rstrip('/')
    return text


def path_variants(raw: str) -> List[str]:
    """Normalized variants of one frontend literal.

    Variant 1 keeps placeholders (``${x}`` -> ``{var}``) so path parameters such
    as /api/v2/jobs/<id>/stream still line up with FastAPI routes.
    Variant 2 drops interpolations entirely, because most ``${...}`` suffixes in
    this codebase are query strings (``${subjectParam}`` is ``?subject=...`` or
    empty), so /api/step1/state${subjectParam} really is /api/step1/state.
    A literal is covered when either variant matches a backend route.
    """
    variants: List[str] = []
    for replacement in ('{var}', ''):
        text = TEMPLATE_VAR_RE.sub(replacement, raw)
        text = QUERY_RE.sub('', text)
        text = _clean(text)
        if text and text not in variants:
            variants.append(text)
    return variants


def extract_frontend_api_calls(frontend_src: pathlib.Path) -> Dict[str, Set[str]]:
    """Return {filename: set(normalized primary variant)} for every /api/ literal."""
    calls_by_file: Dict[str, Set[str]] = {}
    if not frontend_src.is_dir():
        return calls_by_file
    for p in sorted(frontend_src.rglob('*')):
        if p.suffix not in {'.js', '.jsx', '.ts', '.tsx'}:
            continue
        txt = p.read_text(encoding='utf-8', errors='ignore')
        found: Set[str] = set()
        for match in FRONTEND_LITERAL_RE.finditer(txt):
            variants = path_variants(match.group(2))
            if variants:
                found.add(variants[0])
        if found:
            calls_by_file[p.name] = found
    return calls_by_file


def extract_frontend_literals(frontend_src: pathlib.Path) -> Dict[str, Dict[str, List[str]]]:
    """Return {filename: {primary_variant: [all variants]}} for matching."""
    literals_by_file: Dict[str, Dict[str, List[str]]] = {}
    if not frontend_src.is_dir():
        return literals_by_file
    for p in sorted(frontend_src.rglob('*')):
        if p.suffix not in {'.js', '.jsx', '.ts', '.tsx'}:
            continue
        txt = p.read_text(encoding='utf-8', errors='ignore')
        entries: Dict[str, List[str]] = {}
        for match in FRONTEND_LITERAL_RE.finditer(txt):
            variants = path_variants(match.group(2))
            if variants:
                entries.setdefault(variants[0], [])
                for v in variants:
                    if v not in entries[variants[0]]:
                        entries[variants[0]].append(v)
        if entries:
            literals_by_file[p.name] = entries
    return literals_by_file


# ----------------------------------------------------------------------
# Backend extraction
# ----------------------------------------------------------------------

OPENAPI_PARAM_RE = re.compile(r'\{[^}]+\}')


def normalize_openapi_path(path: str) -> str:
    """{job_id} -> {var} so FastAPI routes compare against frontend variants."""
    return OPENAPI_PARAM_RE.sub('{var}', path)


def extract_fastapi_v2_routes(step0_dir: pathlib.Path) -> Set[str]:
    """Build the FastAPI v2 app and return its OpenAPI paths (normalized)."""
    if str(step0_dir) not in sys.path:
        sys.path.insert(0, str(step0_dir))
    from fastapi import FastAPI
    from routers.factory_v2 import build_fastapi_v2_router
    from db_store import FactoryDBStore

    routes: Set[str] = set()
    with tempfile.TemporaryDirectory() as tmp:
        repo_root = pathlib.Path(tmp)
        store = FactoryDBStore(repo_root=repo_root, sqlite_path=repo_root / 'runtime' / 'factory.db',
                               postgres_url='')
        router = build_fastapi_v2_router(repo_root, store=store)
        app = FastAPI()
        app.include_router(router)
        for path in app.openapi().get('paths', {}).keys():
            routes.add(normalize_openapi_path(path))
    return routes


NATIVE_EXACT_RE = re.compile(
    r"""(?:url|post_url|self)\.path\s*==\s*(['"])(/api/[^'"]+)\1"""
)
NATIVE_TUPLE_RE = re.compile(
    r"""(?:url|post_url|self)\.path\s+in\s+\(([^)]*)\)""", re.DOTALL
)
NATIVE_PREFIX_RE = re.compile(
    r"""(?:url|post_url|self)\.path\.startswith\(\s*(['"])(/api/[^'"]+)\1"""
)
API_LITERAL_RE = re.compile(r"""/api/[A-Za-z0-9_/.\-]+""")


def extract_native_server_routes(server_py: pathlib.Path) -> (Set[str], Set[str]):
    """Scrape server.py for native routes.

    Returns (exact_paths, prefix_paths):
    - exact: url.path == '/api/...' plus every '/api/...' inside
      `url.path in (...)` route tuples (GET and POST dispatch both use them).
    - prefix: url.path.startswith('/api/...') families; a prefix match counts.
    """
    exact: Set[str] = set()
    prefixes: Set[str] = set()
    txt = server_py.read_text(encoding='utf-8', errors='ignore')
    for m in NATIVE_EXACT_RE.finditer(txt):
        exact.add(m.group(2))
    for m in NATIVE_TUPLE_RE.finditer(txt):
        for lit in API_LITERAL_RE.findall(m.group(1)):
            exact.add(lit)
    for m in NATIVE_PREFIX_RE.finditer(txt):
        prefixes.add(m.group(2).rstrip('/'))
    return exact, prefixes


# ----------------------------------------------------------------------
# Allowlist: genuinely dynamic paths, each with a reason
# ----------------------------------------------------------------------

ALLOWLIST: Dict[str, str] = {
    # ValidationTestingPanel.jsx builds requests by string concatenation:
    # '/api/' + step + '/job/' + jobId, '/api/' + step + '/' + kind + '-subject',
    # '/api/' + step + '/run-pillars', '/api/reports/' + kind + '/' + step + '/' + slug.
    # Only the '/api/' prefix literal is visible statically; every concrete
    # route it can produce (/api/<step>/job/<id>, /api/<step>/<kind>-subject,
    # /api/<step>/run-pillars, /api/reports/validation/<id>) is registered in
    # server.py, so the prefix is safe but cannot be resolved further.
    '/api': 'concatenated at runtime from step/kind variables; concrete routes exist in server.py',
}


# ----------------------------------------------------------------------
# Matching
# ----------------------------------------------------------------------


def is_covered(path: str, fastapi_routes: Set[str], exact: Set[str], prefixes: Set[str]) -> bool:
    if path in fastapi_routes or path in exact:
        return True
    return any(path.startswith(pref) for pref in prefixes)


def find_missing_backend_routes(
    literals_by_file: Dict[str, Dict[str, List[str]]],
    fastapi_routes: Set[str],
    exact: Set[str],
    prefixes: Set[str],
    allowlist: Dict[str, str],
) -> Dict[str, List[str]]:
    """{file: [missing primary variants]} for every literal with no backend match."""
    missing: Dict[str, List[str]] = {}
    for fname, entries in sorted(literals_by_file.items()):
        gaps: List[str] = []
        for primary, variants in sorted(entries.items()):
            if primary in allowlist:
                continue
            if not any(is_covered(v, fastapi_routes, exact, prefixes) for v in variants):
                gaps.append(primary)
        if gaps:
            missing[fname] = gaps
    return missing


class TestApiUiContract(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.root = pathlib.Path(__file__).resolve().parents[1]
        cls.frontend_src = cls.root / 'frontend' / 'src'
        cls.server_py = cls.root / 'step0' / 'server.py'
        cls.step0_dir = cls.root / 'step0'

        cls.fastapi_v2_routes = extract_fastapi_v2_routes(cls.step0_dir)
        cls.native_exact, cls.native_prefixes = extract_native_server_routes(cls.server_py)
        cls.literals = extract_frontend_literals(cls.frontend_src)

    def _missing(self) -> Dict[str, List[str]]:
        return find_missing_backend_routes(
            self.literals,
            self.fastapi_v2_routes,
            self.native_exact,
            self.native_prefixes,
            ALLOWLIST,
        )

    def test_contract_no_missing_endpoints(self) -> None:
        """Every frontend /api/ literal must match a FastAPI v2 or native route."""
        missing = self._missing()
        if missing:
            print('\n[Contract] MISSING ENDPOINTS:')
            for fname, paths in missing.items():
                for path in paths:
                    print(f'  - {path}  ({fname})')
            total = sum(len(v) for v in missing.values())
            print(f'\nTotal missing: {total}')
            print(f'FastAPI v2 routes: {len(self.fastapi_v2_routes)}')
            print(f'Native exact routes: {len(self.native_exact)}')
            print(f'Native prefix families: {len(self.native_prefixes)}')
        self.assertEqual(
            missing,
            {},
            f'Frontend API paths with no matching backend route: {missing}',
        )

    def test_contract_scanner_detects_missing_routes_accurately(self) -> None:
        """The scanner flags a bogus endpoint and accepts a real one."""
        with tempfile.TemporaryDirectory() as tmp:
            fake_src = pathlib.Path(tmp)
            (fake_src / 'FakeView.jsx').write_text(
                "api.get('/api/state');\n"
                "api.get('/api/definitely-not-a-real-endpoint');\n"
                "postJson(apiBase, `/api/v2/jobs/${encodeURIComponent(jobId)}/cancel`, {});\n",
                encoding='utf-8',
            )
            literals = extract_frontend_literals(fake_src)
        missing = find_missing_backend_routes(
            literals, self.fastapi_v2_routes, self.native_exact, self.native_prefixes, ALLOWLIST
        )
        self.assertIn('/api/definitely-not-a-real-endpoint', missing.get('FakeView.jsx', []))
        self.assertNotIn('/api/state', missing.get('FakeView.jsx', []))
        self.assertNotIn('/api/v2/jobs/{var}/cancel', missing.get('FakeView.jsx', []))

    def test_step0_view_has_zero_missing_routes(self) -> None:
        missing = self._missing()
        self.assertEqual(missing.get('Step0View.jsx', []), [])

    def test_allowlist_is_small_and_explained(self) -> None:
        """Every allowlist entry carries a reason and the list stays small."""
        self.assertLessEqual(len(ALLOWLIST), 10, 'Allowlist is growing: fix the contract instead?')
        for path, reason in ALLOWLIST.items():
            self.assertTrue(path.startswith('/api'), f'Allowlist entry is not an API path: {path}')
            self.assertGreaterEqual(len(reason.strip()), 20, f'Allowlist reason too thin for {path}')

    def test_allowlist_entries_are_actually_used(self) -> None:
        """Stale allowlist entries are removed instead of lingering."""
        all_primaries = {p for entries in self.literals.values() for p in entries}
        for path in ALLOWLIST:
            self.assertIn(path, all_primaries, f'Allowlist entry no longer referenced by frontend: {path}')


if __name__ == '__main__':
    unittest.main()
