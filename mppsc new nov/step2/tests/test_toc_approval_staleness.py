"""Regression tests for Step 2 TOC approval staleness (specs/001 US02, V03, V05).

An Owner approval is bound to the exact TOC hash the Owner saw. When the
accepted handoff copy or the current Step 1 consolidated TOC no longer matches
that hash, check_gate must block with APPROVAL_STALE until the Owner re-accepts
the exact TOC. Touching unrelated files must not block (V04). When nothing
current can be compared the legacy eligible result stands and the unverified
state is recorded as staleness_check NOT_RUN in gate.json, never hidden.

Standard library only. No network, no subprocess. pytest tmp_path fixtures,
mirroring the Step2Service(root) construction used by test_step2_service.py.

Only ASCII hyphens appear in this file; no en dash (U+2013) or em dash
(U+2014) characters appear anywhere.
"""

import hashlib
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

import service  # noqa: E402
from service import Step2Service  # noqa: E402

PROJECT = Path(__file__).resolve().parents[2]

TOC_A = {
    'books': {
        'book-a': [
            {'id': 'n1', 'title': 'Unit 1', 'level': 1, 'page_start': 1, 'page_end': 9},
        ],
    },
    'node_count': 1,
}

TOC_B = {
    'books': {
        'book-a': [
            {'id': 'n1', 'title': 'Unit 1', 'level': 1, 'page_start': 1, 'page_end': 9},
            {'id': 'n2', 'title': 'Unit 2', 'level': 1, 'page_start': 10, 'page_end': 19},
        ],
    },
    'node_count': 2,
}


def canonical_sha(toc_json):
    """The exact canonical hash Step 1 accept_toc records as toc_sha256."""
    return hashlib.sha256(
        json.dumps(toc_json, sort_keys=True, ensure_ascii=False).encode('utf-8')
    ).hexdigest()


def write_handoff(root, toc_json, consolidated_id=1):
    """Write an accepted-TOC handoff the way Step 1 accept_toc does."""
    toc_sha = canonical_sha(toc_json)
    handoff_dir = root / 'runtime' / 'step1' / 'accepted' / toc_sha
    handoff_dir.mkdir(parents=True, exist_ok=True)
    (handoff_dir / 'toc.json').write_text(
        json.dumps(toc_json, ensure_ascii=False, indent=2, sort_keys=True) + '\n',
        encoding='utf-8')
    handoff = {
        'schema_version': 'step1.accepted.v1',
        'acceptance_status': 'ACCEPTED_M4',
        'is_accepted_toc': True,
        'accepted_by': 'Owner',
        'accepted_at': '2026-12-07T00:00:00Z',
        'consolidated_id': consolidated_id,
        'toc_sha256': toc_sha,
        'skeleton_sha256': '',
        'manifest_sha256': '',
        'toc_evidence_sha256': '',
        'c1_checklist': [],
    }
    (handoff_dir / 'acceptance.json').write_text(
        json.dumps(handoff, ensure_ascii=False, indent=2, sort_keys=True) + '\n',
        encoding='utf-8')
    return toc_sha


def read_gate(root):
    return json.loads((root / 'runtime' / 'step2' / 'gate.json').read_text(encoding='utf-8'))


def test_matching_handoff_still_eligible(tmp_path):
    """An intact accepted handoff with nothing current to compare stays eligible,
    and the unverified staleness state is visible in gate.json, not hidden."""
    svc = Step2Service(tmp_path)
    write_handoff(tmp_path, TOC_A, consolidated_id=1)
    ok, reason = svc.check_gate()
    assert (ok, reason) == (True, '')
    gate = read_gate(tmp_path)
    assert gate['source'] == 'handoff_only'
    assert gate['staleness_check'] == 'NOT_RUN'
    assert gate['acceptance_status'] == 'ACCEPTED_M4'
    assert gate['is_accepted_toc'] is True


def test_mutated_handoff_toc_blocks(tmp_path):
    """Editing the accepted toc.json copy after acceptance breaks the hash the
    Owner signed, so Step 2 blocks with APPROVAL_STALE."""
    svc = Step2Service(tmp_path)
    write_handoff(tmp_path, TOC_A, consolidated_id=1)
    handoff_dir = next((tmp_path / 'runtime' / 'step1' / 'accepted').iterdir())
    (handoff_dir / 'toc.json').write_text(
        json.dumps(TOC_B, ensure_ascii=False, indent=2, sort_keys=True) + '\n',
        encoding='utf-8')
    assert canonical_sha(TOC_B) != canonical_sha(TOC_A)
    ok, reason = svc.check_gate()
    assert ok is False
    assert reason.startswith('APPROVAL_STALE'), reason
    gate = read_gate(tmp_path)
    assert gate['source'] == 'staleness'
    assert gate['staleness_check'] == 'FAIL'


