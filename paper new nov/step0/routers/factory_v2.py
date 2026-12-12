"""FastAPI ASGI Router for Spec-Kit 003 v2 Fast Endpoints, Control Plane & Live SSE Streams.

Serves non-blocking SSE streams (per-job + global discovery) with 15s : ping
keepalives and Last-Event-ID replay on FastAPI/Uvicorn, plus unified active_locks,
proactive suggestions (apply/dismiss), quarantine tickets, and external agent event ingestion.

Wave 2-3 additions:
- GET  /api/v2/health
- GET  /api/v2/jobs/{job_id}
- GET  /api/v2/jobs/{job_id}/events
- GET  /api/v2/books/{slug}/export-story-seed
- POST /api/v2/books/{slug}/errata
"""

from __future__ import annotations

import asyncio
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, AsyncIterator, Dict, List, Optional

from db_store import FactoryDBStore, validate_subject_slug

# commercial_release lives in step4; put it on sys.path so the router imports
# cleanly regardless of the caller's working directory.
_STEP4_DIR = Path(__file__).resolve().parents[2] / 'step4'
if str(_STEP4_DIR) not in sys.path:
    sys.path.insert(0, str(_STEP4_DIR))
from commercial_release import (  # noqa: E402
    ALLOWED_AUDIO_MODES,
    DEFAULT_AUDIO_MODE,
    apply_errata_patch,
    evaluate_media_gates,
    export_story_seed,
    validate_commercial_media_license,
)


def format_sse_frame(event_name: str, data: Dict[str, Any], event_id: Optional[str] = None) -> str:
    lines = []
    if event_id:
        lines.append(f'id: {event_id}')
    lines.append(f'event: {event_name}')
    lines.append(f'data: {json.dumps(data, ensure_ascii=False)}')
    return '\n'.join(lines) + '\n\n'


def _utc_now() -> str:
    """UTC now in ISO format matching traceability_mixin._utc_now()."""
    return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def import_allure_summary_file(store: FactoryDBStore, storage_dir: Optional[Path] = None) -> Dict[str, Any]:
    """Import Allure summary JSON into FactoryDBStore.

    Args:
        store: FactoryDBStore instance
        storage_dir: Optional override for the testing directory (for tests)

    Returns:
        Dict with ok, imported, run_id, passed, failed, skipped, cases
    """
    try:
        # Resolve the summary file path
        if storage_dir is None:
            summary_path = Path(store.repo_root) / 'paper new nov' / 'testing' / 'allure_summary.json'
        else:
            summary_path = storage_dir / 'allure_summary.json'

        if not summary_path.is_file():
            return {'ok': False, 'imported': False, 'reason': 'summary not found'}

        # Read file bytes for stable run_id
        file_bytes = summary_path.read_bytes()
        run_id = 'allure_summary_' + hashlib.sha256(file_bytes).hexdigest()[:12]

        # Parse the summary
        summary = json.loads(file_bytes.decode('utf-8'))
        totals = summary.get('totals', {})
        tests = summary.get('tests', [])

        passed = int(totals.get('passed', 0))
        failed = int(totals.get('failed', 0)) + int(totals.get('broken', 0))
        skipped = int(totals.get('skipped', 0))

        # Delete previous cases for this run_id (idempotency)
        with store._connect() as conn:
            conn.execute(store._sql('DELETE FROM allure_test_cases WHERE run_id = ?'), (run_id,))

        # Build cases
        cases: List[Dict[str, Any]] = []
        for idx, test in enumerate(tests):
            status = str(test.get('status') or 'unknown')
            raw_status = str(test.get('raw_status') or status)
            source = test.get('source') or str(idx)
            case_id = run_id + '::' + source
            failure_detail = '' if status == 'passed' else raw_status

            cases.append({
                'case_id': case_id,
                'linked_ac_id': '',
                'name': test.get('full_name') or test.get('title') or source,
                'status': status,
                'duration_ms': 0,
                'ai_thought_test_design': '',
                'failure_detail': failure_detail,
            })

        # Store the run
        now = _utc_now()
        store._store_allure_run(
            run_id=run_id,
            subject_slug='',
            story_id='',
            step_id='',
            folder=summary_path.parent,
            passed=passed,
            failed=failed,
            skipped=skipped,
            duration=0,
            now=now,
            cases=cases,
        )

        return {
            'ok': True,
            'imported': True,
            'run_id': run_id,
            'passed': passed,
            'failed': failed,
            'skipped': skipped,
            'cases': len(cases),
        }
    except Exception as exc:
        return {'ok': False, 'imported': False, 'reason': str(exc)}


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


# ---------------------------------------------------------------------------
# Book state adapter: db_store rows + recorded filesystem paths only
# ---------------------------------------------------------------------------

def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open('rb') as handle:
        for chunk in iter(lambda: handle.read(65536), b''):
            digest.update(chunk)
    return digest.hexdigest()


def _load_metadata(raw: Any) -> Dict[str, Any]:
    if isinstance(raw, dict):
        return raw
    if not raw:
        return {}
    try:
        parsed = json.loads(raw)
        return parsed if isinstance(parsed, dict) else {}
    except Exception:
        return {}


def _list_books(store: FactoryDBStore, slug: str) -> list:
    with store._connect() as conn:
        cur = conn.cursor()
        cur.execute(store._sql('SELECT * FROM books WHERE subject_slug = ? ORDER BY book_id'), (slug,))
        return store._fetchall_dicts(cur)


def _list_media_assets(store: FactoryDBStore, slug: str) -> list:
    with store._connect() as conn:
        cur = conn.cursor()
        cur.execute(store._sql('SELECT * FROM media_assets WHERE subject_slug = ? ORDER BY asset_id'), (slug,))
        return store._fetchall_dicts(cur)


