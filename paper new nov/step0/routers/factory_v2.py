"""FastAPI ASGI Router for Spec-Kit 003 v2 Fast Endpoints, Control Plane & Live SSE Streams.

Serves non-blocking SSE streams (per-job + global discovery) with 15s : ping
keepalives and Last-Event-ID replay on FastAPI/Uvicorn, plus unified active_locks,
proactive suggestions (apply/dismiss), quarantine tickets, and external agent event ingestion.
"""

from __future__ import annotations

import asyncio
import json
from pathlib import Path
from typing import Any, AsyncIterator, Dict, Optional

from db_store import FactoryDBStore, validate_subject_slug


def format_sse_frame(event_name: str, data: Dict[str, Any], event_id: Optional[str] = None) -> str:
    lines = []
    if event_id:
        lines.append(f'id: {event_id}')
    lines.append(f'event: {event_name}')
    lines.append(f'data: {json.dumps(data, ensure_ascii=False)}')
    return '\n'.join(lines) + '\n\n'


async def stream_job_events_sse(
    store: FactoryDBStore,
    job_id: str,
    after_seq: int = 0,
    poll_interval_s: float = 0.25,
    heartbeat_s: float = 15.0,
) -> AsyncIterator[str]:
    """Yield SSE frames for a single job until terminal status (DONE/FAILED/CANCELLED/INTERRUPTED)."""
    last_seq = int(after_seq or 0)
    elapsed_since_ping = 0.0
    while True:
        events = store.list_job_events(job_id, after_seq=last_seq)
        for ev in events:
            last_seq = int(ev.get('seq') or last_seq)
            yield format_sse_frame('substep', ev, event_id=str(last_seq))
            elapsed_since_ping = 0.0

        job = store.get_job(job_id)
        if not job or job.get('status') in ('DONE', 'FAILED', 'CANCELLED', 'INTERRUPTED'):
            yield format_sse_frame('terminal', {'job_id': job_id, 'status': (job or {}).get('status', 'NOT_FOUND')})
            break

        await asyncio.sleep(poll_interval_s)
        elapsed_since_ping += poll_interval_s
        if elapsed_since_ping >= heartbeat_s:
            yield ': ping\n\n'
            elapsed_since_ping = 0.0


