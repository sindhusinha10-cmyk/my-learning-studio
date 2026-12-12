"""Governance guard tests for the kilo-qa lane.

Covers:
- Zero U+2013/U+2014 dashes across kilo-qa lane-owned prose, specs, SVGs, and code.
- Manual-only Owner gates: auto-sign attempts must fail (PermissionError / 403).
- human_locked=true block overwrite must return 423 Locked.
- Active lock collision must return 409 Conflict.
- Vite initial JS bundle budget: gzipped entry bundle must not exceed 150 KB.

Subject-scoped tests support ``--subject <slug>`` (default: ``economy``) or
``--all`` (run over every known subject). Static scans target the kilo-qa lane's
owned artifacts (``testing/``, ``kilocoderules``, ``.kilocoderules``,
``AGENTS.md``, ``.studio/NORTH-STAR.md``); the repository contains pre-existing
dashes and ``.phase-*`` tokens in out-of-scope legacy/generated content that this
lane does not own and must not modify (read-only outside ``testing/`` and
``.kilocoderules``).

No server is required: all HTTP-facing guards are exercised through the
factory_v2 TestClient against an isolated SQLite store under pytest tmp_path,
and Owner gates are exercised directly on FactoryDBStore.
"""
from __future__ import annotations

import gzip
import re
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent
STEP0_DIR = REPO / 'paper new nov' / 'step0'
if str(STEP0_DIR) not in sys.path:
    sys.path.insert(0, str(STEP0_DIR))

from db_store import FactoryDBStore  # noqa: E402
from routers.factory_v2 import build_fastapi_v2_router  # noqa: E402

from fastapi import FastAPI  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

OWNER_GATES = ('step0_accept', 'step1_accept_toc', 'pilot_calibration', 'step5_signoff')
KNOWN_SUBJECTS = ('economy', 'polity')
BUNDLE_BUDGET_BYTES = 150 * 1024
DASH_CHARS = ('\u2013', '\u2014')  # U+2013 en-dash, U+2014 em-dash
PHASE_TOKEN_RE = re.compile(r'\.phase-\w+')

LANE_SCOPE = [
    REPO / 'testing',
    REPO / 'kilocoderules',
    REPO / '.kilocoderules',
    REPO / 'AGENTS.md',
    REPO / '.studio' / 'NORTH-STAR.md',
]


def pytest_generate_tests(metafunc):
    # --subject and --all are registered by testing/conftest.py (--all defaults
    # to True = platform-wide). --subject <slug> scopes to a single subject.
    if 'subject' in metafunc.fixturenames:
        slug = metafunc.config.getoption('--subject')
        subjects = [slug] if slug else list(KNOWN_SUBJECTS)
        metafunc.parametrize('subject', subjects)


def _clear_postgres_env(monkeypatch):
    monkeypatch.delenv('NEON_DATABASE_URL', raising=False)
    monkeypatch.delenv('DATABASE_URL', raising=False)
    monkeypatch.delenv('FACTORY_ALLOW_DRIVE_SYNC', raising=False)


def _make_store(tmp_path, monkeypatch):
    _clear_postgres_env(monkeypatch)
    return FactoryDBStore(repo_root=tmp_path, sqlite_path=tmp_path / 'factory.db')


def _make_client(tmp_path, store):
    app = FastAPI()
    app.include_router(build_fastapi_v2_router(repo_root=tmp_path, store=store))
    return TestClient(app)


def _lane_files():
    """Yield every file owned by the kilo-qa lane (its read/write scope)."""
    seen = set()
    for entry in LANE_SCOPE:
        if not entry.exists():
            continue
        if entry.is_dir():
            for path in entry.rglob('*'):
                if path.is_file() and not path.is_symlink() and path not in seen:
                    seen.add(path)
                    yield path
        elif entry.is_file() and entry not in seen:
            seen.add(entry)
            yield entry


def _read_text(path):
    try:
        return path.read_text(encoding='utf-8')
    except (UnicodeDecodeError, OSError):
        return None


# --------------------------------------------------------------------------
# Static scans (lane scope, no server)
# --------------------------------------------------------------------------

def test_zero_dashes_repo():
    """Scan kilo-qa lane-owned prose, specs, SVGs, and code for U+2013/U+2014 dashes."""
    offending = []
    for path in _lane_files():
        text = _read_text(path)
        if text is None:
            continue
        for ch in DASH_CHARS:
            if ch in text:
                offending.append(str(path))
                break
    assert not offending, (
        'U+2013/U+2014 dashes found in lane-owned files: ' + ', '.join(sorted(offending))
    )