def build_book_state_from_db(store: FactoryDBStore, slug: str) -> Dict[str, Any]:
    """Assemble the minimal book_state used by export_story_seed / apply_errata_patch.

    Sourced fields:
    - books table  -> book_id, title, md_path, sha256 through _list_books
    - chapter_checkpoints -> chapter_id, human_locked, approval_state, status, blocks, beats...
    No path is invented: md_path values come from the books row (already repo-relative
    POSIX) and per-chapter paths come only from checkpoint metadata when recorded.
    """
    books = _list_books(store, slug)
    primary = None
    for book in books:
        if str(book.get('status') or '').upper() == 'READY':
            primary = book
            break
    if primary is None and books:
        primary = books[0]

    checkpoints = store.list_chapter_checkpoints(slug)
    chapters = []
    for cp in checkpoints:
        chapter_id = str(cp.get('chapter_id') or '')
        if not chapter_id:
            continue
        metadata = _load_metadata(cp.get('metadata'))
        chapter = {
            'chapter_id': chapter_id,
            'id': chapter_id,
            'title': str(metadata.get('title') or chapter_id.replace('_', ' ').replace('-', ' ').title()),
            'approval_state': cp.get('approval_state') or 'PENDING',
            'human_locked': bool(cp.get('human_locked')),
            'status': cp.get('status') or 'PENDING',
            'step': cp.get('step') or '',
            'output_sha256': cp.get('output_sha256') or '',
            'blocks': list(metadata.get('blocks') or []),
            'documentary_beats': list(metadata.get('documentary_beats') or []),
            'verified_claims': list(metadata.get('verified_claims') or []),
            'timelines': list(metadata.get('timelines') or []),
            'svg_specs': list(metadata.get('svg_specs') or []),
        }
        if metadata.get('md_path'):
            chapter['md_path'] = str(metadata['md_path'])
        chapters.append(chapter)

    return {
        'book_id': str((primary or {}).get('book_id') or ''),
        'subject': slug,
        'title': str((primary or {}).get('title') or ''),
        'md_path': str((primary or {}).get('md_path') or ''),
        'source_sha256': str((primary or {}).get('sha256') or ''),
        'edition_version': 'v1.0',
        'chapters': chapters,
    }


def check_license_gate(store: FactoryDBStore, slug: str) -> Dict[str, Any]:
    """CRIT-COMM-LIC evidence for every media asset of the subject.

    license_verified is only true when there is at least one asset and every
    asset passes the commercial license gate. A subject with no registered
    media assets has no evidence, so the gate reports false with a reason
    instead of claiming a pass.
    """
    assets = _list_media_assets(store, slug)
    if not assets:
        return {'passed': False, 'reason': 'no_media_assets_registered'}
    reasons = []
    for asset in assets:
        lic = validate_commercial_media_license(asset)
        if not lic['passed']:
            reasons.extend(lic['reasons'])
    return {
        'passed': not reasons,
        'reason': '; '.join(reasons) if reasons else 'all_assets_license_verified',
        'asset_count': len(assets),
    }


def _story_seed_envelope(
    store: FactoryDBStore,
    book_state: Dict[str, Any],
    license_result: Dict[str, Any],
    audio_mode: str = DEFAULT_AUDIO_MODE,
) -> Dict[str, Any]:
    """Build the CONTRACT-v2 story_seed.v1 envelope, reusing export_story_seed.

    The step4 exporter produces the beats/claims/timelines/svg payload; this
    wrapper adds the contract envelope fields (schema, subject, generated_at,
    license_verified, read_only, audio_mode) and a per-chapter list carrying
    POSIX md_path and sha256. read_only stays nested inside the story payload
    as well.
    """
    from db_store import utc_now

    exported = export_story_seed(book_state, audio_mode=audio_mode)
    exported.pop('schema_version', None)
    exported.pop('sha256', None)

    chapters = []
    for ch in book_state.get('chapters') or []:
        chapter_id = str(ch.get('chapter_id') or ch.get('id') or '')
        md_path = str(ch.get('md_path') or book_state.get('md_path') or '').replace('\\', '/')
        digest = ''
        if md_path:
            candidate = (store.repo_root / md_path)
            if candidate.is_file():
                digest = _sha256_file(candidate)
        if not digest:
            digest = str(ch.get('output_sha256') or book_state.get('source_sha256') or '')
        chapters.append({
            'chapter_id': chapter_id,
            'title': str(ch.get('title') or chapter_id),
            'md_path': md_path,
            'sha256': digest,
        })

    envelope: Dict[str, Any] = {
        'schema': 'story_seed.v1',
        'subject': str(book_state.get('subject') or ''),
        'generated_at': utc_now(),
        'read_only': True,
        'audio_mode': audio_mode,
        'license_verified': bool(license_result.get('passed')),
        'chapters': chapters,
    }
    if not license_result.get('passed'):
        envelope['license_reason'] = str(license_result.get('reason') or 'license gate failed')
    # Keep the richer read-only export payload available without renaming
    # anything the step4 exporter owns.
    envelope['story'] = exported
    return envelope


def _pipeline_subjects(runtime: Path, active_only: bool = True) -> list:
    """Subjects from the file-backed pipeline registry in the same shape as
    store.list_subjects_fast, so /api/v2/subjects serves real books when the
    DB subjects table is empty."""
    try:
        from subject_pipeline import SubjectPipeline
    except Exception:
        return []
    try:
        pipe = SubjectPipeline(runtime)
        built = pipe.build(pipe.annotate_books([]))
    except Exception:
        return []
    out = []
    for sid, entry in built.items():
        if active_only and not entry.get('books_total'):
            continue
        steps = entry.get('steps') or []
        out.append({
            'subject_id': sid,
            'slug': sid,
            'label': entry.get('label') or sid,
            'description': entry.get('description') or '',
            'domain_profile': 'general',
            'is_active': True,
            'books_total': int(entry.get('books_total') or 0),
            'books_ready': int(entry.get('books_with_md') or 0),
            'books_with_md': int(entry.get('books_with_md') or 0),
            'running_count': int(entry.get('running_count') or 0),
            'queued_count': int(entry.get('queued_count') or 0),
            'error_count': int(entry.get('error_count') or 0),
            'encrypted_count': int(entry.get('encrypted_count') or 0),
            'gates': {},
            'gate': entry.get('gate') or {},
            'steps': steps,
        })
    return out