def build_fastapi_v2_router(repo_root: Path):
    """Build and return a FastAPI APIRouter wired to FactoryDBStore."""
    from fastapi import APIRouter, Body, Header, HTTPException, Query
    from fastapi.responses import StreamingResponse

    store = FactoryDBStore(repo_root=repo_root)
    store.recover_interrupted_jobs(stale_after_seconds=45)
    store.reap_expired_locks()

    router = APIRouter(prefix='/api/v2', tags=['factory-v2'])

    @router.get('/subjects')
    async def list_subjects(active_only: bool = True) -> Dict[str, Any]:
        items = store.list_subjects_fast(active_only=active_only)
        return {'ok': True, 'count': len(items), 'subjects': items}

    @router.get('/subjects/{slug}/steps/{step}/reports')
    async def get_step_reports(slug: str, step: str, expected_input_sha256: str = Query(default='')) -> Dict[str, Any]:
        try:
            clean_slug = validate_subject_slug(slug)
            return store.get_step_reports(clean_slug, step, expected_input_sha256=expected_input_sha256)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))

    # --- Proactive Suggestion Engine ---
    @router.get('/subjects/{slug}/suggestions')
    async def list_subject_suggestions(slug: str, step: Optional[str] = None, status: Optional[str] = None) -> Dict[str, Any]:
        try:
            clean_slug = validate_subject_slug(slug)
            items = store.list_suggestions(subject_slug=clean_slug, step=step, status=status)
            return {'ok': True, 'count': len(items), 'suggestions': items}
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))

    @router.post('/suggestions/{suggestion_id}/{action}')
    async def resolve_suggestion(suggestion_id: str, action: str) -> Dict[str, Any]:
        if action not in ('apply', 'dismiss'):
            raise HTTPException(status_code=400, detail='action must be apply or dismiss')
        try:
            updated = store.resolve_suggestion(suggestion_id, action)
            return {'ok': True, 'suggestion': updated}
        except KeyError as exc:
            raise HTTPException(status_code=404, detail=str(exc))
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))

    # --- Unified active_locks ---
    @router.get('/locks')
    async def list_locks(subject: Optional[str] = None) -> Dict[str, Any]:
        items = store.list_active_locks(subject_slug=subject)
        return {'ok': True, 'count': len(items), 'locks': items}

    @router.post('/locks/claim')
    async def claim_lock(payload: Dict[str, Any] = Body(...)) -> Dict[str, Any]:
        res = store.claim_lock(
            resource_id=str(payload.get('resource_id') or ''),
            owner_agent=str(payload.get('agent_name') or payload.get('owner_agent') or ''),
            ttl_seconds=int(payload.get('ttl_seconds') or 900),
            subject_slug=str(payload.get('subject') or ''),
            step=str(payload.get('step') or ''),
        )
        if not res.get('acquired'):
            raise HTTPException(status_code=409, detail=res)
        return {'ok': True, **res}

    @router.post('/locks/release')
    async def release_lock(payload: Dict[str, Any] = Body(...)) -> Dict[str, Any]:
        res = store.release_lock(
            resource_id=str(payload.get('resource_id') or ''),
            owner_agent=payload.get('agent_name') or payload.get('owner_agent'),
        )
        return {'ok': True, **res}

    # --- Quarantine Inbox ---
    @router.get('/subjects/{slug}/quarantine')
    async def list_quarantine(slug: str, status: Optional[str] = None) -> Dict[str, Any]:
        clean_slug = validate_subject_slug(slug)
        items = store.list_quarantine_tickets(subject_slug=clean_slug, status=status)
        return {'ok': True, 'count': len(items), 'tickets': items}

    # --- Live Job Events & SSE ---
    @router.post('/jobs/events')
    async def ingest_live_event(payload: Dict[str, Any] = Body(...)) -> Dict[str, Any]:
        job_id = str(payload.get('job_id') or '').strip()
        if not job_id:
            raise HTTPException(status_code=400, detail='job_id is required')
        if not store.get_job(job_id):
            store.create_job(
                job_type=f"{payload.get('mode', 'webapp')}:{payload.get('step', 'step0')}",
                subject_slug=str(payload.get('subject') or ''),
                step=str(payload.get('step') or ''),
                job_id=job_id,
                message=str(payload.get('message') or ''),
            )
        ev = store.emit_job_event(
            job_id=job_id,
            subject_slug=str(payload.get('subject') or ''),
            step=str(payload.get('step') or ''),
            substep=str(payload.get('substep') or ''),
            status=str(payload.get('status') or 'RUNNING'),
            progress_pct=int(payload.get('progress_pct') or 0),
            agent_name=str(payload.get('agent') or payload.get('agent_name') or ''),
            model=str(payload.get('model') or ''),
            current_item=str(payload.get('current_item') or ''),
            total_items=int(payload.get('total_items') or 0),
            detail=str(payload.get('message') or payload.get('detail') or ''),
        )
        return {'ok': True, 'event': ev}

    @router.post('/jobs/{job_id}/cancel')
    async def cancel_job(job_id: str) -> Dict[str, Any]:
        return {'ok': True, **store.cancel_job(job_id)}

    @router.get('/jobs/{job_id}/stream')
    async def job_stream(
        job_id: str,
        after_seq: int = Query(default=0),
        last_event_id: Optional[str] = Header(default=None, alias='Last-Event-ID'),
    ):
        seq_start = after_seq
        if last_event_id and str(last_event_id).isdigit():
            seq_start = max(seq_start, int(last_event_id))
        return StreamingResponse(
            stream_job_events_sse(store, job_id, after_seq=seq_start),
            media_type='text/event-stream',
            headers={'Cache-Control': 'no-cache', 'Connection': 'keep-alive', 'X-Accel-Buffering': 'no'},
        )

    @router.get('/events/stream')
    async def global_events_stream(limit: int = Query(default=30, ge=1, le=200)):
        async def _gen() -> AsyncIterator[str]:
            for ev in store.list_global_events(limit=limit):
                yield format_sse_frame('substep', ev, event_id=ev['event_id'])
            yield ': ping\n\n'

        return StreamingResponse(
            _gen(),
            media_type='text/event-stream',
            headers={'Cache-Control': 'no-cache', 'Connection': 'keep-alive', 'X-Accel-Buffering': 'no'},
        )

    return router
