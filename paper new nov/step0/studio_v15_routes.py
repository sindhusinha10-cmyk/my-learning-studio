"""Studio UI v2 routes: vault, registry, settings, notifications, traceability,
blueprints, prompt composer and the CrewAI runner.

Mounted from routers/factory_v2.py (prefix /api/v2). No demo data: every
response reads Migration 004 tables, the gate ledger, quarantine tickets or
Allure result files that actually exist on disk.

Manual Owner gates (step0_accept, step1_accept_toc, pilot_calibration,
step5_signoff) are never signed here. The CrewAI runner stops at a pending
gate and asks the Owner to decide.
"""

from __future__ import annotations

import json
import sys
import threading
import uuid
from pathlib import Path
from typing import Any, Dict, List, Optional

from db_store import FactoryDBStore, validate_subject_slug

_PROJECT = Path(__file__).resolve().parents[1]
_REPO = _PROJECT.parent
_RUNTIME = _PROJECT / 'runtime'
if str(_REPO) not in sys.path:
    sys.path.insert(0, str(_REPO))

try:
    from studio.security.vault_session import (
        VaultSession, VaultUnavailable, local_worker_available, read_internal_ai_enabled,
        write_internal_ai_enabled,
    )
except Exception as _vault_exc:  # pragma: no cover - vault stays unavailable, routes fail closed
    _VAULT_IMPORT_ERROR = _vault_exc
    VaultSession = None  # type: ignore

    class VaultUnavailable(RuntimeError):
        pass

    def local_worker_available() -> bool:
        return False

    def read_internal_ai_enabled() -> bool:
        return False

    def write_internal_ai_enabled(enabled: bool) -> bool:
        return bool(enabled)

ALLURE_RESULTS_DIR = _RUNTIME / 'testing' / 'allure-results'
OWNER_GATE_STEPS = {
    'step0_accept': 'step0',
    'step1_accept_toc': 'step1',
    'pilot_calibration': 'step2',
    'step5_signoff': 'step5',
}
OWNER_GATE_STEPS_BY_STEP = {step: gate for gate, step in OWNER_GATE_STEPS.items()}
SVG_FONT_FLOOR_PX = 12


def _json_dumps(obj: Any) -> str:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=2)


def _registry_for_store(store: FactoryDBStore) -> Dict[str, Any]:
    """Registry entries derived from what is really installed, then DB overrides.

    Skills are the repo's own studio/skills folders; MCP entries are the bundled
    MCP servers. Nothing is listed that does not exist on disk or in the DB.
    """
    entries: Dict[str, Dict[str, Any]] = {}
    skills_dir = _REPO / 'studio' / 'skills'
    if skills_dir.is_dir():
        for child in sorted(skills_dir.iterdir()):
            if child.is_dir():
                entries['skill:' + child.name] = {
                    'id': 'skill:' + child.name, 'kind': 'skill', 'name': child.name,
                    'description': 'Bundled skill', 'connection_status': 'available',
                    'internal_enabled': True, 'external_enabled': True, 'config': {},
                }
    for item in store.list_registry():
        entries[item['id']] = item
    return entries


def _owner_gate_pending(subject_slug: str) -> List[Dict[str, Any]]:
    """Owner gates that are locked or not yet accepted for this subject."""
    from subject_pipeline import SubjectPipeline
    pipe = SubjectPipeline(_RUNTIME)
    try:
        gate = pipe.ledger.subject_gate(subject_slug)
    except (KeyError, ValueError):
        return []
    pending: List[Dict[str, Any]] = []
    for step in gate.get('steps') or []:
        step_id = step.get('step')
        gate_name = {'step0': 'step0_accept', 'step1': 'step1_accept_toc',
                     'step2': 'pilot_calibration', 'step5': 'step5_signoff'}.get(step_id)
        if gate_name and step.get('locked') and not step.get('accepted'):
            pending.append({'gate': gate_name, 'step': step_id, 'label': step.get('label') or step_id})
    return pending