def build_fastapi_v2_router(repo_root: Path, store: Optional[FactoryDBStore] = None):
    """Build and return a FastAPI APIRouter wired to FactoryDBStore.

    `store` is an optional injection point for tests; production callers keep
    the original single-argument call and the default store is created here.
    """
    from fastapi import APIRouter, Body, Header, HTTPException, Query
    from fastapi.responses import StreamingResponse

    if store is None:
        store = FactoryDBStore(repo_root=repo_root)
        store.recover_interrupted_jobs(stale_after_seconds=45)
        store.reap_expired_locks()

    router = APIRouter(prefix='/api/v2', tags=['factory-v2'])

    # --- Health ---
    @router.get('/health')
    async def health_check() -> Dict[str, Any]:
        return {'ok': True, 'service': 'factory-v2', 'status': 'healthy'}

    # --- Jobs ---
    @router.get('/jobs/{job_id}')
    async def get_job(job_id: str) -> Dict[str, Any]:
        job = store.get_job(job_id)
        if not job:
            raise HTTPException(status_code=404, detail=f'Job not found: {job_id}')
        return {'ok': True, 'job': job}

    @router.get('/jobs/{job_id}/events')
    async def get_job_events(job_id: str, after_seq: int = Query(default=0, ge=0)) -> Dict[str, Any]:
        job = store.get_job(job_id)
        if not job:
            raise HTTPException(status_code=404, detail=f'Job not found: {job_id}')
        events = store.list_job_events(job_id, after_seq=after_seq)
        return {'ok': True, 'job_id': job_id, 'count': len(events), 'events': events}

    @router.post('/jobs/{job_id}/cancel')
    async def cancel_job(job_id: str) -> Dict[str, Any]:
        return {'ok': True, **store.cancel_job(job_id)}

    # --- Subjects & Step Reports ---
    @router.get('/subjects')
    async def list_subjects(active_only: bool = True) -> Dict[str, Any]:
        items = store.list_subjects_fast(active_only=active_only)
        if not items:
            # Production registry lives on disk: fall back to the file-backed
            # pipeline so the Studio shows real books, never an empty demo list.
            items = _pipeline_subjects(Path(repo_root) / 'runtime', active_only=active_only)
        from studio_v15_routes import _subject_progress
        for item in items:
            item.update(_subject_progress(store, item))
        return {'ok': True, 'count': len(items), 'subjects': items}

    @router.get('/subjects/{slug}/steps/{step}/reports')
    async def get_step_reports(slug: str, step: str, expected_input_sha256: str = Query(default='')) -> Dict[str, Any]:
        try:
            clean_slug = validate_subject_slug(slug)
            return store.get_step_reports(clean_slug, step, expected_input_sha256=expected_input_sha256)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))

    @router.get('/subjects/{slug}/step1/evidence')
    async def get_step1_evidence(slug: str) -> Dict[str, Any]:
        """Read-only Step 1 evidence: TOC tree, book-passage linkage, coverage, CA tagging.

        Built from the subject's own artifacts under runtime/step1/<slug>/ plus the
        syllabus and CA-tagging blueprints. A missing artifact is reported as
        missing, never filled with placeholder rows.
        """
        from subject_reports import SUBJECT_LABELS
        try:
            clean_slug = validate_subject_slug(slug)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))
        root = Path(repo_root)
        project = root / 'paper new nov'
        step1_dir = project / 'runtime' / 'step1' / clean_slug

        # 404 only for a subject nothing knows about. A registered (or statically
        # labelled) subject with no artifacts yet still gets a 200 partial body,
        # so the workspace can render an empty state instead of an error.
        registered = {str(item.get('slug')) for item in store.list_subjects_fast(active_only=False)}
        known_subject = (
            step1_dir.is_dir()
            or (root / 'work' / 'subjects' / clean_slug).is_dir()
            or (project / 'work' / 'subjects' / clean_slug).is_dir()
            or clean_slug in registered
            or clean_slug in SUBJECT_LABELS
        )
        if not known_subject:
            raise HTTPException(status_code=404, detail=f'Unknown subject: {clean_slug}')

        def _read(path: Path) -> Any:
            try:
                return json.loads(path.read_text(encoding='utf-8'))
            except (OSError, ValueError):
                return None

        toc = _read(step1_dir / 'toc.json') or {}
        skeleton = _read(step1_dir / 'skeleton.json') or {}
        coverage = _read(step1_dir / 'coverage.json') or {}
        validation = _read(step1_dir / 'validation.json') or {}
        testing = _read(step1_dir / 'latest_step1_testing.json') or {}
        ca_blueprint = (
            _read(root / 'work' / 'subjects' / clean_slug / 'blueprints' / 'blueprint-ca-tagging.json')
            or _read(project / 'work' / 'subjects' / clean_slug / 'blueprints' / 'blueprint-ca-tagging.json')
            or {}
        )

        book_titles = {
            str(book.get('book_id')): str(book.get('title') or '')
            for book in (toc.get('books') or []) if isinstance(book, dict) and book.get('book_id')
        }
        book_md_rel = {
            str(book.get('book_id')): str(book.get('md_rel') or '')
            for book in (toc.get('books') or []) if isinstance(book, dict) and book.get('book_id')
        }
        toc_rows = [r for r in (toc.get('toc') or []) if isinstance(r, dict)]
        rows_by_id = {str(r.get('id')): r for r in toc_rows if r.get('id')}
        nodes = [n for n in (skeleton.get('nodes') or []) if isinstance(n, dict)]

        children = {}
        for node in nodes:
            parent = node.get('parent_id')
            if parent:
                children.setdefault(str(parent), []).append(node)

        coverage_rows = [r for r in (coverage.get('rows') or []) if isinstance(r, dict)]
        coverage_by_title = {}
        for row in coverage_rows:
            key = str(row.get('topic') or '').strip().lower()
            if key:
                coverage_by_title.setdefault(key, []).append(row)

        ca_by_unit = {}
        for unit in (ca_blueprint.get('units') or []):
            if isinstance(unit, dict) and unit.get('unit_id'):
                ca_by_unit[str(unit['unit_id'])] = unit

        def _ca_flag(unit_id):
            # None means "unknown" (no CA blueprint), never a guessed False.
            if not ca_blueprint:
                return None
            return bool((ca_by_unit.get(str(unit_id)) or {}).get('ca_applicable'))

        book_lines: Dict[str, List[str]] = {}

        def _lines_for(book_id: str) -> List[str]:
            if book_id not in book_lines:
                rel = book_md_rel.get(book_id) or ''
                text = ''
                if rel:
                    try:
                        text = (root / rel).read_text(encoding='utf-8')
                    except OSError:
                        text = ''
                book_lines[book_id] = text.splitlines()
            return book_lines[book_id]

        def _sheet_of(line: str):
            if '<!--' not in line or 'sheet:' not in line:
                return None
            tail = line.split('sheet:', 1)[1]
            digits = ''
            for ch in tail:
                if ch.isdigit():
                    digits += ch
                else:
                    break
            return int(digits) if digits else None

        heading_re = re.compile(r'^##\s+PDF sheet\s+(\d+)\b')
        excerpt_cap = 240

        def _sheet_positions(lines):
            """Map sheet number -> first heading index and first marker index (0-based)."""
            headings: Dict[int, int] = {}
            markers: Dict[int, int] = {}
            for idx, line in enumerate(lines):
                stripped = line.strip()
                match = heading_re.match(stripped)
                if match:
                    headings.setdefault(int(match.group(1)), idx)
                sheet = _sheet_of(stripped)
                if sheet is not None:
                    markers.setdefault(sheet, idx)
            return headings, markers

        def _passage_lineage(row):
            """Line range, source headings and excerpt for one TOC row in book.md.

            line_range spans from the `## PDF sheet sheet_start` heading through
            the line before `## PDF sheet sheet_end + 1` (or EOF), following the
            Step 0 markdown contract. The `<!-- source:... sheet:N -->` anchors
            are only a fallback when a heading is absent.
            """
            book_id = str(row.get('book_id') or '')
            lines = _lines_for(book_id)
            if not book_md_rel.get(book_id) or not lines:
                # No recorded markdown: keep the node identifiable, never invent
                # a line range. section_path stands in for headings.
                return {
                    'line_range': None,
                    'source_headings': [str(p) for p in (row.get('section_path') or []) if p],
                    'evidence_excerpt': '',
                    'missing_book': True,
                }
            try:
                first_sheet = int(row.get('sheet_start'))
                last_sheet = int(row.get('sheet_end') if row.get('sheet_end') is not None else first_sheet)
            except (TypeError, ValueError):
                return {'line_range': None, 'source_headings': [], 'evidence_excerpt': '', 'missing_book': False}

            headings, markers = _sheet_positions(lines)
            if first_sheet in headings:
                start_idx = headings[first_sheet]
            elif first_sheet in markers:
                start_idx = min(markers[first_sheet] + 1, len(lines) - 1)
            else:
                return {'line_range': None, 'source_headings': [], 'evidence_excerpt': '', 'missing_book': False}

            # Exclusive end: the next sheet's heading when known, else its marker
            # (kept inclusive), else EOF.
            later_headings = [idx for sheet, idx in headings.items() if sheet > last_sheet]
            if later_headings:
                end_idx = min(later_headings)
            else:
                later_markers = [idx for sheet, idx in markers.items() if sheet > last_sheet]
                end_idx = min(later_markers) + 1 if later_markers else len(lines)
            end_idx = max(end_idx, start_idx + 1)

            span = lines[start_idx:end_idx]
            headings_in_span = [l.strip() for l in span if l.strip().startswith('#')]
            body = [
                l.strip() for l in span
                if l.strip() and not l.strip().startswith('#') and not l.strip().startswith('<!--')
            ]
            excerpt = ' '.join(body)
            if len(excerpt) > excerpt_cap:
                excerpt = excerpt[:excerpt_cap - 3].rstrip() + '...'
            return {
                'line_range': [start_idx + 1, end_idx],
                'source_headings': headings_in_span,
                'evidence_excerpt': excerpt,
                'missing_book': False,
            }

        def _unit_ids_for(node_id: str) -> List[str]:
            return [str(r.get('unit_id')) for r in coverage_rows
                    if str(r.get('matched_row_id') or '') == node_id and r.get('unit_id')]

        def _passages(source_map):
            out = []
            for item in source_map or []:
                if not isinstance(item, dict):
                    continue
                book_id = str(item.get('book_id') or '')
                out.append({
                    'book_id': book_id,
                    'book_title': book_titles.get(book_id, ''),
                    'sheet_start': item.get('sheet_start'),
                    'sheet_end': item.get('sheet_end'),
                    'printed_label': item.get('printed_label'),
                })
            return out

        def _node(node):
            node_id = str(node.get('id') or '')
            kids = children.get(node_id, [])
            title_key = str(node.get('title') or '').strip().lower()
            cov = coverage_by_title.get(title_key, [])
            ca_units = [ca_by_unit[str(row.get('unit_id'))] for row in cov
                        if str(row.get('unit_id')) in ca_by_unit]
            return {
                'id': node_id,
                'parent_id': node.get('parent_id'),
                'level': node.get('level'),
                'title': node.get('title'),
                'child_count': len(kids),
                'passages': _passages(node.get('source_map')),
                'coverage_units': [
                    {
                        'unit_id': row.get('unit_id'),
                        'topic': row.get('topic'),
                        'subtopic': row.get('subtopic'),
                        'status': row.get('status'),
                        'verdict': row.get('verdict'),
                        'matched_row_id': row.get('matched_row_id'),
                        'matched_row_title': row.get('matched_row_title'),
                        'evidence': row.get('evidence') or [],
                    }
                    for row in cov
                ],
                'ca_applicable': bool(ca_units) and any(u.get('ca_applicable') for u in ca_units),
                'children': [_node(kid) for kid in kids],
            }

        tree = [_node(n) for n in nodes if not n.get('parent_id')]
        totals = coverage.get('totals') or {}
        checks = [c for c in (validation.get('checks') or []) if isinstance(c, dict)]

        def _num(value):
            try:
                return float(value)
            except (TypeError, ValueError):
                return None

        ca_total = None
        if ca_blueprint:
            raw = (ca_blueprint.get('totals') or {}).get('ca_applicable')
            ca_total = raw if raw is not None else sum(
                1 for u in ca_by_unit.values() if u.get('ca_applicable')
            )

        notes: List[str] = []
        if not toc:
            notes.append('toc.json missing: no TOC nodes or book sources available')
        if not coverage:
            notes.append('coverage.json missing: coverage figures read n/a')
        if not ca_blueprint:
            notes.append('ca_tagging unavailable: no blueprint-ca-tagging.json for this subject')
        if testing:
            notes.append(
                'step1 testing: ' + ('ok' if testing.get('ok') else 'not ok')
                + f" ({len(testing.get('tests') or [])} tests recorded)"
            )

        units = [
            {
                'unit_id': row.get('unit_id'),
                'title': ' - '.join(
                    part for part in (str(row.get('topic') or '').strip(),
                                      str(row.get('subtopic') or '').strip()) if part
                ),
                'topic': row.get('topic'),
                'subtopic': row.get('subtopic'),
                'status': row.get('status'),
                'verdict': row.get('verdict'),
                'ca_applicable': _ca_flag(row.get('unit_id')),
                'matched_toc_nodes': (
                    [{'id': row.get('matched_row_id'), 'title': row.get('matched_row_title')}]
                    if row.get('matched_row_id') else []
                ),
                'evidence': row.get('evidence') or [],
            }
            for row in coverage_rows
        ]

        toc_nodes = []
        books_without_md = set()
        for row in toc_rows:
            node_id = str(row.get('id') or '')
            lineage = _passage_lineage(row)
            book_id = str(row.get('book_id') or '')
            if lineage.get('missing_book') and book_id:
                books_without_md.add(book_id)
            unit_ids = _unit_ids_for(node_id)
            ca_flags = [ca_by_unit[u].get('ca_applicable') for u in unit_ids if u in ca_by_unit]
            toc_nodes.append({
                'id': node_id,
                'title': row.get('title'),
                'level': row.get('level'),
                'book_id': row.get('book_id'),
                'book_title': book_titles.get(book_id, ''),
                'sheet_start': row.get('sheet_start'),
                'sheet_end': row.get('sheet_end'),
                'section_path': row.get('section_path') or [],
                'chapter_title': row.get('chapter_title'),
                'line_range': lineage['line_range'],
                'source_headings': lineage['source_headings'],
                'evidence_excerpt': lineage['evidence_excerpt'],
                'unit_ids': unit_ids,
                'ca_applicable': (any(ca_flags) if ca_flags else _ca_flag(unit_ids[0]) if unit_ids else None),
            })

        for book_id in sorted(books_without_md):
            notes.append(
                f"book {book_id}: no md_rel recorded in toc.json books; "
                'line_range is null (headings only)'
            )

        # Cap the node list but never drop a node a coverage unit matched.
        max_nodes = 400
        if len(toc_nodes) > max_nodes:
            matched = [n for n in toc_nodes if n['unit_ids']]
            rest = [n for n in toc_nodes if not n['unit_ids']]
            toc_nodes = (matched + rest)[:max_nodes]
            notes.append(
                f'toc_nodes truncated to {max_nodes} of {len(matched) + len(rest)} '
                '(matched nodes kept first)'
            )

        return {
            'ok': bool(toc) and bool(coverage),
            'subject': clean_slug,
            'schema_version': 'step1.evidence.v1',
            'generated_at': toc.get('generated_at') or skeleton.get('generated_at') or '',
            'acceptance_status': skeleton.get('acceptance_status') or 'PENDING_M4_REVIEW',
            'books': [{'book_id': bid, 'title': title} for bid, title in sorted(book_titles.items())],
            'units': units,
            'toc_nodes': toc_nodes,
            'notes': notes,
            'coverage': {
                'source': 'coverage.json' if coverage else 'missing',
                'totals': totals,
                'coverage_pct': _num(totals.get('topic_coverage_pct')),
                'covered_real': totals.get('covered_real'),
                'partial': totals.get('partial'),
                'gaps': totals.get('gap'),
                'units': totals.get('units') if totals.get('units') is not None else len(coverage_rows),
                'ca_applicable_count': ca_total,
                'rows': [
                    {
                        'unit_id': row.get('unit_id'),
                        'topic': row.get('topic'),
                        'subtopic': row.get('subtopic'),
                        'status': row.get('status'),
                        'verdict': row.get('verdict'),
                        'counts_as_coverage': row.get('counts_as_coverage'),
                        'matched_row_id': row.get('matched_row_id'),
                        'matched_row_title': row.get('matched_row_title'),
                        'evidence': row.get('evidence') or [],
                        'ca_applicable': bool((ca_by_unit.get(str(row.get('unit_id'))) or {}).get('ca_applicable')),
                        'ca_reason': str((ca_by_unit.get(str(row.get('unit_id'))) or {}).get('reason') or ''),
                    }
                    for row in coverage_rows
                ],
            },
            'ca_tagging': {
                'source': 'blueprint-ca-tagging.json' if ca_blueprint else 'missing',
                'totals': ca_blueprint.get('totals') or {},
            },
            'validation': {
                'source': 'validation.json' if validation else 'missing',
                'ok': bool(validation.get('ok')),
                'passed': sum(1 for c in checks if c.get('ok')),
                'total': len(checks),
                'acceptance_status': (validation.get('report') or {}).get('acceptance_status') or '',
                'checks': checks,
            },
            'tree': tree,
            'node_count': len(nodes),
            'toc_row_count': len(toc_rows),
            'toc_rows_linked': sum(1 for r in toc_rows if r.get('id') in rows_by_id and r.get('sources')),
        }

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

    # --- Live Agent Presence ---
    @router.get('/presence')
    async def list_presence(subject: Optional[str] = None) -> Dict[str, Any]:
        items = store.list_presence(subject_slug=subject)
        return {'ok': True, 'count': len(items), 'agents': items}

    @router.post('/presence/heartbeat')
    async def presence_heartbeat(payload: Dict[str, Any] = Body(...)) -> Dict[str, Any]:
        res = store.heartbeat_presence(
            agent_name=str(payload.get('agent_name') or ''),
            machine_id=str(payload.get('machine_id') or ''),
            subject_slug=str(payload.get('subject') or ''),
            chapter_id=str(payload.get('chapter_id') or ''),
            step=str(payload.get('step') or ''),
            current_action=str(payload.get('current_action') or ''),
            status=str(payload.get('status') or 'ACTIVE'),
        )
        ev = store.broadcast_event(
            'presence',
            subject_slug=res['subject_slug'],
            step=res['step'],
            detail=f"{res['agent_name']} {res['status']}: {res['current_action']}".strip(),
            agent_name=res['agent_name'],
        )
        return {'ok': True, 'presence': res, 'event': ev}

    # --- Multi-Agent Work Inbox ---
    @router.get('/work-inbox')
    async def list_work_inbox(subject: Optional[str] = None, status: Optional[str] = None) -> Dict[str, Any]:
        items = store.list_work_inbox(subject_slug=subject, status=status)
        return {'ok': True, 'count': len(items), 'items': items}

    @router.post('/work-inbox')
    async def create_work_inbox_item(payload: Dict[str, Any] = Body(...)) -> Dict[str, Any]:
        try:
            item = store.create_work_item(
                subject_slug=str(payload.get('subject') or ''),
                task_type=str(payload.get('task_type') or ''),
                target_type=str(payload.get('target_type') or ''),
                target_id=str(payload.get('target_id') or ''),
                selected_text=str(payload.get('selected_text') or ''),
                owner_note=str(payload.get('owner_note') or ''),
                assigned_agent=str(payload.get('assigned_agent') or 'auto'),
            )
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))
        ev = store.broadcast_event(
            'work_inbox',
            subject_slug=item['subject_slug'],
            detail=f"NEW {item['task_type']} {item['target_type']}:{item['target_id']} ({item['id']})",
        )
        return {'ok': True, 'item': item, 'event': ev}

    @router.post('/work-inbox/{item_id}/claim')
    async def claim_work_inbox_item(item_id: str, payload: Dict[str, Any] = Body(default={})) -> Dict[str, Any]:
        try:
            res = store.claim_work_item(
                item_id,
                str(payload.get('agent_name') or ''),
                ttl_seconds=int(payload.get('ttl_seconds') or 900),
            )
        except KeyError as exc:
            raise HTTPException(status_code=404, detail=str(exc))
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))
        if not res.get('claimed'):
            raise HTTPException(status_code=409, detail=res)
        store.broadcast_event(
            'work_inbox',
            subject_slug=(res.get('item') or {}).get('subject_slug', ''),
            detail=f"CLAIMED {item_id} by {res.get('claimed_by')}",
            agent_name=str(payload.get('agent_name') or ''),
        )
        return {'ok': True, **res}

    @router.post('/work-inbox/{item_id}/start')
    async def start_work_inbox_item(item_id: str, payload: Dict[str, Any] = Body(default={})) -> Dict[str, Any]:
        try:
            res = store.start_work_item(item_id, str(payload.get('agent_name') or ''))
        except KeyError as exc:
            raise HTTPException(status_code=404, detail=str(exc))
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))
        if not res.get('started'):
            raise HTTPException(status_code=409, detail=res)
        store.broadcast_event('work_inbox', subject_slug=(res.get('item') or {}).get('subject_slug', ''), detail=f"STARTED {item_id}", agent_name=str(payload.get('agent_name') or ''))
        return {'ok': True, **res}

    @router.post('/work-inbox/{item_id}/complete')
    async def complete_work_inbox_item(item_id: str, payload: Dict[str, Any] = Body(default={})) -> Dict[str, Any]:
        try:
            res = store.complete_work_item(
                item_id,
                str(payload.get('agent_name') or ''),
                str(payload.get('result_summary') or ''),
                changed_files=list(payload.get('changed_files') or []),
            )
        except KeyError as exc:
            raise HTTPException(status_code=404, detail=str(exc))
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))
        if not res.get('completed'):
            raise HTTPException(status_code=409, detail=res)
        store.broadcast_event(
            'work_inbox',
            subject_slug=(res.get('item') or {}).get('subject_slug', ''),
            detail=f"DONE {item_id}: {str(payload.get('result_summary') or '')[:160]}",
            agent_name=str(payload.get('agent_name') or ''),
        )
        return {'ok': True, **res}

    @router.post('/work-inbox/{item_id}/verify')
    async def verify_work_inbox_item(item_id: str, payload: Dict[str, Any] = Body(default={})) -> Dict[str, Any]:
        try:
            res = store.verify_work_item(
                item_id,
                str(payload.get('owner_name') or 'owner'),
                action=str(payload.get('action') or 'VERIFY'),
                note=str(payload.get('note') or ''),
            )
        except KeyError as exc:
            raise HTTPException(status_code=404, detail=str(exc))
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))
        store.broadcast_event(
            'work_inbox',
            subject_slug=(res.get('item') or {}).get('subject_slug', ''),
            detail=f"{'VERIFIED' if res.get('verified') else 'DISMISSED'} {item_id} by owner",
        )
        return {'ok': True, **res}

    # --- Quarantine Inbox ---
    @router.get('/subjects/{slug}/quarantine')
    async def list_quarantine(slug: str, status: Optional[str] = None) -> Dict[str, Any]:
        clean_slug = validate_subject_slug(slug)
        items = store.list_quarantine_tickets(subject_slug=clean_slug, status=status)
        return {'ok': True, 'count': len(items), 'tickets': items}

    # --- Allure Summary Import ---
    @router.post('/allure/import')
    async def import_allure_summary(payload: Dict[str, Any] = Body(default={})) -> Dict[str, Any]:
        res = import_allure_summary_file(store)
        if not res.get('ok'):
            raise HTTPException(status_code=404 if res.get('reason') == 'summary not found' else 400, detail=res)
        return res

    # --- Story Seed Export (Wave 2) ---
    @router.get('/books/{slug}/export-story-seed')
    async def export_story_seed_endpoint(
        slug: str,
        audio_mode: str = Query(default=DEFAULT_AUDIO_MODE),
    ) -> Dict[str, Any]:
        try:
            clean_slug = validate_subject_slug(slug)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))

        if audio_mode not in ALLOWED_AUDIO_MODES:
            raise HTTPException(
                status_code=400,
                detail=(
                    f"Invalid audio_mode '{audio_mode}'. Allowed values: "
                    f"{', '.join(sorted(ALLOWED_AUDIO_MODES))}."
                ),
            )

        book_state = build_book_state_from_db(store, clean_slug)
        license_result = check_license_gate(store, clean_slug)
        return _story_seed_envelope(store, book_state, license_result, audio_mode=audio_mode)

    # --- Errata Patch (Wave 2) ---
    @router.post('/books/{slug}/errata')
    async def apply_errata(slug: str, payload: Dict[str, Any] = Body(...)) -> Dict[str, Any]:
        try:
            clean_slug = validate_subject_slug(slug)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))

        chapter_id = str(payload.get('chapter_id') or '').strip()
        block_id = str(payload.get('block_id') or '').strip()
        new_content = str(payload.get('new_content') or '')
        reason = str(payload.get('reason') or '').strip()
        author = str(payload.get('author') or 'owner').strip()
        force_unlock = bool(payload.get('force_unlock') or False)

        if not chapter_id or not block_id or not new_content or not reason:
            raise HTTPException(
                status_code=400,
                detail='chapter_id, block_id, new_content, and reason are required',
            )

        book_state = build_book_state_from_db(store, clean_slug)

        target_chapter = None
        for ch in book_state.get('chapters') or []:
            if str(ch.get('chapter_id') or ch.get('id')) == chapter_id:
                target_chapter = ch
                break
        if target_chapter is None:
            raise HTTPException(status_code=404, detail=f"Chapter '{chapter_id}' not found")

        if target_chapter.get('human_locked') is True and not force_unlock:
            raise HTTPException(status_code=423, detail=f"Chapter '{chapter_id}' has human_locked=True")

        # A checkpoint with no recorded blocks is a single-block document: the
        # requested block id addresses the chapter body. This is a thin adapter
        # over db_store, not invented structure - the checkpoint row is the only
        # content unit the DB records for that chapter.
        if not target_chapter.get('blocks'):
            target_chapter['blocks'] = [{
                'block_id': block_id,
                'content': str(target_chapter.get('body') or ''),
                'human_locked': False,
            }]

        target_block = None
        for blk in target_chapter.get('blocks') or []:
            if str(blk.get('block_id') or blk.get('id')) == block_id:
                target_block = blk
                break
        if target_block is not None and target_block.get('human_locked') is True and not force_unlock:
            raise HTTPException(status_code=423, detail=f"Block '{chapter_id}/{block_id}' has human_locked=True")

        try:
            result = apply_errata_patch(
                book_state=book_state,
                chapter_id=chapter_id,
                block_id=block_id,
                new_content=new_content,
                reason=reason,
                author=author,
                force_unlock=force_unlock,
            )
        except PermissionError as exc:
            raise HTTPException(status_code=423, detail=str(exc))
        except KeyError as exc:
            raise HTTPException(status_code=404, detail=str(exc))
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))

        updated_state = result['book_state']
        changelog_entry = result['changelog_entry']

        # Persist the patch outcome on the chapter checkpoint, preserving the
        # blocks and other metadata already recorded there.
        existing = {}
        for cp in store.list_chapter_checkpoints(clean_slug):
            if str(cp.get('chapter_id') or '') == chapter_id:
                existing = _load_metadata(cp.get('metadata'))
                break
        merged = dict(existing)
        merged.update({
            'errata_patch': True,
            'patched_block_id': block_id,
            'edition_version': updated_state.get('edition_version', 'v1.1'),
            'last_patch_reason': reason,
            'last_patch_author': author,
            'last_patch_sha256': changelog_entry['new_sha256'],
        })
        store.save_chapter_checkpoint(
            subject_slug=clean_slug,
            step=str(target_chapter.get('step') or 'step5'),
            chapter_id=chapter_id,
            status=str(target_chapter.get('status') or 'DONE'),
            output_sha256=changelog_entry['new_sha256'],
            human_locked=bool(target_chapter.get('human_locked')),
            approval_state=str(target_chapter.get('approval_state') or 'APPROVED'),
            metadata=merged,
        )

        return {
            'ok': True,
            'edition_version': updated_state.get('edition_version', 'v1.1'),
            'changelog_entry': changelog_entry,
        }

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

    # --- Pipeline Manifest (Spec 13 Level 2 breadcrumb) ---
    @router.get('/books/{slug}/pipeline-manifest')
    async def get_pipeline_manifest(slug: str) -> Dict[str, Any]:
        """Return dynamic pipeline steps for a book's profile.

        Used by StudioShell Level 2 breadcrumb to render the stepper.
        Profile-specific steps come from the subject's profile (exam_psc, technical_comic,
        current_affairs, general) with standardized step IDs.
        """
        try:
            clean_slug = validate_subject_slug(slug)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))

        # Resolve the profile from the subject registry when it has an entry.
        # Books can exist on disk for a slug the registry has not listed yet, so
        # an absent entry falls back to the general profile rather than a 404:
        # the manifest drives UI navigation, not data access, and the workspace
        # must still render for a known-on-disk book.
        subject = None
        for item in store.list_subjects_fast(active_only=False):
            if item.get('slug') == clean_slug:
                subject = item
                break

        profile = (subject or {}).get('domain_profile') or 'general'
        # The DB registry stores the technical profile as 'technical'; the UI
        # names it technical_comic. Normalize so both resolve to one manifest.
        if profile == 'technical':
            profile = 'technical_comic'

        # Profile-specific pipeline step definitions
        PIPELINE_BY_PROFILE = {
            'exam_psc': [
                {'id': 'home', 'short': 'Home', 'label': 'Library', 'status': 'complete'},
                {'id': '0', 'short': '0', 'label': 'Sources & OCR', 'status': 'complete'},
                {'id': '1', 'short': '1', 'label': 'TOC & Skeleton', 'status': 'complete'},
                {'id': '2', 'short': '2', 'label': 'Evidence & Claims', 'status': 'complete'},
                {'id': '2.5', 'short': '2.5', 'label': 'Pilot Calibration', 'status': 'complete'},
                {'id': '3-4', 'short': '3-4', 'label': 'Editorial & Visuals', 'status': 'active'},
                {'id': '5', 'short': '5', 'label': 'Release Gate', 'status': 'idle'},
            ],
            'technical_comic': [
                {'id': 'home', 'short': 'Home', 'label': 'Library', 'status': 'complete'},
                {'id': '0', 'short': '0', 'label': 'Sources & Specs', 'status': 'complete'},
                {'id': '1', 'short': '1', 'label': 'Architecture & TOC', 'status': 'complete'},
                {'id': '2', 'short': '2', 'label': 'Claims & Diagrams', 'status': 'complete'},
                {'id': '2.5', 'short': '2.5', 'label': 'Pilot Chapter', 'status': 'complete'},
                {'id': '3-4', 'short': '3-4', 'label': 'Editorial & Visuals', 'status': 'active'},
                {'id': '5', 'short': '5', 'label': 'Release Gate', 'status': 'idle'},
            ],
            'current_affairs': [
                {'id': 'home', 'short': 'Home', 'label': 'Library', 'status': 'complete'},
                {'id': '0', 'short': '0', 'label': 'Sources & Feeds', 'status': 'complete'},
                {'id': '1', 'short': '1', 'label': 'Narrative & TOC', 'status': 'complete'},
                {'id': '2', 'short': '2', 'label': 'Claims & Verification', 'status': 'complete'},
                {'id': '2.5', 'short': '2.5', 'label': 'Pilot Issue', 'status': 'complete'},
                {'id': '3-4', 'short': '3-4', 'label': 'Editorial & Visuals', 'status': 'active'},
                {'id': '5', 'short': '5', 'label': 'Release Gate', 'status': 'idle'},
            ],
            'general': [
                {'id': 'home', 'short': 'Home', 'label': 'Library', 'status': 'complete'},
                {'id': '0', 'short': '0', 'label': 'Sources & Ingest', 'status': 'complete'},
                {'id': '1', 'short': '1', 'label': 'TOC & Structure', 'status': 'complete'},
                {'id': '2', 'short': '2', 'label': 'Claims & Evidence', 'status': 'complete'},
                {'id': '2.5', 'short': '2.5', 'label': 'Pilot Calibration', 'status': 'complete'},
                {'id': '3-4', 'short': '3-4', 'label': 'Editorial & Visuals', 'status': 'active'},
                {'id': '5', 'short': '5', 'label': 'Release Gate', 'status': 'idle'},
            ],
        }

        steps = PIPELINE_BY_PROFILE.get(profile, PIPELINE_BY_PROFILE['general'])
        return {'ok': True, 'slug': clean_slug, 'profile': profile, 'steps': steps}

    from studio_v15_routes import register_prompt_routes, register_studio_v15_routes, register_vault_routes
    register_studio_v15_routes(router, store)
    register_vault_routes(router, store)
    register_prompt_routes(router, store)
    return router