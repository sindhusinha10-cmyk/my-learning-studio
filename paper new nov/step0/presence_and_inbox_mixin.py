"""Multi-agent presence and Work Inbox methods for FactoryDBStore (Migration 005).

Implements:
- agent_presence: one row per (agent_name, machine_id) with a live heartbeat.
- work_inbox: Owner-pinned feedback items flowing OPEN -> CLAIMED -> IN_PROGRESS
  -> DONE -> VERIFIED (or DISMISSED), with active_locks guarding concurrent claims.
- prune_expired_data(): 30-day smart cleanup of disposable noise only.

Portable between SQLite WAL and Neon Postgres: TEXT/INTEGER columns, ISO-8601
UTC timestamp strings compared lexicographically, ON CONFLICT upserts, and
? placeholders translated by FactoryDBStore._sql.
"""

from __future__ import annotations

import json
import uuid
from datetime import datetime, timedelta, timezone
from typing import Any, Dict, List, Optional

VALID_TASK_TYPES = frozenset({'FIX_FACT', 'CONVERT_TO_VISUAL', 'RESEARCH_TOPIC', 'STYLE_REWRITE'})
VALID_TARGET_TYPES = frozenset({'toc', 'paragraph', 'svg', 'map', 'claim', 'chapter'})
VALID_INBOX_STATUSES = frozenset({'OPEN', 'CLAIMED', 'IN_PROGRESS', 'DONE', 'VERIFIED', 'DISMISSED'})
VALID_PRESENCE_STATUSES = frozenset({'ACTIVE', 'IDLE', 'OFFLINE'})
TERMINAL_INBOX_STATUSES = ('DONE', 'VERIFIED', 'DISMISSED')
PRESENCE_STALE_AFTER_SECONDS = 120
SYSTEM_EVENTS_JOB_ID = 'job_system_events'


def _now_utc() -> str:
    return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def _utc_before(seconds: int) -> str:
    dt = datetime.now(timezone.utc) - timedelta(seconds=max(0, int(seconds)))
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


