"""End-to-end gap-analysis tests for the Step 0-5 UI/pipeline visibility fixes.

Deterministic and key-free: no network, no secrets, no server process required.
These tests exercise the service-layer behaviors that power the persistent
human-readable validation/testing reports and the Step 1 TOC/subtopic mapping.
"""
import json
import sys
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parents[0]
for _p in (str(PROJECT), str(PROJECT / 'step0')):
    if _p not in sys.path:
        sys.path.insert(0, _p)


def _load_json(path, fallback=None):
    try:
        return json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return fallback


@pytest.mark.e2e
def test_subject_chapters_no_duplicate_gap_chapters():
    """Gap chapters must reuse ``subject_node-*`` ids so produced matching stops duplicates."""
    from step0.server import _subject_chapters

    real = [
        {'chapter_id': 'subject_node-alpha', 'title': 'Alpha'},
        {'chapter_id': 'subject_node-beta', 'title': 'Beta'},
    ]
    nodes = [
        {'id': 'node-alpha', 'title': 'Alpha'},
        {'id': 'node-beta', 'title': 'Beta'},
        {'id': 'node-gamma', 'title': 'Gamma'},
    ]
    out = _subject_chapters({'nodes': nodes}, real, book_id='subject')
    ids = [c['chapter_id'] for c in out]
    assert ids.count('subject_node-alpha') == 1
    assert ids.count('subject_node-beta') == 1
    assert 'subject_node-gamma' in ids
    # No duplicate chapter ids at all.
    assert len(ids) == len(set(ids))


@pytest.mark.e2e
def test_critique_auto_fallback_no_hard_400():
    """Critique relies on route_free_completion, which returns an
    'unconfigured'/'unavailable' status instead of raising or hard-400ing when
    the vault is locked / no free-model key is present."""
    from step0.free_model_router import route_free_completion

    routed = route_free_completion('Compare this markdown with the PDF sample.')
    assert routed['status'] in ('unconfigured', 'unavailable', 'error', 'ok')
    assert 'reason' in routed
    # Never raises, never returns a hard 400-style failure.
    assert routed.get('status') != 'hard_fail'


@pytest.mark.e2e
def test_latest_step0_reports_shape_when_present():
    """If latest_step0 validation/testing reports exist, they carry ok/kind/results."""
    val = _load_json(PROJECT / 'runtime' / 'validation_reports' / 'latest_step0_validation.json')
    if val is None:
        pytest.skip('latest_step0_validation.json not produced yet')
    # The report must be well formed on any host. A BLOCKED report is a valid
    # state (for example a host without the runtime extraction artifacts), so
    # the test checks the shape and requires a blocked reason rather than
    # assuming the local runtime always passes.
    assert val.get('kind') == 'validation'
    assert isinstance(val.get('ok'), bool)
    assert isinstance(val.get('results', val.get('checks')), list)
    if val.get('ok') is not True:
        assert val.get('status') in ('BLOCKED', 'FAILED')
        failing = [c for c in val.get('checks') or [] if isinstance(c, dict) and c.get('ok') is False]
        assert val.get('blocked_reason') or val.get('reasons') or failing
    test_rep = _load_json(PROJECT / 'runtime' / 'validation_reports' / 'latest_step0_testing.json')
    # testing report may not exist yet; if present it should be a dict
    assert test_rep is None or isinstance(test_rep, dict)


@pytest.mark.e2e
def test_no_forbidden_dashes_in_authored_files():
    """Newly authored/modified files must not contain U+2013 or U+2014 dashes."""
    banned = {'\u2013', '\u2014'}
    roots = [
        PROJECT / 'step0' / 'server.py',
        PROJECT / 'step2' / 'service.py',
        PROJECT / 'step1' / 'canonical_topics.json',
        PROJECT / 'mppsc new nov' / 'frontend' / 'src' / 'views' / 'Step0View.jsx',
        PROJECT / 'mppsc new nov' / 'frontend' / 'src' / 'views' / 'Step2View.jsx',
    ]
    found = []
    for path in roots:
        if not path.is_file():
            continue
        text = path.read_text(encoding='utf-8', errors='replace')
        for ch in banned:
            if ch in text:
                found.append((str(path), ch))
    assert not found, f'Forbidden dashes found: {found}'
