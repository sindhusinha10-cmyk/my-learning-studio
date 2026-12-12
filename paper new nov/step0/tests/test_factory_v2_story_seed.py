"""Wave 2-3 contract tests for the factory_v2 router additions.

Covers:
- GET  /api/v2/health
- GET  /api/v2/jobs/{job_id} (found / 404)
- GET  /api/v2/jobs/{job_id}/events with after_seq filtering
- GET  /api/v2/books/{slug}/export-story-seed (story_seed.v1, POSIX md_path,
  sha256, honest license_verified)
- POST /api/v2/books/{slug}/errata (P15 patch, v1.0 -> v1.1, 423 on human lock)

Every test runs against a throwaway SQLite file under pytest tmp_path, so the
real runtime/factory.db is never touched.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import pytest

# step0 on sys.path so db_store / routers import without packaging the tree.
STEP0_DIR = Path(__file__).resolve().parents[1]
if str(STEP0_DIR) not in sys.path:
    sys.path.insert(0, str(STEP0_DIR))

from db_store import FactoryDBStore  # noqa: E402


@pytest.fixture()
def store(tmp_path, monkeypatch):
    """Isolated SQLite store; env is cleared so no Postgres backend is picked up."""
    monkeypatch.delenv('NEON_DATABASE_URL', raising=False)
    monkeypatch.delenv('DATABASE_URL', raising=False)
    monkeypatch.delenv('FACTORY_ALLOW_DRIVE_SYNC', raising=False)
    return FactoryDBStore(repo_root=tmp_path, sqlite_path=tmp_path / 'factory.db')


@pytest.fixture()
def client(store, tmp_path):
    """TestClient over the real v2 router, with the isolated store injected."""
    from fastapi import FastAPI
    from fastapi.testclient import TestClient
    from routers.factory_v2 import build_fastapi_v2_router

    app = FastAPI()
    app.include_router(build_fastapi_v2_router(tmp_path, store=store))
    return TestClient(app)


# --------------------------------------------------------------------------
# Seed helpers
# --------------------------------------------------------------------------
def _seed_subject_with_chapters(store: FactoryDBStore, slug: str):
    store.upsert_subject(slug)
    store.upsert_book(slug, 'b1', 'Test Book',
                      md_path='work/subjects/test/book.md',
                      sha256='a' * 64, pages_count=10, status='READY')
    store.save_chapter_checkpoint(slug, 'step5', 'ch1', status='DONE',
                                  approval_state='APPROVED', human_locked=False)
    store.save_chapter_checkpoint(slug, 'step5', 'ch2', status='DONE',
                                  approval_state='APPROVED', human_locked=False)
    store.save_chapter_checkpoint(slug, 'step5', 'ch3', status='DONE',
                                  approval_state='PENDING', human_locked=True)


def _seed_media_assets(store: FactoryDBStore, slug: str, license_ok: bool = True):
    if license_ok:
        store.upsert_media_asset(asset_id='asset1', subject_slug=slug,
                                 source_type='DATA_SVG', chapter_id='ch1',
                                 license_code='CC-BY-4.0')
        store.upsert_media_asset(asset_id='asset2', subject_slug=slug,
                                 source_type='REAL_ARCHIVAL', chapter_id='ch2',
                                 license_code='PUBLIC_DOMAIN')
    else:
        store.upsert_media_asset(asset_id='asset_bad', subject_slug=slug,
                                 source_type='REAL_ARCHIVAL', chapter_id='ch1',
                                 license_code='CC-BY-NC-4.0')


# --------------------------------------------------------------------------
# /health
# --------------------------------------------------------------------------
def test_health_endpoint(client):
    resp = client.get('/api/v2/health')
    assert resp.status_code == 200
    data = resp.json()
    assert data['ok'] is True
    assert data['service'] == 'factory-v2'
    assert data['status'] == 'healthy'


# --------------------------------------------------------------------------
# /jobs/{job_id}
# --------------------------------------------------------------------------
def test_get_job_found(client, store):
    job = store.create_job('economy', 'webapp:step2', step='step2')
    resp = client.get(f"/api/v2/jobs/{job['job_id']}")
    assert resp.status_code == 200
    data = resp.json()
    assert data['ok'] is True
    assert data['job']['job_id'] == job['job_id']


def test_get_job_not_found(client):
    resp = client.get('/api/v2/jobs/nonexistent_job_id')
    assert resp.status_code == 404
    assert 'detail' in resp.json()


# --------------------------------------------------------------------------
# /jobs/{job_id}/events with after_seq
# --------------------------------------------------------------------------
def test_job_events_after_seq(client, store):
    job = store.create_job('economy', 'webapp:step2', step='step2')
    job_id = job['job_id']
    store.emit_job_event(job_id, 'economy', 'step2', 'substep1', progress_pct=10)
    store.emit_job_event(job_id, 'economy', 'step2', 'substep2', progress_pct=50)
    store.emit_job_event(job_id, 'economy', 'step2', 'substep3', progress_pct=100, status='DONE')

    assert client.get(f'/api/v2/jobs/{job_id}/events').json()['count'] == 3

    data = client.get(f'/api/v2/jobs/{job_id}/events', params={'after_seq': 1}).json()
    assert data['count'] == 2
    assert [e['substep'] for e in data['events']] == ['substep2', 'substep3']

    data = client.get(f'/api/v2/jobs/{job_id}/events', params={'after_seq': 2}).json()
    assert data['count'] == 1
    assert data['events'][0]['substep'] == 'substep3'

    assert client.get(f'/api/v2/jobs/{job_id}/events', params={'after_seq': 10}).json()['count'] == 0


def test_job_events_not_found(client):
    assert client.get('/api/v2/jobs/nonexistent/events').status_code == 404


# --------------------------------------------------------------------------
# /books/{slug}/export-story-seed
# --------------------------------------------------------------------------
def test_story_seed_schema_posix_paths_sha256_and_license_true(client, store, tmp_path):
    slug = 'economy'
    _seed_subject_with_chapters(store, slug)
    _seed_media_assets(store, slug, license_ok=True)

    # Put a real chapter markdown file on disk at the recorded path so the
    # exporter can hash it. The path comes from checkpoint metadata, never
    # invented by the router.
    chapter_md = tmp_path / 'work' / 'subjects' / slug / 'chapters' / 'ch1.md'
    chapter_md.parent.mkdir(parents=True)
    chapter_md.write_text('# Chapter 1\n\nBody.\n', encoding='utf-8')
    store.save_chapter_checkpoint(slug, 'step5', 'ch1', status='DONE',
                                  approval_state='APPROVED', human_locked=False,
                                  metadata={'md_path': 'work/subjects/economy/chapters/ch1.md'})

    resp = client.get(f'/api/v2/books/{slug}/export-story-seed')
    assert resp.status_code == 200
    data = resp.json()

    assert data['schema'] == 'story_seed.v1'
    assert data['subject'] == slug
    assert re.match(r'^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$', data['generated_at'])
    assert data['license_verified'] is True
    assert 'license_reason' not in data

    chapters = {ch['chapter_id']: ch for ch in data['chapters']}
    assert set(chapters) == {'ch1', 'ch2', 'ch3'}
    ch1 = chapters['ch1']
    assert '\\' not in ch1['md_path']
    assert ch1['md_path'] == 'work/subjects/economy/chapters/ch1.md'
    assert re.match(r'^[0-9a-f]{64}$', ch1['sha256'])
    # sha256 must be the real file digest
    import hashlib
    assert ch1['sha256'] == hashlib.sha256(chapter_md.read_bytes()).hexdigest()


def test_story_seed_license_verified_false_when_gate_fails(client, store):
    slug = 'polity'
    _seed_subject_with_chapters(store, slug)
    _seed_media_assets(store, slug, license_ok=False)  # CC-BY-NC asset

    resp = client.get(f'/api/v2/books/{slug}/export-story-seed')
    assert resp.status_code == 200
    data = resp.json()
    assert data['schema'] == 'story_seed.v1'
    assert data['license_verified'] is False
    assert 'license_reason' in data
    assert 'CRIT-COMM-LIC' in data['license_reason']


def test_story_seed_license_verified_false_without_evidence(client, store):
    """No registered media assets means no CRIT-COMM-LIC evidence: honest false."""
    slug = 'geography'
    _seed_subject_with_chapters(store, slug)

    data = client.get(f'/api/v2/books/{slug}/export-story-seed').json()
    assert data['license_verified'] is False
    assert data['license_reason'] == 'no_media_assets_registered'


def test_story_seed_bad_slug_returns_400(client):
    assert client.get('/api/v2/books/INVALID SLUG/export-story-seed').status_code == 400


def test_story_seed_empty_subject(client, store):
    store.upsert_subject('empty-subject')
    data = client.get('/api/v2/books/empty-subject/export-story-seed').json()
    assert data['schema'] == 'story_seed.v1'
    assert data['chapters'] == []
    assert data['license_verified'] is False


def test_story_seed_envelope_top_level_read_only_and_default_audio_mode(client, store):
    slug = 'economy'
    _seed_subject_with_chapters(store, slug)

    data = client.get(f'/api/v2/books/{slug}/export-story-seed').json()
    # read_only is true at the envelope top level ...
    assert data['read_only'] is True
    # ... and the nested copy inside story is kept.
    assert data['story']['read_only'] is True
    # default audio mode, on the envelope and in the nested payload
    assert data['audio_mode'] == 'sfx_only_text_popups'
    assert data['story']['audio_mode'] == 'sfx_only_text_popups'
    assert data['story']['audio_mode_fields'] == ['text_popup_cues']
    assert 'text_popup_cues' in data['story']
    assert 'narration_segments' not in data['story']
    assert 'sfx_cues' not in data['story']


def test_story_seed_voice_plus_sfx_accepted(client, store):
    slug = 'economy'
    _seed_subject_with_chapters(store, slug)

    resp = client.get(f'/api/v2/books/{slug}/export-story-seed',
                      params={'audio_mode': 'voice_plus_sfx'})
    assert resp.status_code == 200
    data = resp.json()
    assert data['audio_mode'] == 'voice_plus_sfx'
    assert data['story']['audio_mode'] == 'voice_plus_sfx'
    assert data['story']['audio_mode_fields'] == ['narration_segments', 'sfx_cues']
    assert 'narration_segments' in data['story']
    assert 'sfx_cues' in data['story']
    assert 'text_popup_cues' not in data['story']


def test_story_seed_invalid_audio_mode_returns_400(client, store):
    _seed_subject_with_chapters(store, 'economy')

    resp = client.get('/api/v2/books/economy/export-story-seed',
                      params={'audio_mode': 'voice_only'})
    assert resp.status_code == 400
    assert 'audio_mode' in resp.json()['detail']


def test_export_story_seed_rejects_invalid_audio_mode():
    step4_dir = Path(__file__).resolve().parents[2] / 'step4'
    if str(step4_dir) not in sys.path:
        sys.path.insert(0, str(step4_dir))
    from commercial_release import export_story_seed

    book_state = {'book_id': 'b1', 'chapters': []}

    with pytest.raises(ValueError, match='audio_mode'):
        export_story_seed(book_state, audio_mode='karaoke')
    with pytest.raises(ValueError, match='audio_mode'):
        export_story_seed({'book_id': 'b1', 'chapters': [], 'audio_mode': 'narration_only'})

    seed = export_story_seed(book_state)
    assert seed['read_only'] is True
    assert seed['audio_mode'] == 'sfx_only_text_popups'

    seed = export_story_seed(book_state, audio_mode='voice_plus_sfx')
    assert seed['audio_mode'] == 'voice_plus_sfx'

    # book_state field is honored when no explicit argument is given,
    # and the explicit argument wins over the field.
    seed = export_story_seed({'book_id': 'b1', 'chapters': [], 'audio_mode': 'voice_plus_sfx'})
    assert seed['audio_mode'] == 'voice_plus_sfx'
    seed = export_story_seed({'book_id': 'b1', 'chapters': [], 'audio_mode': 'voice_plus_sfx'},
                             audio_mode='sfx_only_text_popups')
    assert seed['audio_mode'] == 'sfx_only_text_popups'


# --------------------------------------------------------------------------
# /books/{slug}/errata (P15 patcher)
# --------------------------------------------------------------------------
def test_errata_patch_applies_and_bumps_version(client, store):
    slug = 'economy'
    _seed_subject_with_chapters(store, slug)

    resp = client.post(f'/api/v2/books/{slug}/errata', json={
        'chapter_id': 'ch1',
        'block_id': 'block1',
        'new_content': 'Corrected content for block 1.',
        'reason': 'Fix factual error in paragraph 3',
        'author': 'owner',
    })
    assert resp.status_code == 200
    data = resp.json()
    assert data['ok'] is True
    assert data['edition_version'] == 'v1.1'
    entry = data['changelog_entry']
    assert entry['from_version'] == 'v1.0'
    assert entry['to_version'] == 'v1.1'
    assert entry['chapter_id'] == 'ch1'
    assert entry['block_id'] == 'block1'
    assert entry['reason'] == 'Fix factual error in paragraph 3'
    assert entry['author'] == 'owner'
    assert re.match(r'^[0-9a-f]{64}$', entry['old_sha256'])
    assert re.match(r'^[0-9a-f]{64}$', entry['new_sha256'])
    assert entry['human_locked_respected'] is True

    # The patch outcome was persisted on the checkpoint
    cps = {cp['chapter_id']: cp for cp in store.list_chapter_checkpoints(slug)}
    assert cps['ch1']['output_sha256'] == entry['new_sha256']
    assert cps['ch1']['metadata']['edition_version'] == 'v1.1'


def test_errata_human_locked_chapter_returns_423(client, store):
    slug = 'economy'
    _seed_subject_with_chapters(store, slug)  # ch3 is human_locked=True

    resp = client.post(f'/api/v2/books/{slug}/errata', json={
        'chapter_id': 'ch3', 'block_id': 'block1',
        'new_content': 'Attempted edit', 'reason': 'Test', 'author': 'owner',
    })
    assert resp.status_code == 423
    assert 'human_locked' in str(resp.json().get('detail', '')).lower()


def test_errata_human_locked_block_returns_423(client, store):
    slug = 'economy'
    _seed_subject_with_chapters(store, slug)
    store.save_chapter_checkpoint(
        slug, 'step5', 'ch1', status='DONE', approval_state='APPROVED',
        human_locked=False,
        metadata={'blocks': [{'block_id': 'block_locked', 'human_locked': True,
                             'content': 'Locked content'}]},
    )

    resp = client.post(f'/api/v2/books/{slug}/errata', json={
        'chapter_id': 'ch1', 'block_id': 'block_locked',
        'new_content': 'Attempted edit', 'reason': 'Test block lock', 'author': 'owner',
    })
    assert resp.status_code == 423


def test_errata_force_unlock_bypasses_human_lock(client, store):
    slug = 'economy'
    _seed_subject_with_chapters(store, slug)

    resp = client.post(f'/api/v2/books/{slug}/errata', json={
        'chapter_id': 'ch3', 'block_id': 'block1',
        'new_content': 'Forced edit', 'reason': 'Owner override',
        'author': 'owner', 'force_unlock': True,
    })
    assert resp.status_code == 200
    assert resp.json()['edition_version'] == 'v1.1'


def test_errata_rejects_bad_dashes_with_400(client, store):
    slug = 'economy'
    _seed_subject_with_chapters(store, slug)

    resp = client.post(f'/api/v2/books/{slug}/errata', json={
        'chapter_id': 'ch1', 'block_id': 'block1',
        'new_content': 'Bad ' + chr(0x2014) + ' dash', 'reason': 'Test', 'author': 'owner',
    })
    assert resp.status_code == 400


def test_errata_invalid_body_returns_400(client, store):
    slug = 'economy'
    _seed_subject_with_chapters(store, slug)

    # missing chapter_id
    assert client.post(f'/api/v2/books/{slug}/errata', json={
        'block_id': 'block1', 'new_content': 'x', 'reason': 'y',
    }).status_code == 400
    # missing new_content
    assert client.post(f'/api/v2/books/{slug}/errata', json={
        'chapter_id': 'ch1', 'block_id': 'block1', 'reason': 'y',
    }).status_code == 400


def test_errata_nonexistent_chapter_returns_404(client, store):
    slug = 'economy'
    _seed_subject_with_chapters(store, slug)

    resp = client.post(f'/api/v2/books/{slug}/errata', json={
        'chapter_id': 'nonexistent_chapter', 'block_id': 'block1',
        'new_content': 'x', 'reason': 'y',
    })
    assert resp.status_code == 404


def test_errata_bad_slug_returns_400(client):
    resp = client.post('/api/v2/books/INVALID SLUG/errata', json={
        'chapter_id': 'ch1', 'block_id': 'block1', 'new_content': 'x', 'reason': 'y',
    })
    assert resp.status_code == 400


# --------------------------------------------------------------------------
# Regression: existing Wave 1 routes still work
# --------------------------------------------------------------------------
def test_existing_routes_unaffected(client, store):
    assert client.get('/api/v2/subjects').json()['ok'] is True

    store.upsert_subject('economy')
    assert client.get('/api/v2/subjects/economy/steps/step2/reports').status_code == 200
    assert client.get('/api/v2/locks').status_code == 200
    assert client.get('/api/v2/subjects/economy/suggestions').status_code == 200
    assert client.get('/api/v2/subjects/economy/quarantine').status_code == 200


if __name__ == '__main__':
    pytest.main([__file__, '-v'])