def test_unrelated_file_touch_does_not_block(tmp_path):
    """V04: writes under runtime/step2 and a queue-like log under runtime/step1
    (neither toc.json nor acceptance.json) must not invalidate the approval."""
    svc = Step2Service(tmp_path)
    write_handoff(tmp_path, TOC_A, consolidated_id=1)
    (tmp_path / 'runtime' / 'step2' / 'scratch.txt').write_text('touch\n', encoding='utf-8')
    (tmp_path / 'runtime' / 'step1' / 'queue.log').write_text('{"queue": true}\n', encoding='utf-8')
    ok, reason = svc.check_gate()
    assert (ok, reason) == (True, '')


def test_current_toc_file_mismatch_blocks(tmp_path):
    """Without a database, a runtime/step1/toc.json whose content no longer
    hashes to the accepted hash blocks with APPROVAL_STALE."""
    svc = Step2Service(tmp_path)
    write_handoff(tmp_path, TOC_A, consolidated_id=1)
    (tmp_path / 'runtime' / 'step1' / 'toc.json').write_text(
        json.dumps(TOC_B, ensure_ascii=False, indent=2, sort_keys=True) + '\n',
        encoding='utf-8')
    ok, reason = svc.check_gate()
    assert ok is False
    assert reason.startswith('APPROVAL_STALE'), reason
    gate = read_gate(tmp_path)
    assert gate['source'] == 'staleness'
    assert gate['staleness_check'] == 'FAIL'


def test_current_toc_file_match_passes(tmp_path):
    """Without a database, a runtime/step1/toc.json matching the accepted hash
    keeps the gate green and the verification is recorded as PASS."""
    svc = Step2Service(tmp_path)
    write_handoff(tmp_path, TOC_A, consolidated_id=1)
    (tmp_path / 'runtime' / 'step1' / 'toc.json').write_text(
        json.dumps(TOC_A, ensure_ascii=False, indent=2, sort_keys=True) + '\n',
        encoding='utf-8')
    ok, reason = svc.check_gate()
    assert (ok, reason) == (True, '')
    gate = read_gate(tmp_path)
    assert gate['source'] == 'staleness'
    assert gate['staleness_check'] == 'PASS'


def _create_db_with_consolidated_rows(tmp_path, rows):
    """Create runtime/step1/step1.db holding the given ConsolidatedToc rows in order."""
    from sqlalchemy import create_engine
    from sqlalchemy.orm import sessionmaker
    backend = PROJECT / 'backend' / 'step0_backend'
    if str(backend) not in sys.path:
        sys.path.insert(0, str(backend))
    from models import Base, ConsolidatedToc
    db_path = tmp_path / 'runtime' / 'step1' / 'step1.db'
    db_path.parent.mkdir(parents=True, exist_ok=True)
    engine = create_engine('sqlite:///' + db_path.as_posix(), future=True)
    try:
        Base.metadata.create_all(engine)
        session = sessionmaker(bind=engine, future=True)()
        try:
            for toc_json in rows:
                session.add(ConsolidatedToc(
                    schema_version='step1.consolidated.v1',
                    toc_json=toc_json,
                    books_included=sorted((toc_json.get('books') or {}).keys()),
                    source_toc_sha256=canonical_sha(toc_json),
                ))
            session.commit()
        finally:
            session.close()
    finally:
        engine.dispose()
    return db_path


def test_newer_consolidated_toc_row_blocks(tmp_path):
    """A ConsolidatedToc row with a higher id than the accepted handoff's
    consolidated_id means a newer merged TOC exists, so the approval is stale."""
    try:
        import sqlalchemy  # noqa: F401
    except ImportError:
        pytest.skip('sqlalchemy unavailable; the database staleness path stays NOT_RUN')
    svc = Step2Service(tmp_path)
    write_handoff(tmp_path, TOC_A, consolidated_id=1)
    # Row id 1 is what the Owner accepted; row id 2 is a newer merged TOC.
    _create_db_with_consolidated_rows(tmp_path, [TOC_A, TOC_B])
    ok, reason = svc.check_gate()
    assert ok is False
    assert reason.startswith('APPROVAL_STALE'), reason
    gate = read_gate(tmp_path)
    assert gate['source'] == 'staleness'
    assert gate['staleness_check'] == 'FAIL'
