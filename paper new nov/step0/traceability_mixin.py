"""Traceability, Allure, blueprints, notifications, registry and settings for FactoryDBStore.

Implements Migration 004 tables:
- user_stories, ai_trace_logs (Feature -> User Story -> AC -> Questions / Thought / Did)
- allure_test_runs, allure_test_cases (per-test AI test-design thought linked to AC ids)
- step_blueprints (Image, SVG >= 12px / 9pt floor, Writing blueprints + AI thought vs delivered)
- notifications (DB-derived alerts with exact deep-link targets)
- skills_mcp_registry (internal_enabled for CrewAI, external_enabled for coding-agent prompts)
- studio_settings (key/value JSON: publisher, logo, ai disclosure, model route, guardrails)

No demo rows are ever seeded. Every read returns what the DB or the real
artifacts on disk actually hold.
"""

from __future__ import annotations

import hashlib
import json
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Union

VALID_NOTIFICATION_SEVERITIES = frozenset({'error', 'owner', 'running', 'info'})
VALID_STORY_STATUSES = frozenset({'verified', 'needs_owner', 'in_progress'})
VALID_REGISTRY_KINDS = frozenset({'skill', 'mcp'})
OWNER_GATE_STEPS = {
    'step0_accept': 'step0',
    'step1_accept_toc': 'step1',
    'pilot_calibration': 'step2',
    'step5_signoff': 'step5',
}
SVG_FONT_FLOOR_PX = 12

DEFAULT_SETTINGS: Dict[str, Any] = {
    'publisher_name': 'Sinha Family',
    'logo_svg_path': '',
    'ai_disclosure_footer': 'AI-assisted editorial work, reviewed by the Owner.',
    'model_route': 'auto',
    'capture_ai_thinking': True,
    'svg_font_floor': SVG_FONT_FLOOR_PX,
    'zero_dash_rule': True,
    'teaching_standard_strict': True,
    'drive_sync_dry_run': True,
}


def _utc_now() -> str:
    return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def _dumps(obj: Any) -> str:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True)


def _loads(raw: Any, default: Any) -> Any:
    if isinstance(raw, (dict, list)):
        return raw
    if not raw:
        return default
    try:
        return json.loads(raw)
    except (TypeError, json.JSONDecodeError):
        return default