def _normalized_steps(subject: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Gate step views as a list. The DB returns a dict keyed by step; the
    file-backed pipeline returns a list of step views."""
    steps = subject.get('steps')
    if isinstance(steps, dict):
        return [dict({'step': key}, **(value if isinstance(value, dict) else {})) for key, value in steps.items()]
    if isinstance(steps, list):
        return [s for s in steps if isinstance(s, dict)]
    return []


def _subject_progress(store: FactoryDBStore, subject: Dict[str, Any]) -> Dict[str, Any]:
    """Progress and health from the gate ledger plus live DB state, never static."""
    steps = _normalized_steps(subject)
    passed = [s for s in steps if s.get('status') == 'PASSED']
    progress_pct = int(round(100.0 * len(passed) / len(steps))) if steps else 0
    quarantine = store.list_quarantine_tickets(subject_slug=subject.get('slug') or subject.get('subject_id'),
                                               status='OPEN')
    gates = subject.get('gates') or {}
    needs_owner = any(
        (gates.get(name) or {}).get('status') in (None, 'PENDING_M4_REVIEW')
        for name in OWNER_GATE_STEPS
    ) or any(s.get('locked') and not s.get('accepted') for s in steps)
    failed_steps = [s for s in steps if s.get('status') == 'FAILED']
    running = int(subject.get('running_count') or 0)
    if failed_steps or quarantine:
        health_state = 'error'
    elif needs_owner:
        health_state = 'owner'
    elif running:
        health_state = 'running'
    else:
        health_state = 'healthy'
    return {
        'progress_pct': progress_pct,
        'sources_count': int(subject.get('books_total') or 0),
        'quarantine_count': len(quarantine),
        'needs_owner': needs_owner,
        'health_state': health_state,
    }




def _sync_notifications(store: FactoryDBStore) -> None:
    """Rebuild sys_ notifications from real state: quarantine, Owner gates, failed Allure runs."""
    from subject_pipeline import SubjectPipeline
    store.clear_system_notifications()
    pipe = SubjectPipeline(_RUNTIME)
    for subject in pipe.registry.all():
        sid = subject['subject_id']
        for ticket in store.list_quarantine_tickets(subject_slug=sid, status='OPEN'):
            store.insert_notification({
                'id': 'sys_quar_' + str(ticket.get('ticket_id') or ''),
                'severity': 'error', 'subject_slug': sid, 'target_report_mode': 'pipeline',
                'title': 'Quarantine: ' + str(ticket.get('reason_code') or 'item'),
                'detail': str(ticket.get('detail') or ticket.get('file_path') or ''),
                'action_label': 'Open quarantine item',
                'created_at': ticket.get('created_at') or '',
            })
        for gate in _owner_gate_pending(sid):
            store.insert_notification({
                'id': 'sys_gate_' + sid + '_' + gate['gate'],
                'severity': 'owner', 'subject_slug': sid, 'target_step': gate['step'],
                'target_report_mode': 'pipeline',
                'title': 'Owner decision needed: ' + gate['label'],
                'detail': 'Manual Owner gate ' + gate['gate'] + ' is waiting for your decision.',
                'action_label': 'Review and decide',
            })
    for run in store.list_allure_runs():
        if int(run.get('failed') or 0) > 0:
            store.insert_notification({
                'id': 'sys_allure_' + str(run.get('run_id') or ''),
                'severity': 'error', 'subject_slug': str(run.get('subject_slug') or ''),
                'target_step': str(run.get('step_id') or ''), 'target_report_mode': 'allure',
                'target_story_id': str(run.get('story_id') or ''),
                'title': 'Allure: ' + str(run.get('failed')) + ' failed test(s)',
                'detail': str(run.get('allure_report_path') or ''),
                'action_label': 'Open Allure report',
                'created_at': str(run.get('created_at') or ''),
            })


def _compose_prompt(store: FactoryDBStore, subject_slug: str, scope: str) -> Dict[str, Any]:
    """Build the prompt text for scope step1 | blueprint | full_book from real artifacts."""
    from subject_pipeline import SubjectPipeline
    pipe = SubjectPipeline(_RUNTIME)
    subject = pipe.registry.get(subject_slug) or {'subject_id': subject_slug, 'label': subject_slug}
    settings = store.list_studio_settings()['settings']
    lines: List[str] = [
        'You are the editorial AI inside the Learning Studio book factory.',
        'Publisher: ' + str(settings.get('publisher_name') or ''),
        'Subject: ' + str(subject.get('label') or subject_slug) + ' (' + subject_slug + ')',
        'Scope: ' + scope,
        '',
    ]
    if scope == 'step1':
        lines.append('Task: read the consolidated TOC and tighten it into teachable chapters.')
        story = _RUNTIME / 'step1' / subject_slug / 'story.json'
        if story.is_file():
            lines.append('Story file: ' + str(story))
    elif scope == 'blueprint':
        lines.append('Task: for the given step, propose the Image, SVG and Writing blueprints.')
        lines.append('Every SVG text label must be at least 12px (9pt).')
    else:
        lines.append('Task: run the whole book pipeline end to end, stopping at every manual Owner gate.')
    lines.extend([
        '',
        'Rules:',
        '- Use ASCII hyphens only. Never use U+2013 or U+2014.',
        '- Never sign a manual Owner gate (step0_accept, step1_accept_toc, pilot_calibration, step5_signoff).',
        '- Report what you planned versus what you delivered.',
    ])
    text = '\n'.join(lines)
    return {'ok': True, 'subject': subject_slug, 'scope': scope, 'prompt': text,
            'char_count': len(text), 'estimated_tokens': max(1, len(text) // 4)}


def _job_cancelled(store: FactoryDBStore, job_id: str) -> bool:
    job = store.get_job(job_id)
    return bool(job and job.get('status') == 'CANCELLED')


def _crew_unit_prompt(subject_slug: str, step: Dict[str, Any], scope: str) -> str:
    return '\n'.join([
        'You are the CrewAI worker inside the Learning Studio book factory.',
        'Subject: ' + subject_slug,
        'Step: ' + str(step.get('step') or '') + ' (' + str(step.get('label') or '') + ')',
        'Status: ' + str(step.get('status') or ''),
        'Scope: ' + scope,
        'Describe the next concrete action for this step and what you would deliver.',
        'Use ASCII hyphens only. Never sign a manual Owner gate.',
    ])


def _run_crew_job(store: FactoryDBStore, job_id: str, subject_slug: str, scope: str) -> None:
    """Background CrewAI worker. Events stream to <LiveAgentDock /> over SSE.

    Pauses (and releases the job lock) at any manual Owner gate that is not
    accepted. Records one ai_trace_logs row per step so the Reports hub can show
    What AI Thought versus What AI Did.
    """
    from free_model_router import route_free_completion
    from subject_pipeline import SubjectPipeline

    try:
        pipe = SubjectPipeline(_RUNTIME)
        steps = list((pipe.ledger.subject_gate(subject_slug) or {}).get('steps') or [])
        total = max(1, len(steps))
        store.emit_job_event(job_id, subject_slug, '', 'crewai_start', status='RUNNING',
                             progress_pct=1, agent_name='CrewAI',
                             detail='Crew started for scope ' + scope)
        for index, step in enumerate(steps, start=1):
            if _job_cancelled(store, job_id):
                store.emit_job_event(job_id, subject_slug, str(step.get('step') or ''), 'cancelled',
                                     status='CANCELLED', progress_pct=min(99, int(100 * index / total)),
                                     agent_name='CrewAI', detail='Cancelled by Owner')
                return
            step_id = str(step.get('step') or '')
            if step.get('locked') and not step.get('accepted'):
                gate_name = OWNER_GATE_STEPS_BY_STEP.get(step_id, step_id + '_gate')
                store.insert_notification({
                    'severity': 'owner', 'subject_slug': subject_slug, 'target_step': step_id,
                    'target_report_mode': 'pipeline',
                    'title': 'Crew paused at Owner gate: ' + str(step.get('label') or step_id),
                    'detail': 'Manual Owner gate ' + gate_name + ' must be decided before the crew can continue.',
                    'action_label': 'Review and decide',
                })
                store.emit_job_event(job_id, subject_slug, step_id, 'owner_gate_pause',
                                     status='GATE_FAIL', progress_pct=min(99, int(100 * index / total)),
                                     agent_name='CrewAI',
                                     detail='Paused at manual Owner gate ' + gate_name + '. The Owner must decide.')
                return
            result = route_free_completion(_crew_unit_prompt(subject_slug, step, scope),
                                           system='You are a careful editorial worker.')
            if str(result.get('status') or '') != 'ok':
                store.emit_job_event(job_id, subject_slug, step_id, 'model_unavailable',
                                     status='FAILED', progress_pct=min(99, int(100 * index / total)),
                                     agent_name='CrewAI',
                                     detail=str(result.get('reason') or 'No free model available.'))
                return
            text = str(result.get('text') or '')
            store.append_ai_trace({
                'subject_slug': subject_slug, 'step_id': step_id,
                'ai_thought_before': 'Step ' + step_id + ' ' + str(step.get('status') or ''),
                'ai_did_summary': text[:600],
            })
            store.emit_job_event(job_id, subject_slug, step_id, 'crew_unit', status='RUNNING',
                                 progress_pct=min(99, int(100 * index / total)),
                                 agent_name='CrewAI', model=str(result.get('model_used') or ''),
                                 detail=text[:400] or 'Unit complete.')
        store.emit_job_event(job_id, subject_slug, '', 'crew_done', status='DONE',
                             progress_pct=100, agent_name='CrewAI', detail='Crew finished.')
    except Exception as exc:  # never leave the job RUNNING on an unexpected error
        try:
            store.emit_job_event(job_id, subject_slug, '', 'crew_error', status='FAILED',
                                 progress_pct=0, agent_name='CrewAI',
                                 detail='Crew error: ' + str(exc)[:400])
        except Exception:
            pass


def register_studio_v15_routes(router, store: FactoryDBStore) -> None:
    """Attach the Studio UI v2 endpoints to the v2 router."""
    from fastapi import Body, HTTPException, Query

    # --- Traceability: Feature -> User Story -> AC -> Thought / Did / Allure ---
    @router.get('/subjects/{slug}/reports/traceability')
    async def get_traceability(slug: str) -> Dict[str, Any]:
        try:
            clean_slug = validate_subject_slug(slug)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))
        report = store.traceability_report(clean_slug)
        return {'ok': True, **report}

    @router.post('/subjects/{slug}/stories')
    async def upsert_story(slug: str, payload: Dict[str, Any] = Body(...)) -> Dict[str, Any]:
        try:
            clean_slug = validate_subject_slug(slug)
            payload = dict(payload, subject_slug=clean_slug)
            return {'ok': True, 'story': store.upsert_user_story(payload)}
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))

    # --- Blueprints: Image, SVG (>= 12px / 9pt floor), Writing + thought vs delivered ---
    @router.get('/subjects/{slug}/steps/{step}/blueprints')
    async def get_blueprints(slug: str, step: str) -> Dict[str, Any]:
        try:
            clean_slug = validate_subject_slug(slug)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))
        row = store.get_blueprint(clean_slug, step) or {}
        svg = str(row.get('svg_blueprint') or '')
        return {
            'ok': True,
            'subject': clean_slug,
            'step': step,
            'image_blueprint': row.get('image_blueprint') or '',
            'svg_blueprint': svg,
            'writing_blueprint': row.get('writing_blueprint') or '',
            'ai_thought': row.get('ai_thought') or '',
            'ai_delivered': row.get('ai_delivered') or '',
            'svg_font_floor_px': SVG_FONT_FLOOR_PX,
            'svg_font_floor_violated': _svg_below_floor(svg),
            'updated_at': row.get('updated_at') or '',
        }

    @router.put('/subjects/{slug}/steps/{step}/blueprints')
    async def put_blueprints(slug: str, step: str, payload: Dict[str, Any] = Body(...)) -> Dict[str, Any]:
        try:
            clean_slug = validate_subject_slug(slug)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))
        svg = str(payload.get('svg_blueprint') or '')
        if _svg_below_floor(svg):
            raise HTTPException(status_code=400,
                                detail='SVG text must be at least 12px (9pt) so it stays legible in print.')
        row = store.upsert_blueprint(clean_slug, step, payload)
        return {'ok': True, 'blueprint': row}

    # --- Allure import from real result files ---
    @router.post('/allure/import')
    async def import_allure(payload: Dict[str, Any] = Body(default={})) -> Dict[str, Any]:
        results_dir = str(payload.get('results_dir') or ALLURE_RESULTS_DIR)
        try:
            summary = store.import_allure_results(
                results_dir,
                subject_slug=str(payload.get('subject_slug') or ''),
                story_id=str(payload.get('story_id') or ''),
                step_id=str(payload.get('step_id') or ''),
            )
            return {'ok': True, **summary}
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))

    @router.get('/allure/runs')
    async def list_allure(subject: Optional[str] = None, step: Optional[str] = None) -> Dict[str, Any]:
        runs = store.list_allure_runs(subject_slug=subject or '', step_id=step or '')
        return {'ok': True, 'count': len(runs), 'runs': runs}


def _svg_below_floor(svg: str) -> bool:
    """True when any font-size in the SVG declares less than 12px (or < 9pt)."""
    import re
    text = str(svg or '')
    for match in re.finditer(r'font-size\s*[:=]\s*["\']?([0-9.]+)\s*(px|pt)?', text, re.IGNORECASE):
        value = float(match.group(1))
        unit = (match.group(2) or 'px').lower()
        px = value * (4.0 / 3.0) if unit == 'pt' else value
        if px < SVG_FONT_FLOOR_PX - 0.01:
            return True
    return False


def register_vault_routes(router, store: FactoryDBStore) -> None:
    from fastapi import Body, HTTPException

    def _session():
        if VaultSession is None:
            raise HTTPException(status_code=503, detail='Vault module is not available in this install.')
        return VaultSession.get_instance()

    @router.get('/vault/status')
    async def vault_status() -> Dict[str, Any]:
        try:
            return _session().status()
        except VaultUnavailable as exc:
            raise HTTPException(status_code=503, detail=str(exc))

    @router.post('/vault/unlock')
    async def vault_unlock(payload: Dict[str, Any] = Body(default={})) -> Dict[str, Any]:
        try:
            from studio.security.vault_session import VaultError as SessionVaultError, VaultRateLimitedError
            return _session().unlock(
                password=str(payload.get('password') or ''),
                slot_answer=str(payload.get('slot_answer') or ''),
                slot_id=str(payload.get('slot_id') or ''),
            )
        except VaultUnavailable as exc:
            raise HTTPException(status_code=503, detail=str(exc))
        except VaultRateLimitedError as exc:
            raise HTTPException(status_code=429, detail=str(exc),
                                headers={'Retry-After': str(_session().retry_after_seconds())})
        except SessionVaultError as exc:
            raise HTTPException(status_code=401, detail=str(exc))

    @router.post('/vault/lock')
    async def vault_lock() -> Dict[str, Any]:
        try:
            return _session().lock()
        except VaultUnavailable as exc:
            raise HTTPException(status_code=503, detail=str(exc))

    @router.post('/vault/toggle-ai')
    async def vault_toggle_ai(payload: Dict[str, Any] = Body(default={})) -> Dict[str, Any]:
        enabled = bool(payload.get('enabled'))
        if enabled and not _session().is_unlocked() and not local_worker_available():
            raise HTTPException(status_code=400,
                                detail='Unlock the vault or start a Local Worker before enabling Internal AI.')
        write_internal_ai_enabled(enabled)
        return {'ok': True, 'internal_ai_enabled': enabled,
                'local_worker_available': local_worker_available()}

    # --- Skills / MCP registry: separate internal (CrewAI) and external switches ---
    @router.get('/registry/skills-mcp')
    async def list_registry(kind: Optional[str] = None) -> Dict[str, Any]:
        items = sorted(_registry_for_store(store).values(), key=lambda r: (r.get('kind'), r.get('name')))
        if kind:
            items = [r for r in items if r.get('kind') == kind]
        return {'ok': True, 'count': len(items), 'entries': items}

    @router.put('/registry/skills-mcp')
    async def put_registry(payload: Dict[str, Any] = Body(...)) -> Dict[str, Any]:
        entry_id = str(payload.get('id') or '')
        updates = {k: payload.get(k) for k in ('internal_enabled', 'external_enabled', 'connection_status',
                                              'description', 'config') if k in payload}
        try:
            if entry_id and updates:
                return {'ok': True, 'entry': store.update_registry_entry(entry_id, updates)}
            return {'ok': True, 'entry': store.upsert_registry_entry(payload)}
        except KeyError as exc:
            raise HTTPException(status_code=404, detail=str(exc))
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))

    # --- Studio settings: publisher imprint, logo, model route, guardrails ---
    @router.get('/settings')
    async def get_settings() -> Dict[str, Any]:
        data = store.list_studio_settings()
        return {'ok': True, 'settings': data['settings'], 'updated_at': data['updated_at'],
                'vault': _safe_vault_status()}

    @router.put('/settings')
    async def put_settings(payload: Dict[str, Any] = Body(...)) -> Dict[str, Any]:
        values = payload.get('settings') if isinstance(payload.get('settings'), dict) else payload
        allowed = set(store.list_studio_settings()['settings'].keys()) | set(DEFAULT_STUDIO_KEYS)
        clean = {k: v for k, v in (values or {}).items() if k in allowed}
        if not clean:
            raise HTTPException(status_code=400, detail='No known setting keys in the payload.')
        return {'ok': True, **store.put_studio_settings(clean)}

    @router.post('/settings/logo')
    async def post_logo(payload: Dict[str, Any] = Body(...)) -> Dict[str, Any]:
        svg = str(payload.get('svg') or '')
        if not svg.strip().lower().startswith('<svg') or '</svg>' not in svg.lower():
            raise HTTPException(status_code=400, detail='Payload must contain a complete inline SVG document.')
        logo_dir = _RUNTIME / 'studio'
        logo_dir.mkdir(parents=True, exist_ok=True)
        logo_path = logo_dir / 'brand_logo.svg'
        logo_path.write_text(svg, encoding='utf-8')
        store.put_studio_settings({'logo_svg_path': str(logo_path)})
        return {'ok': True, 'logo_svg_path': str(logo_path)}

    # --- Notifications: synthesized from quarantine, Owner gates, failed Allure runs ---
    @router.get('/notifications')
    async def list_notifications(unread_only: bool = False, limit: int = 100) -> Dict[str, Any]:
        _sync_notifications(store)
        items = store.list_notifications(unread_only=unread_only, limit=limit)
        return {'ok': True, 'count': len(items),
                'unread_count': sum(1 for i in items if not i.get('is_read')), 'notifications': items}

    @router.post('/notifications/{notification_id}/read')
    async def read_notification(notification_id: str, payload: Dict[str, Any] = Body(default={})) -> Dict[str, Any]:
        try:
            return {'ok': True, 'notification': store.mark_notification_read(
                notification_id, bool(payload.get('is_read', True)))}
        except KeyError as exc:
            raise HTTPException(status_code=404, detail=str(exc))


DEFAULT_STUDIO_KEYS = frozenset({
    'publisher_name', 'logo_svg_path', 'ai_disclosure_footer', 'model_route',
    'capture_ai_thinking', 'svg_font_floor', 'zero_dash_rule', 'teaching_standard_strict',
    'drive_sync_dry_run',
})


def _safe_vault_status() -> Dict[str, Any]:
    if VaultSession is None:
        return {'vault_unlocked': False, 'internal_ai_enabled': read_internal_ai_enabled()}
    try:
        status = VaultSession.get_instance().status()
        return {k: status.get(k) for k in ('vault_unlocked', 'vault_exists', 'configured',
                                          'key_names_masked', 'internal_ai_enabled')}
    except VaultUnavailable:
        return {'vault_unlocked': False, 'internal_ai_enabled': read_internal_ai_enabled()}


def register_prompt_routes(router, store: FactoryDBStore) -> None:
    from fastapi import Body, HTTPException

    SCOPES = ('step1', 'blueprint', 'full_book')

    @router.post('/books/{slug}/prompt')
    async def compose_book_prompt(slug: str, payload: Dict[str, Any] = Body(default={})) -> Dict[str, Any]:
        try:
            clean_slug = validate_subject_slug(slug)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))
        scope = str(payload.get('scope') or 'full_book')
        if scope not in SCOPES:
            raise HTTPException(status_code=400, detail='scope must be step1, blueprint or full_book')
        return _compose_prompt(store, clean_slug, scope)

    @router.post('/books/{slug}/crewai/run', status_code=202)
    async def run_crewai(slug: str, payload: Dict[str, Any] = Body(default={})) -> Dict[str, Any]:
        try:
            clean_slug = validate_subject_slug(slug)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))
        scope = str(payload.get('scope') or 'full_book')
        if scope not in SCOPES:
            raise HTTPException(status_code=400, detail='scope must be step1, blueprint or full_book')

        provider = str(payload.get('provider') or 'cloud')
        allowed_providers = ('cloud', 'openrouter', 'freellmapi', 'local')
        if provider not in allowed_providers:
            raise HTTPException(status_code=400, detail=f'provider must be one of {allowed_providers}')

        if not read_internal_ai_enabled():
            raise HTTPException(status_code=423,
                                detail='Internal AI is off. Enable it in the AI and Vault settings.')

        # If provider is not local, we must have cloud keys (vault unlocked) or a Local Worker
        if provider != 'local':
            session = VaultSession.get_instance() if VaultSession is not None else None
            unlocked = session.is_unlocked() if session is not None else False
            if not unlocked and not local_worker_available():
                raise HTTPException(
                    status_code=403,
                    detail='VAULT_LOCKED: Cloud keys are locked. Unlock the vault or start a Local Worker.'
                )

        pending = _owner_gate_pending(clean_slug)
        job = store.create_job(clean_slug, 'crewai_run', step=str(payload.get('step') or ''),
                               message='CrewAI run (' + scope + ') via ' + provider)
        job_id = job['job_id']
        worker = threading.Thread(target=_run_crew_job, args=(store, job_id, clean_slug, scope),
                                  name='crewai-' + job_id, daemon=True)
        worker.start()
        return {'ok': True, 'job_id': job_id, 'status': 'accepted', 'scope': scope,
                'provider': provider,
                'pending_owner_gates': pending,
                'stream': '/api/v2/jobs/' + job_id + '/stream'}
