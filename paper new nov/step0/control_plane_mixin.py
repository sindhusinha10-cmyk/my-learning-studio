"""Control-plane, suggestions, checkpoints, media, and series/repo methods for FactoryDBStore.

Implements Migration 003 tables:
- active_locks (unified job mutex + coding-agent resource lock with TTL reaper)
- suggestions (proactive 1-click Owner suggestion cards: OPEN -> APPLIED | DISMISSED)
- quarantine_tickets (Step 0E encrypted/misclassified handoff queue)
- chapter_checkpoints (per-chapter resume, human_locked, approval_state, diff)
- continuity_ledger (glossary, cross-refs, style fingerprint)
- agent_handoffs (structured coding-agent handoff records)
- media_assets (Real-First 3-tier waterfall + mandatory AI disclosure tracking)
- signoff_ledger (immutable manual Owner release sign-off records)
"""

from __future__ import annotations

import json
import uuid
from datetime import datetime, timedelta, timezone
from typing import Any, Dict, Iterable, List, Optional


VALID_SUGGESTION_STATUSES = frozenset({'OPEN', 'APPLIED', 'DISMISSED'})
VALID_MEDIA_SOURCE_TYPES = frozenset({'REAL_ARCHIVAL', 'DATA_SVG', 'AI_GENERATED_IMAGINATION'})
ALLOWED_COMMERCIAL_LICENSES = frozenset({'PUBLIC_DOMAIN', 'CC0', 'CC-BY', 'CC-BY-SA', 'ORIGINAL_SVG', 'AI_DISCLOSED'})


def _utc_now() -> str:
    return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def _utc_after(seconds: int) -> str:
    dt = datetime.now(timezone.utc) + timedelta(seconds=max(1, int(seconds)))
    return dt.strftime('%Y-%m-%dT%H:%M:%SZ')


def _dumps(obj: Any) -> str:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True)


def _loads(raw: Any, default: Any) -> Any:
    if raw is None or raw == '':
        return default
    if isinstance(raw, (dict, list)):
        return raw
    try:
        return json.loads(raw)
    except Exception:
        return default