class TraceabilityMixin:
    # ------------------------------------------------------------------
    # studio_settings
    # ------------------------------------------------------------------
    def list_studio_settings(self) -> Dict[str, Any]:
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute('SELECT key, value_json, updated_at FROM studio_settings ORDER BY key')
            rows = self._fetchall_dicts(cur)
        values = dict(DEFAULT_SETTINGS)
        updated: Dict[str, str] = {}
        for row in rows:
            values[row['key']] = _loads(row['value_json'], None)
            updated[row['key']] = row['updated_at']
        return {'settings': values, 'updated_at': updated}

    def put_studio_settings(self, updates: Dict[str, Any]) -> Dict[str, Any]:
        now = _utc_now()
        with self._connect() as conn:
            cur = conn.cursor()
            for key, value in (updates or {}).items():
                clean_key = str(key).strip()
                if not clean_key:
                    continue
                cur.execute(
                    self._sql(
                        'INSERT INTO studio_settings (key, value_json, updated_at) VALUES (?, ?, ?) '
                        'ON CONFLICT(key) DO UPDATE SET value_json = excluded.value_json, '
                        'updated_at = excluded.updated_at'
                    ),
                    (clean_key, _dumps(value), now),
                )
        return self.list_studio_settings()

    # ------------------------------------------------------------------
    # skills_mcp_registry
    # ------------------------------------------------------------------
    def list_registry(self, kind: Optional[str] = None) -> List[Dict[str, Any]]:
        with self._connect() as conn:
            cur = conn.cursor()
            if kind:
                cur.execute(self._sql('SELECT * FROM skills_mcp_registry WHERE kind = ? ORDER BY name'), (kind,))
            else:
                cur.execute('SELECT * FROM skills_mcp_registry ORDER BY kind, name')
            rows = self._fetchall_dicts(cur)
        for row in rows:
            row['internal_enabled'] = bool(row['internal_enabled'])
            row['external_enabled'] = bool(row['external_enabled'])
            row['config'] = _loads(row.get('config_json'), {})
        return rows

    def upsert_registry_entry(self, entry: Dict[str, Any]) -> Dict[str, Any]:
        kind = str(entry.get('kind') or 'skill').strip().lower()
        if kind not in VALID_REGISTRY_KINDS:
            raise ValueError('kind must be skill or mcp')
        name = str(entry.get('name') or '').strip()
        if not name:
            raise ValueError('name is required')
        entry_id = str(entry.get('id') or ('%s:%s' % (kind, name.lower().replace(' ', '-'))))
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                self._sql(
                    'INSERT INTO skills_mcp_registry '
                    '(id, kind, name, description, connection_status, internal_enabled, external_enabled, config_json) '
                    'VALUES (?, ?, ?, ?, ?, ?, ?, ?) '
                    'ON CONFLICT(id) DO UPDATE SET kind = excluded.kind, name = excluded.name, '
                    'description = excluded.description, connection_status = excluded.connection_status, '
                    'internal_enabled = excluded.internal_enabled, external_enabled = excluded.external_enabled, '
                    'config_json = excluded.config_json'
                ),
                (
                    entry_id, kind, name,
                    str(entry.get('description') or ''),
                    str(entry.get('connection_status') or 'available'),
                    1 if entry.get('internal_enabled', True) else 0,
                    1 if entry.get('external_enabled', True) else 0,
                    _dumps(entry.get('config') or {}),
                ),
            )
        return next((r for r in self.list_registry() if r['id'] == entry_id), {'id': entry_id})

    def update_registry_entry(self, entry_id: str, updates: Dict[str, Any]) -> Dict[str, Any]:
        current = next((r for r in self.list_registry() if r['id'] == entry_id), None)
        if current is None:
            raise KeyError('Unknown registry id: ' + str(entry_id))
        merged = dict(current)
        merged.update({k: v for k, v in (updates or {}).items() if v is not None})
        merged['id'] = entry_id
        return self.upsert_registry_entry(merged)

    # ------------------------------------------------------------------
    # notifications
    # ------------------------------------------------------------------
    def insert_notification(self, item: Dict[str, Any]) -> Dict[str, Any]:
        severity = str(item.get('severity') or 'info').lower()
        if severity not in VALID_NOTIFICATION_SEVERITIES:
            severity = 'info'
        notif_id = str(item.get('id') or ('ntf_' + uuid.uuid4().hex[:12]))
        now = str(item.get('created_at') or _utc_now())
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                self._sql(
                    'INSERT INTO notifications '
                    '(id, severity, subject_slug, target_step, target_report_mode, target_story_id, '
                    'title, detail, action_label, is_read, created_at) '
                    'VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?) '
                    'ON CONFLICT(id) DO UPDATE SET severity = excluded.severity, title = excluded.title, '
                    'detail = excluded.detail, action_label = excluded.action_label'
                ),
                (
                    notif_id, severity, str(item.get('subject_slug') or ''),
                    str(item.get('target_step') or ''), str(item.get('target_report_mode') or ''),
                    str(item.get('target_story_id') or ''), str(item.get('title') or ''),
                    str(item.get('detail') or ''), str(item.get('action_label') or ''),
                    1 if item.get('is_read') else 0, now,
                ),
            )
        return self.get_notification(notif_id) or {}

    def get_notification(self, notif_id: str) -> Optional[Dict[str, Any]]:
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(self._sql('SELECT * FROM notifications WHERE id = ?'), (str(notif_id),))
            rows = self._fetchall_dicts(cur)
        if not rows:
            return None
        row = rows[0]
        row['is_read'] = bool(row['is_read'])
        return row

    def list_notifications(self, unread_only: bool = False, limit: int = 100) -> List[Dict[str, Any]]:
        capped = max(1, min(500, int(limit)))
        with self._connect() as conn:
            cur = conn.cursor()
            if unread_only:
                cur.execute(self._sql('SELECT * FROM notifications WHERE is_read = 0 ORDER BY created_at DESC LIMIT ?'),
                            (capped,))
            else:
                cur.execute(self._sql('SELECT * FROM notifications ORDER BY created_at DESC LIMIT ?'), (capped,))
            rows = self._fetchall_dicts(cur)
        for row in rows:
            row['is_read'] = bool(row['is_read'])
        return rows

    def mark_notification_read(self, notif_id: str, is_read: bool = True) -> Dict[str, Any]:
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(self._sql('UPDATE notifications SET is_read = ? WHERE id = ?'),
                        (1 if is_read else 0, str(notif_id)))
            if cur.rowcount == 0:
                raise KeyError('Unknown notification id: ' + str(notif_id))
        return self.get_notification(notif_id) or {}

    def clear_system_notifications(self) -> None:
        """Remove only auto-derived notifications (those with the sys_ prefix)."""
        with self._connect() as conn:
            conn.cursor().execute("DELETE FROM notifications WHERE id LIKE 'sys_%'")

    # ------------------------------------------------------------------
    # Blueprints (written by real agents through the API) + planned/delivered
    # ------------------------------------------------------------------
    def upsert_blueprint(self, subject_slug: str, step_id: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        now = _utc_now()
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                self._sql(
                    'INSERT INTO step_blueprints '
                    '(subject_slug, step_id, image_blueprint, svg_blueprint, writing_blueprint, '
                    'ai_thought, ai_delivered, updated_at) '
                    'VALUES (?, ?, ?, ?, ?, ?, ?, ?) '
                    'ON CONFLICT(subject_slug, step_id) DO UPDATE SET '
                    'image_blueprint = excluded.image_blueprint, svg_blueprint = excluded.svg_blueprint, '
                    'writing_blueprint = excluded.writing_blueprint, ai_thought = excluded.ai_thought, '
                    'ai_delivered = excluded.ai_delivered, updated_at = excluded.updated_at'
                ),
                (
                    subject_slug, step_id,
                    str(payload.get('image_blueprint') or ''),
                    str(payload.get('svg_blueprint') or ''),
                    str(payload.get('writing_blueprint') or ''),
                    str(payload.get('ai_thought') or ''),
                    str(payload.get('ai_delivered') or ''),
                    now,
                ),
            )
        return self.get_blueprint(subject_slug, step_id) or {}

    def get_blueprint(self, subject_slug: str, step_id: str) -> Optional[Dict[str, Any]]:
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                self._sql('SELECT * FROM step_blueprints WHERE subject_slug = ? AND step_id = ?'),
                (subject_slug, step_id),
            )
            rows = self._fetchall_dicts(cur)
        return rows[0] if rows else None

    # ------------------------------------------------------------------
    # Allure ingestion from real result files
    # ------------------------------------------------------------------
    def import_allure_results(self, results_dir: Union[str, Path], subject_slug: str = '',
                              story_id: str = '', step_id: str = '') -> Dict[str, Any]:
        folder = Path(results_dir)
        if not folder.is_dir():
            raise ValueError('Not a directory: ' + str(folder))
        files = sorted(folder.glob('*-result.json'))
        run_id = 'run_' + hashlib.sha256(
            (str(folder.resolve()) + '|' + str(len(files))).encode('utf-8')
        ).hexdigest()[:12]
        now = _utc_now()
        passed = failed = skipped = 0
        duration = 0
        cases: List[Dict[str, Any]] = []
        for path in files:
            try:
                data = json.loads(path.read_text(encoding='utf-8'))
            except (OSError, json.JSONDecodeError):
                continue
            status = str(data.get('status') or 'unknown')
            start = int(data.get('start') or 0)
            stop = int(data.get('stop') or 0)
            ms = max(0, stop - start)
            duration += ms
            if status == 'passed':
                passed += 1
            elif status in ('failed', 'broken'):
                failed += 1
            elif status == 'skipped':
                skipped += 1
            labels = {l.get('name'): l.get('value') for l in data.get('labels') or [] if isinstance(l, dict)}
            failure = ''
            if status in ('failed', 'broken'):
                failure = str(data.get('statusDetails', {}).get('message') or '')[:2000]
            cases.append({
                'case_id': run_id + '::' + str(data.get('uuid') or path.stem),
                'linked_ac_id': str(labels.get('ac_id') or ''),
                'name': str(data.get('fullName') or data.get('name') or path.stem),
                'status': status,
                'duration_ms': ms,
                'ai_thought_test_design': str(labels.get('ai_thought') or ''),
                'failure_detail': failure,
            })
        self._store_allure_run(run_id, subject_slug, story_id, step_id, folder, passed, failed,
                               skipped, duration, now, cases)
        return {
            'run_id': run_id,
            'results_dir': str(folder),
            'files': len(files),
            'passed': passed,
            'failed': failed,
            'skipped': skipped,
            'duration_ms': duration,
        }

    def _store_allure_run(self, run_id: str, subject_slug: str, story_id: str, step_id: str,
                          folder: Path, passed: int, failed: int, skipped: int, duration: int,
                          now: str, cases: List[Dict[str, Any]]) -> None:
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                self._sql(
                    'INSERT INTO allure_test_runs '
                    '(run_id, subject_slug, story_id, step_id, suite_name, passed, failed, skipped, '
                    'duration_ms, allure_report_path, created_at) '
                    'VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?) '
                    'ON CONFLICT(run_id) DO UPDATE SET passed = excluded.passed, failed = excluded.failed, '
                    'skipped = excluded.skipped, duration_ms = excluded.duration_ms, '
                    'allure_report_path = excluded.allure_report_path'
                ),
                (run_id, subject_slug, story_id, step_id, folder.name, passed, failed, skipped,
                 duration, str(folder), now),
            )
            for case in cases:
                cur.execute(
                    self._sql(
                        'INSERT INTO allure_test_cases '
                        '(case_id, run_id, linked_ac_id, name, status, duration_ms, '
                        'ai_thought_test_design, failure_detail) '
                        'VALUES (?, ?, ?, ?, ?, ?, ?, ?) '
                        'ON CONFLICT(case_id) DO UPDATE SET status = excluded.status, '
                        'duration_ms = excluded.duration_ms, failure_detail = excluded.failure_detail'
                    ),
                    (case['case_id'], run_id, case['linked_ac_id'], case['name'],
                     case['status'], case['duration_ms'], case['ai_thought_test_design'],
                     case['failure_detail']),
                )

    def list_allure_runs(self, subject_slug: str = '', step_id: str = '') -> List[Dict[str, Any]]:
        clauses: List[str] = []
        params: List[Any] = []
        if subject_slug:
            clauses.append('subject_slug = ?')
            params.append(subject_slug)
        if step_id:
            clauses.append('step_id = ?')
            params.append(step_id)
        where = (' WHERE ' + ' AND '.join(clauses)) if clauses else ''
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(self._sql('SELECT * FROM allure_test_runs' + where + ' ORDER BY created_at DESC LIMIT 50'),
                        params)
            runs = self._fetchall_dicts(cur)
            for run in runs:
                cur.execute(self._sql('SELECT * FROM allure_test_cases WHERE run_id = ? ORDER BY name'),
                            (run['run_id'],))
                run['cases'] = self._fetchall_dicts(cur)
        return runs

    # ------------------------------------------------------------------
    # Traceability: Feature -> User Story -> AC -> trace -> Allure -> diff
    # ------------------------------------------------------------------
    def upsert_user_story(self, story: Dict[str, Any]) -> Dict[str, Any]:
        status = str(story.get('status') or 'in_progress')
        if status not in VALID_STORY_STATUSES:
            raise ValueError('status must be verified, needs_owner or in_progress')
        story_id = str(story.get('story_id') or '').strip()
        if not story_id:
            raise ValueError('story_id is required')
        now = _utc_now()
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                self._sql(
                    'INSERT INTO user_stories '
                    '(story_id, subject_slug, feature_id, feature_name, step_id, title, status, '
                    'acceptance_criteria_json, planned_vs_delivered_json, updated_at) '
                    'VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?) '
                    'ON CONFLICT(story_id) DO UPDATE SET subject_slug = excluded.subject_slug, '
                    'feature_id = excluded.feature_id, feature_name = excluded.feature_name, '
                    'step_id = excluded.step_id, title = excluded.title, status = excluded.status, '
                    'acceptance_criteria_json = excluded.acceptance_criteria_json, '
                    'planned_vs_delivered_json = excluded.planned_vs_delivered_json, '
                    'updated_at = excluded.updated_at'
                ),
                (
                    story_id, str(story.get('subject_slug') or ''),
                    str(story.get('feature_id') or ''), str(story.get('feature_name') or ''),
                    str(story.get('step_id') or ''), str(story.get('title') or story_id), status,
                    _dumps(story.get('acceptance_criteria') or []),
                    _dumps(story.get('planned_vs_delivered') or {}), now,
                ),
            )
        return self.get_user_story(story_id) or {}

    def get_user_story(self, story_id: str) -> Optional[Dict[str, Any]]:
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(self._sql('SELECT * FROM user_stories WHERE story_id = ?'), (story_id,))
            rows = self._fetchall_dicts(cur)
        if not rows:
            return None
        row = rows[0]
        row['acceptance_criteria'] = _loads(row.pop('acceptance_criteria_json', '[]'), [])
        row['planned_vs_delivered'] = _loads(row.pop('planned_vs_delivered_json', '{}'), {})
        return row

    def append_ai_trace(self, trace: Dict[str, Any]) -> Dict[str, Any]:
        trace_id = str(trace.get('id') or ('trc_' + uuid.uuid4().hex[:12]))
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                self._sql(
                    'INSERT INTO ai_trace_logs '
                    '(id, subject_slug, story_id, step_id, questions_asked_json, '
                    'ai_thought_before, ai_did_summary, created_at) '
                    'VALUES (?, ?, ?, ?, ?, ?, ?, ?) ON CONFLICT(id) DO NOTHING'
                ),
                (trace_id, str(trace.get('subject_slug') or ''), str(trace.get('story_id') or ''),
                 str(trace.get('step_id') or ''), _dumps(trace.get('questions_asked') or []),
                 str(trace.get('ai_thought_before') or ''), str(trace.get('ai_did_summary') or ''),
                 _utc_now()),
            )
        return {'id': trace_id}

    def traceability_report(self, subject_slug: str) -> Dict[str, Any]:
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                self._sql('SELECT * FROM user_stories WHERE subject_slug = ? ORDER BY feature_id, story_id'),
                (subject_slug,),
            )
            story_rows = self._fetchall_dicts(cur)
            cur.execute(self._sql('SELECT * FROM ai_trace_logs WHERE subject_slug = ? ORDER BY created_at'),
                        (subject_slug,))
            trace_rows = self._fetchall_dicts(cur)
        features: Dict[str, Dict[str, Any]] = {}
        for row in story_rows:
            row['acceptance_criteria'] = _loads(row.pop('acceptance_criteria_json', '[]'), [])
            row['planned_vs_delivered'] = _loads(row.pop('planned_vs_delivered_json', '{}'), {})
            traces = [t for t in trace_rows if t.get('story_id') == row['story_id']]
            row['questions_asked'] = [q for t in traces for q in _loads(t.get('questions_asked_json'), [])]
            row['ai_thought_before'] = [t.get('ai_thought_before') for t in traces if t.get('ai_thought_before')]
            row['ai_did_summary'] = [t.get('ai_did_summary') for t in traces if t.get('ai_did_summary')]
            feature = features.setdefault(
                row['feature_id'] or 'unassigned',
                {'feature_id': row['feature_id'] or 'unassigned',
                 'feature_name': row['feature_name'] or 'Unassigned', 'stories': []},
            )
            feature['stories'].append(row)
        return {
            'ok': True,
            'subject': subject_slug,
            'features': list(features.values()),
            'story_count': len(story_rows),
            'allure_runs': self.list_allure_runs(subject_slug=subject_slug),
        }