def test_no_phase_banned_tokens():
    """No .phase-* banned tokens may appear in kilo-qa lane-owned text."""
    offending = []
    for path in _lane_files():
        text = _read_text(path)
        if text is None:
            continue
        if PHASE_TOKEN_RE.search(text):
            offending.append(str(path))
    assert not offending, (
        '.phase-* banned tokens found in lane-owned files: ' + ', '.join(sorted(offending))
    )


# --------------------------------------------------------------------------
# Owner gates: auto-sign must fail (manual-only gates)
# --------------------------------------------------------------------------

def test_owner_gate_auto_sign_fails(subject, tmp_path, monkeypatch):
    """Auto-signing any Owner gate without explicit_owner_action must raise PermissionError."""
    store = _make_store(tmp_path, monkeypatch)
    store.upsert_subject(subject)
    for gate in OWNER_GATES:
        with pytest.raises(PermissionError):
            store.set_owner_gate(subject, gate, 'ACCEPTED', accepted_by='Owner')
    # Control: explicit owner action (manual sign) is permitted and not treated as auto-sign.
    result = store.set_owner_gate(
        subject, 'step0_accept', 'ACCEPTED', accepted_by='Owner',
        explicit_owner_action=True,
    )
    assert result['status'] == 'ACCEPTED'


# --------------------------------------------------------------------------
# human_locked block overwrite -> 423 Locked
# --------------------------------------------------------------------------

def test_human_locked_block_overwrite(subject, tmp_path, monkeypatch):
    """Overwriting a human_locked=true block via /api/v2/books/{slug}/errata must return 423."""
    store = _make_store(tmp_path, monkeypatch)
    store.upsert_subject(subject)
    store.upsert_book(subject, 'b1', 'Test Book', status='READY')
    store.save_chapter_checkpoint(
        subject, 'step5', 'ch1',
        status='DONE', human_locked=True, approval_state='APPROVED',
        metadata={'blocks': [{'block_id': 'block1', 'content': 'original', 'human_locked': False}]},
    )
    client = _make_client(tmp_path, store)
    resp = client.post(f'/api/v2/books/{subject}/errata', json={
        'chapter_id': 'ch1',
        'block_id': 'block1',
        'new_content': 'edited text',
        'reason': 'governance guard test',
    })
    assert resp.status_code == 423, 'expected 423 Locked, got ' + str(resp.status_code)
    body = resp.json()
    detail = body.get('detail') if isinstance(body, dict) else {}
    assert 'human_locked' in str(detail).lower()


# --------------------------------------------------------------------------
# Active lock collision -> 409 Conflict
# --------------------------------------------------------------------------

def test_active_lock_collision_409(subject, tmp_path, monkeypatch):
    """Claiming an already-held active lock with a different agent must return 409."""
    store = _make_store(tmp_path, monkeypatch)
    resource_id = f'subject:{subject}:step2'
    store.claim_lock(
        resource_id=resource_id, owner_agent='agent-a',
        subject_slug=subject, step='step2',
    )
    client = _make_client(tmp_path, store)
    resp = client.post('/api/v2/locks/claim', json={
        'resource_id': resource_id,
        'agent_name': 'agent-b',
        'subject': subject,
        'step': 'step2',
    })
    assert resp.status_code == 409, 'expected 409 Conflict, got ' + str(resp.status_code)
    body = resp.json()
    detail = body.get('detail') if isinstance(body, dict) else {}
    assert detail.get('conflict') is True or detail.get('acquired') is False


# --------------------------------------------------------------------------
# Vite initial JS bundle budget: gzipped entry bundle <= 150 KB
# --------------------------------------------------------------------------

def test_vite_bundle_budget_150kb():
    """Gzipped Vite entry bundle must not exceed 150 KB."""
    dist = REPO / 'paper new nov' / 'frontend' / 'dist'
    entry = None
    index_html = dist / 'index.html'
    if index_html.is_file():
        match = re.search(r'src="([^"]*\.js)"', index_html.read_text(encoding='utf-8'))
        if match:
            candidate = dist / 'assets' / Path(match.group(1)).name
            if candidate.is_file():
                entry = candidate
    if entry is None:
        candidates = sorted(
            (dist / 'assets').glob('*.js'), key=lambda p: p.stat().st_size, reverse=True
        )
        entry = candidates[0] if candidates else None
    assert entry is not None and entry.is_file(), 'No Vite entry bundle found under frontend/dist'
    raw = entry.read_bytes()
    gzipped = gzip.compress(raw, compresslevel=9)
    assert len(gzipped) <= BUNDLE_BUDGET_BYTES, (
        'gzipped entry bundle %s is %d bytes, exceeds 150 KB budget (%d bytes)'
        % (entry.name, len(gzipped), BUNDLE_BUDGET_BYTES)
    )