class ControlPlaneMixin:
    """Mixin extending FactoryDBStore with Migration 003 control-plane operations."""

    def _apply_003_column_upgrades(self, conn: Any) -> None:
        """Idempotently add series_id, code_repo_links_json, and step_runs version columns."""
        upgrades = [
            ('subjects', 'series_id', "TEXT DEFAULT NULL"),
            ('subjects', 'code_repo_links_json', "TEXT NOT NULL DEFAULT '[]'"),
            ('step_runs', 'prompt_version', "TEXT NOT NULL DEFAULT ''"),
            ('step_runs', 'rubric_version', "TEXT NOT NULL DEFAULT ''"),
            ('step_runs', 'model_id', "TEXT NOT NULL DEFAULT ''"),
            ('step_runs', 'style_fingerprint_hash', "TEXT NOT NULL DEFAULT ''"),
        ]
        cur = conn.cursor()
        for table, col, ddl in upgrades:
            if self.backend == 'sqlite':
                cur.execute(f'PRAGMA table_info({table})')
                cols = {row[1] for row in cur.fetchall()}
                if col not in cols:
                    cur.execute(f'ALTER TABLE {table} ADD COLUMN {col} {ddl}')
            else:
                cur.execute(f'ALTER TABLE {table} ADD COLUMN IF NOT EXISTS {col} {ddl}')

    # ------------------------------------------------------------------
    # Unified active_locks (both job mutexes and coding-agent resources)
    # ------------------------------------------------------------------
    def claim_lock(
        self,
        resource_id: str,
        owner_agent: str,
        ttl_seconds: int = 900,
        lock_kind: str = 'resource',
        subject_slug: str = '',
        step: str = '',
        job_id: str = '',
    ) -> Dict[str, Any]:
        rid = str(resource_id or '').strip()
        if not rid:
            raise ValueError('resource_id is required')
        now = _utc_now()
        exp = _utc_after(ttl_seconds)
        with self._connect() as conn:
            cur = conn.cursor()
            # Reap expired lock on this exact resource first
            cur.execute(
                self._sql('DELETE FROM active_locks WHERE resource_id = ? AND expires_at <= ?'),
                (rid, now),
            )
            cur.execute(
                self._sql('SELECT * FROM active_locks WHERE resource_id = ?'),
                (rid,),
            )
            existing = self._fetchall_dicts(cur)
            if existing:
                row = existing[0]
                if row['owner_agent'] != owner_agent:
                    return {
                        'acquired': False,
                        'conflict': True,
                        'resource_id': rid,
                        'owner_agent': row['owner_agent'],
                        'job_id': row['job_id'],
                        'expires_at': row['expires_at'],
                    }
                cur.execute(
                    self._sql(
                        'UPDATE active_locks SET heartbeat_at = ?, expires_at = ?, ttl_seconds = ? WHERE resource_id = ?'
                    ),
                    (now, exp, int(ttl_seconds), rid),
                )
                return {
                    'acquired': True,
                    'renewed': True,
                    'resource_id': rid,
                    'owner_agent': owner_agent,
                    'expires_at': exp,
                }
            cur.execute(
                self._sql(
                    """
                    INSERT INTO active_locks (
                        resource_id, lock_kind, subject_slug, step, owner_agent, job_id,
                        ttl_seconds, acquired_at, heartbeat_at, expires_at
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """
                ),
                (rid, lock_kind, subject_slug, step, owner_agent, job_id, int(ttl_seconds), now, now, exp),
            )
        return {
            'acquired': True,
            'renewed': False,
            'resource_id': rid,
            'owner_agent': owner_agent,
            'job_id': job_id,
            'expires_at': exp,
        }

    def release_lock(self, resource_id: str, owner_agent: Optional[str] = None) -> Dict[str, Any]:
        with self._connect() as conn:
            cur = conn.cursor()
            if owner_agent:
                cur.execute(
                    self._sql('DELETE FROM active_locks WHERE resource_id = ? AND owner_agent = ?'),
                    (resource_id, owner_agent),
                )
            else:
                cur.execute(self._sql('DELETE FROM active_locks WHERE resource_id = ?'), (resource_id,))
            released = cur.rowcount > 0
        return {'resource_id': resource_id, 'released': released}

    def list_active_locks(self, subject_slug: Optional[str] = None) -> List[Dict[str, Any]]:
        now = _utc_now()
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(self._sql('DELETE FROM active_locks WHERE expires_at <= ?'), (now,))
            if subject_slug:
                cur.execute(
                    self._sql('SELECT * FROM active_locks WHERE subject_slug = ? ORDER BY acquired_at DESC'),
                    (subject_slug,),
                )
            else:
                cur.execute('SELECT * FROM active_locks ORDER BY acquired_at DESC')
            return self._fetchall_dicts(cur)

    def reap_expired_locks(self) -> int:
        now = _utc_now()
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(self._sql('DELETE FROM active_locks WHERE expires_at <= ?'), (now,))
            return int(cur.rowcount or 0)

    # ------------------------------------------------------------------
    # Proactive Suggestion Engine (OPEN -> APPLIED | DISMISSED)
    # ------------------------------------------------------------------
    def record_suggestion(
        self,
        subject_slug: str,
        step: str,
        category: str,
        payload: Dict[str, Any],
        suggestion_id: Optional[str] = None,
    ) -> Dict[str, Any]:
        sid = suggestion_id or f'sug_{uuid.uuid4().hex[:12]}'
        now = _utc_now()
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                self._sql(
                    """
                    INSERT INTO suggestions (id, subject_slug, step, category, payload_json, status, created_at, resolved_at)
                    VALUES (?, ?, ?, ?, ?, 'OPEN', ?, '')
                    """
                ),
                (sid, subject_slug, step, category, _dumps(payload or {}), now),
            )
        return {
            'id': sid,
            'subject_slug': subject_slug,
            'step': step,
            'category': category,
            'payload': payload or {},
            'status': 'OPEN',
            'created_at': now,
            'resolved_at': '',
        }

    def list_suggestions(
        self,
        subject_slug: Optional[str] = None,
        step: Optional[str] = None,
        status: Optional[str] = None,
    ) -> List[Dict[str, Any]]:
        clauses: List[str] = []
        params: List[Any] = []
        if subject_slug:
            clauses.append('subject_slug = ?')
            params.append(subject_slug)
        if step:
            clauses.append('step = ?')
            params.append(step)
        if status:
            clauses.append('status = ?')
            params.append(status.upper())
        where = f"WHERE {' AND '.join(clauses)}" if clauses else ''
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(self._sql(f'SELECT * FROM suggestions {where} ORDER BY created_at DESC'), tuple(params))
            rows = self._fetchall_dicts(cur)
        for r in rows:
            r['payload'] = _loads(r.pop('payload_json', '{}'), {})
        return rows

    def resolve_suggestion(self, suggestion_id: str, action: str) -> Dict[str, Any]:
        norm = str(action or '').strip().lower()
        target = 'APPLIED' if norm in ('apply', 'applied') else ('DISMISSED' if norm in ('dismiss', 'dismissed') else '')
        if not target:
            raise ValueError(f'Invalid suggestion action: {action!r} (expected apply or dismiss)')
        now = _utc_now()
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(self._sql('SELECT * FROM suggestions WHERE id = ?'), (suggestion_id,))
            rows = self._fetchall_dicts(cur)
            if not rows:
                raise KeyError(f'Suggestion not found: {suggestion_id}')
            cur.execute(
                self._sql('UPDATE suggestions SET status = ?, resolved_at = ? WHERE id = ?'),
                (target, now, suggestion_id),
            )
            row = rows[0]
            row['status'] = target
            row['resolved_at'] = now
            row['payload'] = _loads(row.pop('payload_json', '{}'), {})
            return row

    # ------------------------------------------------------------------
    # Quarantine Tickets, Checkpoints, Handoffs, Media, Signoff
    # ------------------------------------------------------------------
    def create_quarantine_ticket(
        self,
        subject_slug: str,
        file_path: str,
        reason_code: str,
        detail: str = '',
        assigned_to: str = 'owner',
    ) -> Dict[str, Any]:
        tid = f'qt_{uuid.uuid4().hex[:12]}'
        now = _utc_now()
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                self._sql(
                    """
                    INSERT INTO quarantine_tickets (
                        ticket_id, subject_slug, file_path, reason_code, detail,
                        assigned_to, status, resolution_note, created_at, updated_at
                    )
                    VALUES (?, ?, ?, ?, ?, ?, 'OPEN', '', ?, ?)
                    """
                ),
                (tid, subject_slug, file_path, reason_code, detail, assigned_to, now, now),
            )
        return {
            'ticket_id': tid,
            'subject_slug': subject_slug,
            'file_path': file_path,
            'reason_code': reason_code,
            'detail': detail,
            'assigned_to': assigned_to,
            'status': 'OPEN',
            'created_at': now,
        }

    def list_quarantine_tickets(self, subject_slug: Optional[str] = None, status: Optional[str] = None) -> List[Dict[str, Any]]:
        clauses: List[str] = []
        params: List[Any] = []
        if subject_slug:
            clauses.append('subject_slug = ?')
            params.append(subject_slug)
        if status:
            clauses.append('status = ?')
            params.append(status.upper())
        where = f"WHERE {' AND '.join(clauses)}" if clauses else ''
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(self._sql(f'SELECT * FROM quarantine_tickets {where} ORDER BY created_at DESC'), tuple(params))
            return self._fetchall_dicts(cur)

    def save_chapter_checkpoint(
        self,
        subject_slug: str,
        step: str,
        chapter_id: str,
        status: str = 'DONE',
        attempt_no: int = 1,
        input_hash: str = '',
        output_sha256: str = '',
        human_locked: bool = False,
        approval_state: str = 'PENDING',
        approved_text_sha256: str = '',
        prompt_version: str = '',
        rubric_version: str = '',
        model_id: str = '',
        style_fingerprint_hash: str = '',
        diff_from_prev: str = '',
        metadata: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        now = _utc_now()
        with self._connect() as conn:
            cur = conn.cursor()
            # Protect human_locked blocks from silent overwrite unless explicitly unlocking
            cur.execute(
                self._sql('SELECT human_locked FROM chapter_checkpoints WHERE subject_slug = ? AND step = ? AND chapter_id = ?'),
                (subject_slug, step, chapter_id),
            )
            existing = self._fetchall_dicts(cur)
            if existing and int(existing[0].get('human_locked') or 0) == 1 and not human_locked:
                raise PermissionError(
                    f'Chapter {subject_slug}/{step}/{chapter_id} is human_locked=1; AI overwrite blocked'
                )
            cur.execute(
                self._sql(
                    """
                    INSERT INTO chapter_checkpoints (
                        subject_slug, step, chapter_id, attempt_no, status, input_hash, output_sha256,
                        human_locked, approval_state, approved_text_sha256, prompt_version, rubric_version,
                        model_id, style_fingerprint_hash, diff_from_prev, metadata_json, updated_at
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ON CONFLICT(subject_slug, step, chapter_id) DO UPDATE SET
                        attempt_no = excluded.attempt_no,
                        status = excluded.status,
                        input_hash = excluded.input_hash,
                        output_sha256 = excluded.output_sha256,
                        human_locked = excluded.human_locked,
                        approval_state = excluded.approval_state,
                        approved_text_sha256 = excluded.approved_text_sha256,
                        prompt_version = excluded.prompt_version,
                        rubric_version = excluded.rubric_version,
                        model_id = excluded.model_id,
                        style_fingerprint_hash = excluded.style_fingerprint_hash,
                        diff_from_prev = excluded.diff_from_prev,
                        metadata_json = excluded.metadata_json,
                        updated_at = excluded.updated_at
                    """
                ),
                (
                    subject_slug, step, chapter_id, int(attempt_no), status.upper(), input_hash, output_sha256,
                    1 if human_locked else 0, approval_state.upper(), approved_text_sha256, prompt_version,
                    rubric_version, model_id, style_fingerprint_hash, diff_from_prev, _dumps(metadata or {}), now,
                ),
            )
        return {
            'subject_slug': subject_slug,
            'step': step,
            'chapter_id': chapter_id,
            'status': status.upper(),
            'human_locked': bool(human_locked),
            'updated_at': now,
        }

    def list_chapter_checkpoints(self, subject_slug: str, step: Optional[str] = None) -> List[Dict[str, Any]]:
        with self._connect() as conn:
            cur = conn.cursor()
            if step:
                cur.execute(
                    self._sql('SELECT * FROM chapter_checkpoints WHERE subject_slug = ? AND step = ? ORDER BY chapter_id ASC'),
                    (subject_slug, step),
                )
            else:
                cur.execute(
                    self._sql('SELECT * FROM chapter_checkpoints WHERE subject_slug = ? ORDER BY step ASC, chapter_id ASC'),
                    (subject_slug,),
                )
            rows = self._fetchall_dicts(cur)
        for r in rows:
            r['human_locked'] = bool(r.get('human_locked'))
            r['metadata'] = _loads(r.pop('metadata_json', '{}'), {})
        return rows

    def record_handoff(
        self,
        from_agent: str,
        summary: str,
        to_agent: str = '',
        mode: str = 'webapp',
        subject_slug: str = '',
        step: str = '',
        files_touched: Optional[Iterable[str]] = None,
        tests_passed: Optional[Iterable[str]] = None,
        open_blockers: Optional[Iterable[str]] = None,
        released_locks: Optional[Iterable[str]] = None,
    ) -> Dict[str, Any]:
        hid = f'ho_{uuid.uuid4().hex[:12]}'
        now = _utc_now()
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                self._sql(
                    """
                    INSERT INTO agent_handoffs (
                        handoff_id, from_agent, to_agent, mode, subject_slug, step, summary,
                        files_touched_json, tests_passed_json, open_blockers_json, released_locks_json, created_at
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """
                ),
                (
                    hid, from_agent, to_agent, mode, subject_slug, step, summary,
                    _dumps(list(files_touched or [])), _dumps(list(tests_passed or [])),
                    _dumps(list(open_blockers or [])), _dumps(list(released_locks or [])), now,
                ),
            )
        return {'handoff_id': hid, 'from_agent': from_agent, 'to_agent': to_agent, 'created_at': now}

    def upsert_media_asset(
        self,
        asset_id: str,
        subject_slug: str,
        source_type: str,
        chapter_id: str = '',
        slot_id: str = '',
        asset_path: str = '',
        source_url: str = '',
        creator: str = '',
        license_code: str = '',
        era_year: str = '',
        width_px: int = 0,
        height_px: int = 0,
        dpi: int = 0,
        disclosure_text: str = '',
        status: str = 'PENDING_CURATION',
        metadata: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        st = source_type.upper()
        if st not in VALID_MEDIA_SOURCE_TYPES:
            raise ValueError(f'Invalid media source_type: {source_type!r}')
        if st == 'AI_GENERATED_IMAGINATION' and not disclosure_text.strip():
            raise ValueError('CRIT-MEDIA-DISC: AI_GENERATED_IMAGINATION requires explicit non-empty disclosure_text')
        now = _utc_now()
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                self._sql(
                    """
                    INSERT INTO media_assets (
                        asset_id, subject_slug, chapter_id, slot_id, source_type, asset_path,
                        source_url, creator, license, era_year, width_px, height_px, dpi,
                        disclosure_text, status, metadata_json, updated_at
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ON CONFLICT(asset_id) DO UPDATE SET
                        source_type = excluded.source_type,
                        asset_path = excluded.asset_path,
                        source_url = excluded.source_url,
                        creator = excluded.creator,
                        license = excluded.license,
                        era_year = excluded.era_year,
                        width_px = excluded.width_px,
                        height_px = excluded.height_px,
                        dpi = excluded.dpi,
                        disclosure_text = excluded.disclosure_text,
                        status = excluded.status,
                        metadata_json = excluded.metadata_json,
                        updated_at = excluded.updated_at
                    """
                ),
                (
                    asset_id, subject_slug, chapter_id, slot_id, st, asset_path,
                    source_url, creator, license_code, era_year, int(width_px), int(height_px), int(dpi),
                    disclosure_text, status.upper(), _dumps(metadata or {}), now,
                ),
            )
        return {'asset_id': asset_id, 'source_type': st, 'status': status.upper(), 'updated_at': now}

    def update_subject_series_and_repos(
        self,
        slug: str,
        series_id: Optional[str] = None,
        code_repo_links: Optional[List[Dict[str, Any]]] = None,
    ) -> Dict[str, Any]:
        now = _utc_now()
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                self._sql(
                    'UPDATE subjects SET series_id = ?, code_repo_links_json = ?, updated_at = ? WHERE slug = ?'
                ),
                (series_id, _dumps(code_repo_links or []), now, slug),
            )
        return {
            'slug': slug,
            'series_id': series_id,
            'code_repo_links': code_repo_links or [],
            'updated_at': now,
        }