class PresenceAndInboxMixin:
    """Mixin extending FactoryDBStore with Migration 005 presence and Work Inbox ops."""

    # ------------------------------------------------------------------
    # Live agent presence
    # ------------------------------------------------------------------
    def heartbeat_presence(
        self,
        agent_name: str,
        machine_id: str,
        subject_slug: str = '',
        chapter_id: str = '',
        step: str = '',
        current_action: str = '',
        status: str = 'ACTIVE',
    ) -> Dict[str, Any]:
        from db_store import validate_subject_slug

        agent = str(agent_name or '').strip()
        machine = str(machine_id or '').strip()
        if not agent or not machine:
            raise ValueError('agent_name and machine_id are required')
        clean_status = str(status or 'ACTIVE').strip().upper()
        if clean_status not in VALID_PRESENCE_STATUSES:
            raise ValueError(f'Invalid presence status: {status!r}')
        clean_subject = validate_subject_slug(subject_slug) if subject_slug else ''
        now = _now_utc()
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                self._sql(
                    """
                    INSERT INTO agent_presence (
                        agent_name, machine_id, subject_slug, chapter_id, step,
                        current_action, status, last_heartbeat_at
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    ON CONFLICT(agent_name, machine_id) DO UPDATE SET
                        subject_slug = excluded.subject_slug,
                        chapter_id = excluded.chapter_id,
                        step = excluded.step,
                        current_action = excluded.current_action,
                        status = excluded.status,
                        last_heartbeat_at = excluded.last_heartbeat_at
                    """
                ),
                (agent, machine, clean_subject, str(chapter_id or ''), str(step or ''), str(current_action or ''), clean_status, now),
            )
        return {
            'agent_name': agent,
            'machine_id': machine,
            'subject_slug': clean_subject,
            'chapter_id': str(chapter_id or ''),
            'step': str(step or ''),
            'current_action': str(current_action or ''),
            'status': clean_status,
            'last_heartbeat_at': now,
        }

    def list_presence(self, subject_slug: Optional[str] = None) -> List[Dict[str, Any]]:
        stale_cutoff = _utc_before(PRESENCE_STALE_AFTER_SECONDS)
        with self._connect() as conn:
            cur = conn.cursor()
            if subject_slug:
                cur.execute(
                    self._sql('SELECT * FROM agent_presence WHERE subject_slug = ? ORDER BY last_heartbeat_at DESC'),
                    (subject_slug,),
                )
            else:
                cur.execute('SELECT * FROM agent_presence ORDER BY last_heartbeat_at DESC')
            rows = self._fetchall_dicts(cur)
        for row in rows:
            row['is_stale'] = str(row.get('last_heartbeat_at') or '') < stale_cutoff
            row['effective_status'] = 'OFFLINE' if row['is_stale'] else row.get('status', 'IDLE')
        return rows

    # ------------------------------------------------------------------
    # Live event bus (broadcast onto /api/v2/events/stream)
    # ------------------------------------------------------------------
    def broadcast_event(
        self,
        event_kind: str,
        subject_slug: str = '',
        step: str = '',
        detail: str = '',
        agent_name: str = '',
    ) -> Optional[Dict[str, Any]]:
        """Append one event to the global SSE feed; never raises into the caller."""
        try:
            if not self.get_job(SYSTEM_EVENTS_JOB_ID):
                self.create_job(
                    subject_slug='',
                    job_type='system:events',
                    message='Studio live event bus',
                    acquire_lock=False,
                    job_id=SYSTEM_EVENTS_JOB_ID,
                )
            return self.emit_job_event(
                job_id=SYSTEM_EVENTS_JOB_ID,
                subject_slug=subject_slug,
                step=step,
                substep=str(event_kind),
                status='RUNNING',
                agent_name=agent_name,
                detail=detail,
            )
        except Exception:
            return None

    # ------------------------------------------------------------------
    # Work Inbox
    # ------------------------------------------------------------------
    def create_work_item(
        self,
        subject_slug: str,
        task_type: str,
        target_type: str,
        target_id: str = '',
        selected_text: str = '',
        owner_note: str = '',
        assigned_agent: str = 'auto',
    ) -> Dict[str, Any]:
        from db_store import validate_subject_slug

        clean_slug = validate_subject_slug(subject_slug)
        clean_task = str(task_type or '').strip().upper()
        clean_target = str(target_type or '').strip().lower()
        if clean_task not in VALID_TASK_TYPES:
            raise ValueError(f'Invalid task_type: {task_type!r}')
        if clean_target not in VALID_TARGET_TYPES:
            raise ValueError(f'Invalid target_type: {target_type!r}')
        item_id = f'wi_{uuid.uuid4().hex[:12]}'
        now = _now_utc()
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                self._sql(
                    """
                    INSERT INTO work_inbox (
                        id, subject_slug, task_type, target_type, target_id, selected_text,
                        owner_note, assigned_agent, status, claimed_by, result_summary,
                        changed_files_json, created_at, updated_at, resolved_at
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'OPEN', '', '', '[]', ?, ?, '')
                    """
                ),
                (
                    item_id, clean_slug, clean_task, clean_target, str(target_id or ''),
                    str(selected_text or ''), str(owner_note or ''),
                    str(assigned_agent or 'auto'), now, now,
                ),
            )
        return self.get_work_item(item_id)

    def get_work_item(self, item_id: str) -> Dict[str, Any]:
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(self._sql('SELECT * FROM work_inbox WHERE id = ?'), (str(item_id),))
            rows = self._fetchall_dicts(cur)
        if not rows:
            raise KeyError(f'Work item not found: {item_id}')
        row = rows[0]
        row['changed_files'] = _loads(row.get('changed_files_json'), [])
        return row

    def list_work_inbox(self, subject_slug: Optional[str] = None, status: Optional[str] = None) -> List[Dict[str, Any]]:
        where: List[str] = []
        params: List[Any] = []
        if subject_slug:
            where.append('subject_slug = ?')
            params.append(subject_slug)
        if status:
            clean_status = str(status).strip().upper()
            if clean_status not in VALID_INBOX_STATUSES:
                raise ValueError(f'Invalid inbox status: {status!r}')
            where.append('status = ?')
            params.append(clean_status)
        clause = ('WHERE ' + ' AND '.join(where)) if where else ''
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(self._sql(f'SELECT * FROM work_inbox {clause} ORDER BY created_at ASC'), tuple(params))
            rows = self._fetchall_dicts(cur)
        for row in rows:
            row['changed_files'] = _loads(row.get('changed_files_json'), [])
        return rows

    def claim_work_item(self, item_id: str, agent_name: str, ttl_seconds: int = 900) -> Dict[str, Any]:
        agent = str(agent_name or '').strip()
        if not agent:
            raise ValueError('agent_name is required to claim a work item')
        item = self.get_work_item(item_id)
        if item['status'] != 'OPEN':
            return {'claimed': False, 'conflict': True, 'id': item['id'], 'status': item['status'], 'claimed_by': item.get('claimed_by', '')}
        lock = self.claim_lock(
            resource_id=f'work_inbox:{item["id"]}',
            owner_agent=agent,
            ttl_seconds=ttl_seconds,
            lock_kind='work_item',
            subject_slug=item['subject_slug'],
        )
        if not lock.get('acquired'):
            return {'claimed': False, 'conflict': True, 'id': item['id'], 'status': item['status'], 'lock': lock}
        now = _now_utc()
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                self._sql("UPDATE work_inbox SET status = 'CLAIMED', claimed_by = ?, updated_at = ? WHERE id = ? AND status = 'OPEN'"),
                (agent, now, item['id']),
            )
            updated = cur.rowcount
        if not updated:
            self.release_lock(f'work_inbox:{item["id"]}', owner_agent=agent)
            fresh = self.get_work_item(item['id'])
            return {'claimed': False, 'conflict': True, 'id': fresh['id'], 'status': fresh['status'], 'claimed_by': fresh.get('claimed_by', '')}
        return {'claimed': True, 'conflict': False, 'id': item['id'], 'claimed_by': agent, 'lock': lock, 'item': self.get_work_item(item['id'])}

    def start_work_item(self, item_id: str, agent_name: str) -> Dict[str, Any]:
        agent = str(agent_name or '').strip()
        now = _now_utc()
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                self._sql("UPDATE work_inbox SET status = 'IN_PROGRESS', updated_at = ? WHERE id = ? AND claimed_by = ? AND status = 'CLAIMED'"),
                (now, str(item_id), agent),
            )
            updated = cur.rowcount
        if not updated:
            item = self.get_work_item(item_id)
            return {'started': False, 'id': item['id'], 'status': item['status'], 'claimed_by': item.get('claimed_by', '')}
        return {'started': True, 'item': self.get_work_item(item_id)}

    def complete_work_item(
        self,
        item_id: str,
        agent_name: str,
        result_summary: str,
        changed_files: Optional[List[str]] = None,
    ) -> Dict[str, Any]:
        agent = str(agent_name or '').strip()
        if not str(result_summary or '').strip():
            raise ValueError('result_summary is required to complete a work item')
        now = _now_utc()
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                self._sql(
                    """
                    UPDATE work_inbox
                    SET status = 'DONE', result_summary = ?, changed_files_json = ?, updated_at = ?, resolved_at = ?
                    WHERE id = ? AND claimed_by = ? AND status IN ('CLAIMED', 'IN_PROGRESS')
                    """
                ),
                (str(result_summary), _dumps(list(changed_files or [])), now, now, str(item_id), agent),
            )
            updated = cur.rowcount
        self.release_lock(f'work_inbox:{item_id}', owner_agent=agent)
        if not updated:
            item = self.get_work_item(item_id)
            return {'completed': False, 'id': item['id'], 'status': item['status'], 'claimed_by': item.get('claimed_by', '')}
        return {'completed': True, 'item': self.get_work_item(item_id)}

    def verify_work_item(self, item_id: str, owner_name: str, action: str = 'VERIFY', note: str = '') -> Dict[str, Any]:
        owner = str(owner_name or '').strip()
        if not owner:
            raise ValueError('owner_name is required')
        clean_action = str(action or 'VERIFY').strip().upper()
        if clean_action not in ('VERIFY', 'DISMISS'):
            raise ValueError(f'Invalid verify action: {action!r}')
        target_status = 'VERIFIED' if clean_action == 'VERIFY' else 'DISMISSED'
        item = self.get_work_item(item_id)
        if item['status'] not in ('DONE', 'OPEN', 'CLAIMED', 'IN_PROGRESS'):
            return {'verified': False, 'id': item['id'], 'status': item['status']}
        now = _now_utc()
        summary = item.get('result_summary', '')
        if note:
            summary = (summary + ' | Owner note: ' + str(note)).strip(' |')
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                self._sql('UPDATE work_inbox SET status = ?, result_summary = ?, updated_at = ?, resolved_at = ? WHERE id = ?'),
                (target_status, summary, now, now, item['id']),
            )
        if item.get('claimed_by'):
            self.release_lock(f'work_inbox:{item["id"]}', owner_agent=item['claimed_by'])
        return {'verified': clean_action == 'VERIFY', 'item': self.get_work_item(item['id'])}

    # ------------------------------------------------------------------
    # 30-Day smart auto-cleanup (disposable noise only)
    # ------------------------------------------------------------------
    def prune_expired_data(self, retention_days: int = 30, dry_run: bool = False) -> Dict[str, Any]:
        """Delete only rows older than retention_days from disposable tables.

        Never touches approved book chapters, human_locked edits, signoff_ledger,
        story seeds, OPEN quarantine tickets, or verified media/SVGs: those tables
        are not in the plan below. Terminal work_inbox rows and resolved
        suggestions are only removed once resolved past the cutoff.
        """
        days = max(1, int(retention_days))
        cutoff = _utc_before(days * 86400)
        now = _now_utc()
        terminal = "('DONE', 'VERIFIED', 'DISMISSED')"
        plans = [
            ('job_events', 'DELETE FROM job_events WHERE created_at < ?', (cutoff,)),
            ('agent_presence', 'DELETE FROM agent_presence WHERE last_heartbeat_at < ?', (cutoff,)),
            (
                'work_inbox',
                f"DELETE FROM work_inbox WHERE status IN {terminal} AND COALESCE(NULLIF(resolved_at, ''), updated_at) < ?",
                (cutoff,),
            ),
            (
                'suggestions',
                "DELETE FROM suggestions WHERE status IN ('APPLIED', 'DISMISSED') AND COALESCE(NULLIF(resolved_at, ''), created_at) < ?",
                (cutoff,),
            ),
            ('active_locks', 'DELETE FROM active_locks WHERE expires_at <= ?', (now,)),
        ]
        counts: Dict[str, int] = {}
        with self._connect() as conn:
            cur = conn.cursor()
            for name, sql, params in plans:
                if dry_run:
                    select_sql = sql.replace('DELETE FROM', 'SELECT COUNT(*) AS n FROM', 1)
                    cur.execute(self._sql(select_sql), params)
                    rows = self._fetchall_dicts(cur)
                    counts[name] = int((rows[0].get('n') if rows else 0) or 0)
                else:
                    cur.execute(self._sql(sql), params)
                    counts[name] = int(cur.rowcount or 0)
        return {
            'ok': True,
            'dry_run': bool(dry_run),
            'retention_days': days,
            'cutoff': cutoff,
            'pruned': counts,
            'total': sum(counts.values()),
        }
