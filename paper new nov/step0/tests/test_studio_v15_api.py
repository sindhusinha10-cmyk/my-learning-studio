"""Spec 16 US-24 API functional and negative suite for Studio v2.

Covers every Spec 15/16 v2 endpoint registered by studio_v15_routes.py:
- GET /api/v2/subjects (progress_pct + health_state keys)
- GET /api/v2/subjects/{slug}/reports/traceability
- GET+PUT /api/v2/subjects/{slug}/steps/{step}/blueprints (SVG font floor)
- GET /api/v2/notifications and POST /api/v2/notifications/{id}/read
- GET /api/v2/vault/status; POST /vault/unlock (401 then 429), /vault/lock, /vault/toggle-ai
- GET/PUT /api/v2/registry/skills-mcp; GET/PUT /api/v2/settings; POST /api/v2/settings/logo
- POST /api/v2/books/{slug}/prompt (bad scope 400)
- POST /api/v2/books/{slug}/crewai/run (423 / 403 VAULT_LOCKED / 202 local / 400)
- Owner gate negative: the real store API rejects an automated accept
- Vault session hardening: wrong password, rate limit, auto-lock, lock zeroes keys, masking

When allure-pytest is installed each test is decorated with @allure.title and
@allure.description; otherwise the US-24 / AC-24.x / AI thought line lives in
each docstring.
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

STEP0_DIR = Path(__file__).resolve().parents[1]
if str(STEP0_DIR) not in sys.path:
    sys.path.insert(0, str(STEP0_DIR))

from db_store import FactoryDBStore, validate_subject_slug  # noqa: E402
from routers.factory_v2 import build_fastapi_v2_router  # noqa: E402
import secret_vault as vault_backend  # noqa: E402
import studio_v15_routes as sv15  # noqa: E402
import studio.security.vault_session as vs  # noqa: E402

try:
    import allure
    HAS_ALLURE = True
except ImportError:
    HAS_ALLURE = False


def api_test_meta(ac_id: str, thought: str):
    """Attach US-24 metadata: Allure title/description when installed, docstring always."""
    def decorator(func):
        if HAS_ALLURE:
            func = allure.title('US-24 / AC-' + ac_id)(func)
            func = allure.description(thought)(func)
        func.__doc__ = ('US-24 / AC-' + ac_id + ' / AI thought: ' + thought
                        + '\n\n' + (func.__doc__ or ''))
        return func
    return decorator


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------
@pytest.fixture()
def store(tmp_path, monkeypatch):
    """Isolated SQLite store; no Postgres backend is picked up."""
    monkeypatch.delenv('NEON_DATABASE_URL', raising=False)
    monkeypatch.delenv('DATABASE_URL', raising=False)
    monkeypatch.delenv('FACTORY_ALLOW_DRIVE_SYNC', raising=False)
    return FactoryDBStore(repo_root=tmp_path, sqlite_path=tmp_path / 'factory.db')


@pytest.fixture(autouse=True)
def vault_isolation(tmp_path, monkeypatch):
    """Keep the vault singleton, rate limiter and vault file out of the real repo state."""
    monkeypatch.setattr(vs, '_session_instance', None)
    monkeypatch.setattr(vs._RateLimiter, '_failures', {})
    vault_path = tmp_path / 'secrets.enc'
    monkeypatch.setattr(vault_backend, 'VAULT_PATH', vault_path)
    monkeypatch.setattr(vs, '_INTERNAL_AI_FILE', tmp_path / 'internal_ai.enabled')
    yield vault_path
    vs._session_instance = None


@pytest.fixture()
def client(store, tmp_path):
    """TestClient over the real v2 router with the isolated store."""
    app = FastAPI()
    app.include_router(build_fastapi_v2_router(tmp_path, store=store))
    return TestClient(app)


@pytest.fixture()
def ai_switches(monkeypatch):
    """Deterministic Internal AI switch and Local Worker availability for route tests."""
    state = {'internal_ai': False, 'local_worker': False}

    def read_enabled() -> bool:
        return state['internal_ai']

    def write_enabled(enabled: bool) -> bool:
        state['internal_ai'] = bool(enabled)
        return bool(enabled)

    def worker() -> bool:
        return state['local_worker']

    monkeypatch.setattr(sv15, 'read_internal_ai_enabled', read_enabled)
    monkeypatch.setattr(sv15, 'write_internal_ai_enabled', write_enabled)
    monkeypatch.setattr(sv15, 'local_worker_available', worker)
    # The crew worker thread would call a free model router; keep the run deterministic.
    monkeypatch.setattr(sv15, '_run_crew_job', lambda *args, **kwargs: None)
    return state


# ---------------------------------------------------------------------------
# Subjects
# ---------------------------------------------------------------------------
@api_test_meta('24.1', 'The subjects listing must carry progress_pct and health_state for every subject.')
def test_get_subjects_exposes_progress_and_health(client, store):
    store.upsert_subject('economy', is_active=True)
    resp = client.get('/api/v2/subjects')
    assert resp.status_code == 200
    data = resp.json()
    assert data['ok'] is True
    row = next(s for s in data['subjects'] if s['slug'] == 'economy')
    assert 'progress_pct' in row
    assert 'health_state' in row
    assert 0 <= row['progress_pct'] <= 100
    assert row['health_state'] in ('healthy', 'owner', 'running', 'error')


@api_test_meta('24.2', 'Traceability report must answer for a valid slug and reject an invalid one.')
def test_traceability_positive_and_negative(client, store):
    store.upsert_subject('economy')
    ok = client.get('/api/v2/subjects/economy/reports/traceability')
    assert ok.status_code == 200
    assert ok.json()['ok'] is True
    bad = client.get('/api/v2/subjects/Bad%20Slug/reports/traceability')
    assert bad.status_code == 400


# ---------------------------------------------------------------------------
# Blueprints (SVG font floor)
# ---------------------------------------------------------------------------
@api_test_meta('24.3', 'Blueprint PUT must reject any SVG text below the 12px print floor and accept 12px.')
def test_blueprints_font_floor(client, store):
    store.upsert_subject('economy')
    get_empty = client.get('/api/v2/subjects/economy/steps/step1/blueprints')
    assert get_empty.status_code == 200
    assert get_empty.json()['svg_font_floor_px'] == 12

    ok = client.put('/api/v2/subjects/economy/steps/step1/blueprints', json={
        'svg_blueprint': '<svg><text font-size="12px">Legible</text></svg>',
        'writing_blueprint': 'Write it plainly.',
    })
    assert ok.status_code == 200
    assert ok.json()['blueprint']['svg_blueprint'].find('12px') != -1

    too_small = client.put('/api/v2/subjects/economy/steps/step1/blueprints', json={
        'svg_blueprint': '<svg><text font-size="11px">Too small</text></svg>',
    })
    assert too_small.status_code == 400
    assert '12px' in too_small.json()['detail']

    pt_too_small = client.put('/api/v2/subjects/economy/steps/step1/blueprints', json={
        'svg_blueprint': '<svg><text font-size="8pt">Too small</text></svg>',
    })
    assert pt_too_small.status_code == 400

    # A stored small font is flagged on read, not silently accepted as printable.
    store.upsert_blueprint('economy', 'step2', {'svg_blueprint': '<svg><text font-size="9px">x</text></svg>'})
    read_back = client.get('/api/v2/subjects/economy/steps/step2/blueprints')
    assert read_back.status_code == 200
    assert read_back.json()['svg_font_floor_violated'] is True


# ---------------------------------------------------------------------------
# Notifications
# ---------------------------------------------------------------------------
@api_test_meta('24.4', 'Notifications list keeps manual rows and marking one read flips is_read; unknown id is 404.')
def test_notifications_list_and_read(client, store):
    store.insert_notification({'id': 'manual_1', 'severity': 'info', 'title': 'Hello'})
    listed = client.get('/api/v2/notifications')
    assert listed.status_code == 200
    body = listed.json()
    assert body['count'] >= 1
    assert any(n['id'] == 'manual_1' for n in body['notifications'])

    marked = client.post('/api/v2/notifications/manual_1/read', json={'is_read': True})
    assert marked.status_code == 200
    assert marked.json()['notification']['is_read'] is True

    missing = client.post('/api/v2/notifications/nope/read', json={})
    assert missing.status_code == 404


# ---------------------------------------------------------------------------
# Vault routes
# ---------------------------------------------------------------------------
@api_test_meta('24.5', 'Vault status masks values; wrong password is 401; the 6th attempt in 60s is 429 with Retry-After; lock succeeds.')
def test_vault_status_unlock_401_then_429_and_lock(client, vault_isolation):
    secret_value = 'sk-live-supersecret-abcdef'
    vault_backend.seal(vault_isolation, 'correct-password', {'OPENROUTER_API_KEY': secret_value})

    status = client.get('/api/v2/vault/status')
    assert status.status_code == 200
    body = status.json()
    assert body['vault_unlocked'] is False
    assert body['vault_exists'] is True
    assert secret_value not in status.text
    for masked in body['key_names_masked']:
        assert '*' in masked

    # Five wrong attempts -> 401 each.
    for _ in range(5):
        resp = client.post('/api/v2/vault/unlock', json={'password': 'wrong'})
        assert resp.status_code == 401

    # The 6th attempt in the rolling 60s window is refused with 429 + Retry-After,
    # even with the correct password.
    limited = client.post('/api/v2/vault/unlock', json={'password': 'correct-password'})
    assert limited.status_code == 429
    assert 'Retry-After' in limited.headers
    assert int(limited.headers['Retry-After']) >= 1

    locked = client.post('/api/v2/vault/lock')
    assert locked.status_code == 200


@api_test_meta('24.6', 'Unlocking with the right password succeeds and never echoes the secret value.')
def test_vault_unlock_success(client, vault_isolation):
    vault_backend.seal(vault_isolation, 'correct-password', {'OPENROUTER_API_KEY': 'sk-live-abc12345'})
    resp = client.post('/api/v2/vault/unlock', json={'password': 'correct-password'})
    assert resp.status_code == 200
    assert resp.json()['unlocked'] is True
    assert 'sk-live-abc12345' not in resp.text
    status = client.get('/api/v2/vault/status').json()
    assert status['vault_unlocked'] is True


@api_test_meta('24.7', 'Toggle AI is refused (400) while locked with no worker and accepted once a worker is available.')
def test_vault_toggle_ai(client, ai_switches):
    denied = client.post('/api/v2/vault/toggle-ai', json={'enabled': True})
    assert denied.status_code == 400

    ai_switches['local_worker'] = True
    allowed = client.post('/api/v2/vault/toggle-ai', json={'enabled': True})
    assert allowed.status_code == 200
    assert allowed.json()['internal_ai_enabled'] is True

    off = client.post('/api/v2/vault/toggle-ai', json={'enabled': False})
    assert off.status_code == 200
    assert off.json()['internal_ai_enabled'] is False


# ---------------------------------------------------------------------------
# Registry and settings
# ---------------------------------------------------------------------------
@api_test_meta('24.8', 'Registry GET/PUT and settings GET/PUT work; logo POST rejects a non-SVG body with 400.')
def test_registry_and_settings(client, store, tmp_path, monkeypatch):
    listed = client.get('/api/v2/registry/skills-mcp')
    assert listed.status_code == 200
    assert listed.json()['ok'] is True

    store.upsert_registry_entry({'kind': 'skill', 'name': 'demo-skill', 'internal_enabled': True})
    toggled = client.put('/api/v2/registry/skills-mcp', json={'id': 'skill:demo-skill', 'internal_enabled': False})
    assert toggled.status_code == 200
    assert toggled.json()['entry']['internal_enabled'] is False

    settings = client.get('/api/v2/settings')
    assert settings.status_code == 200
    assert 'settings' in settings.json()
    assert 'vault' in settings.json()

    updated = client.put('/api/v2/settings', json={'settings': {'publisher_name': 'Test Publisher'}})
    assert updated.status_code == 200
    assert store.list_studio_settings()['settings']['publisher_name'] == 'Test Publisher'

    unknown = client.put('/api/v2/settings', json={'settings': {'not_a_key': 1}})
    assert unknown.status_code == 400

    bad_logo = client.post('/api/v2/settings/logo', json={'svg': 'not an svg'})
    assert bad_logo.status_code == 400

    # Valid SVG writes inside the (monkeypatched) runtime dir, never the real one.
    monkeypatch.setattr(sv15, '_RUNTIME', tmp_path / 'runtime')
    good_logo = client.post('/api/v2/settings/logo', json={'svg': '<svg xmlns="http://www.w3.org/2000/svg"></svg>'})
    assert good_logo.status_code == 200
    assert (tmp_path / 'runtime' / 'studio' / 'brand_logo.svg').is_file()


# ---------------------------------------------------------------------------
# Prompt composer
# ---------------------------------------------------------------------------
@api_test_meta('24.9', 'Prompt composer builds a prompt for a good scope and rejects a bad scope with 400.')
def test_prompt_composer(client, store):
    store.upsert_subject('economy')
    ok = client.post('/api/v2/books/economy/prompt', json={'scope': 'blueprint'})
    assert ok.status_code == 200
    assert ok.json()['scope'] == 'blueprint'
    assert '12px' in ok.json()['prompt']

    bad = client.post('/api/v2/books/economy/prompt', json={'scope': 'bad'})
    assert bad.status_code == 400


# ---------------------------------------------------------------------------
# CrewAI runner
# ---------------------------------------------------------------------------
@api_test_meta('24.10', 'CrewAI run: 423 when Internal AI is off; 403 VAULT_LOCKED for cloud providers while locked.')
def test_crewai_vault_locked_403(client, store, ai_switches):
    store.upsert_subject('economy')

    ai_switches['internal_ai'] = False
    off = client.post('/api/v2/books/economy/crewai/run', json={'scope': 'full_book'})
    assert off.status_code == 423

    ai_switches['internal_ai'] = True
    locked = client.post('/api/v2/books/economy/crewai/run', json={'scope': 'full_book', 'provider': 'cloud'})
    assert locked.status_code == 403
    assert locked.json()['detail'].startswith('VAULT_LOCKED')

    openrouter = client.post('/api/v2/books/economy/crewai/run', json={'scope': 'full_book', 'provider': 'openrouter'})
    assert openrouter.status_code == 403

    bad_provider = client.post('/api/v2/books/economy/crewai/run', json={'provider': 'gpt'})
    assert bad_provider.status_code == 400


@api_test_meta('24.11', 'CrewAI run: provider local succeeds (202) with Internal AI on and a Local Worker, even while the vault is locked.')
def test_crewai_local_provider_bypasses_vault(client, store, ai_switches):
    store.upsert_subject('economy')
    ai_switches['internal_ai'] = True
    ai_switches['local_worker'] = True
    resp = client.post('/api/v2/books/economy/crewai/run', json={'scope': 'full_book', 'provider': 'local'})
    assert resp.status_code == 202
    assert resp.json()['provider'] == 'local'


@api_test_meta('24.12', 'CrewAI run: cloud provider succeeds (202) once the vault is unlocked.')
def test_crewai_cloud_after_unlock(client, store, ai_switches, vault_isolation):
    store.upsert_subject('economy')
    ai_switches['internal_ai'] = True
    vault_backend.seal(vault_isolation, 'correct-password', {'OPENROUTER_API_KEY': 'sk-live-abc12345'})
    assert client.post('/api/v2/vault/unlock', json={'password': 'correct-password'}).status_code == 200
    resp = client.post('/api/v2/books/economy/crewai/run', json={'scope': 'step1', 'provider': 'cloud'})
    assert resp.status_code == 202
    assert resp.json()['provider'] == 'cloud'


@api_test_meta('24.13', 'CrewAI run rejects path traversal slugs with 400 (or 404 when the URL normalizes away) and never creates a job.')
def test_crewai_path_traversal_rejected(client, store, ai_switches):
    store.upsert_subject('economy')
    ai_switches['internal_ai'] = True

    # httpx collapses '../' before routing, so that URL dies at 404; what matters
    # is that it is rejected and no job is created.
    resp = client.post('/api/v2/books/../etc/crewai/run', json={'scope': 'full_book'})
    assert resp.status_code in (400, 404)

    # Backslash traversal survives URL encoding and hits the route: 400 from the slug validator.
    resp = client.post('/api/v2/books/..%5Cetc/crewai/run', json={'scope': 'full_book'})
    assert resp.status_code == 400
    assert 'Invalid subject slug' in resp.json()['detail']

    resp = client.post('/api/v2/books/Bad%20Slug/crewai/run', json={'scope': 'full_book'})
    assert resp.status_code == 400

    # The validator itself refuses traversal segments.
    with pytest.raises(ValueError):
        validate_subject_slug('../etc')

    # No job was created for any rejected request.
    with store._connect() as conn:
        cur = conn.cursor()
        cur.execute(store._sql('SELECT COUNT(*) AS n FROM jobs'))
        assert int(store._fetchall_dicts(cur)[0]['n']) == 0


# ---------------------------------------------------------------------------
# Owner gate negative
# ---------------------------------------------------------------------------
@api_test_meta('24.14', 'The real store API refuses an automated Owner gate accept unless explicit_owner_action is set.')
def test_owner_gate_cannot_be_auto_accepted(store):
    store.upsert_subject('economy')
    with pytest.raises(PermissionError):
        store.set_owner_gate('economy', 'step0_accept', 'ACCEPTED', accepted_by='automation')
    with pytest.raises(PermissionError):
        store.set_owner_gate('economy', 'step5_signoff', 'ACCEPTED', accepted_by='automation')

    accepted = store.set_owner_gate('economy', 'step0_accept', 'ACCEPTED',
                                    accepted_by='owner', explicit_owner_action=True)
    assert accepted['status'] == 'ACCEPTED'


# ---------------------------------------------------------------------------
# Vault session hardening (unit level)
# ---------------------------------------------------------------------------
@api_test_meta('24.15', 'Locking zeroes the key material and status exposes only masked previews.')
def test_lock_zeroes_keys_and_masks(vault_isolation, monkeypatch):
    monkeypatch.delenv('LEARNING_STUDIO_VAULT_AUTOLOCK_SECONDS', raising=False)
    vault_backend.seal(vault_isolation, 'correct-password', {'DEEPAI_API_KEY': 'dp-secret-value-9876'})
    session = vs.VaultSession(vault_isolation)
    assert session._autolock_seconds == 1800

    session.unlock(password='correct-password')
    assert session.is_unlocked() is True
    assert session.key_count == 1

    status = session.status()
    assert status['vault_unlocked'] is True
    assert 'dp-secret-value-9876' not in str(status)
    assert all('*' in masked for masked in status['key_names_masked'])

    session.lock()
    assert session._store == {}
    assert session.key_count == 0
    assert session.is_unlocked() is False


@api_test_meta('24.16', 'Auto-lock wipes keys after the inactivity window; a status read before expiry refreshes it.')
def test_autolock_after_inactivity(vault_isolation, monkeypatch):
    monkeypatch.setenv('LEARNING_STUDIO_VAULT_AUTOLOCK_SECONDS', '1')
    vault_backend.seal(vault_isolation, 'correct-password', {'KEY_A': 'value-a'})
    session = vs.VaultSession(vault_isolation)
    assert session._autolock_seconds == 1

    # Expiry path: no activity for > 1s locks the session.
    session.unlock(password='correct-password')
    assert session.is_unlocked() is True
    time.sleep(1.1)
    assert session.is_unlocked() is False
    assert session.key_count == 0

    # Refresh path: a status read at 0.6s moves the deadline, so at 1.2s it is still unlocked.
    session.unlock(password='correct-password')
    time.sleep(0.6)
    assert session.status()['vault_unlocked'] is True
    time.sleep(0.6)
    assert session.is_unlocked() is True
