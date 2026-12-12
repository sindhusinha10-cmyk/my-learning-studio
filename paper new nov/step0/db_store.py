"""Single-active-DB repository for MPPSC/UPSC Learning Studio & Book Factory.

Architectural guarantees (Spec-Kit 003 + Spec 05):
1. Single active database per environment (never dual-write):
   - Uses SQLite WAL (runtime/factory.db) by default for sub-5ms local speed.
   - Connects directly to Neon Postgres when NEON_DATABASE_URL / DATABASE_URL is set.
2. Atomic 3-report persistence via record_step_bundle():
   - Persists implementation, testing, and validation together in one transaction,
     cryptographically bound to input_sha256 + output_sha256, and mirrors one
     canonical JSON folder (work/subjects/<slug>/reports/<step>/).
3. Concurrency locks & zombie-job crash recovery:
   - Per-(subject, step) mutex locks via active_locks (parallel subjects allowed;
     duplicate mutating (subject, step) raises JobLockConflictError -> HTTP 409).
   - Boot-time recover_interrupted_jobs() flips stale RUNNING jobs to INTERRUPTED.
4. Upstream linked_subjects fan-out & universal domain_profile:
   - subjects.domain_profile ('exam_psc' | 'technical' | 'general')
   - flag_linked_subjects_for_rebuild() sets sync_status = 'NEEDS_DELTA_REBUILD'
     and marks downstream steps STALE.
5. Strict manual-only Owner gates & hardening invariants:
   - Owner gates never auto-accept; strict slug regex; repo-relative POSIX paths.
"""

from __future__ import annotations

import json
import os
import re
import sqlite3
import uuid
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Union

from control_plane_mixin import ControlPlaneMixin
from presence_and_inbox_mixin import PresenceAndInboxMixin
from traceability_mixin import TraceabilityMixin

SLUG_RE = re.compile(r'^[a-z0-9][a-z0-9_-]{0,63}$')
VALID_STEPS = frozenset({'step0', 'step1', 'step2', 'step3', 'step4', 'step5'})
VALID_REPORT_KINDS = ('implementation', 'testing', 'validation')
VALID_GATES = frozenset({'step0_accept', 'step1_accept_toc', 'pilot_calibration', 'step5_signoff'})
VALID_GATE_STATUSES = frozenset({'PENDING_M4_REVIEW', 'ACCEPTED', 'REJECTED'})
VALID_DOMAIN_PROFILES = frozenset({'exam_psc', 'technical', 'general', 'current_affairs'})

DEFAULT_MIGRATION_PATH = Path(__file__).resolve().parents[2] / 'db' / 'migrations' / '002_unified_factory.sql'
DEFAULT_MIGRATION_003_PATH = Path(__file__).resolve().parents[2] / 'db' / 'migrations' / '003_control_plane_and_media.sql'
DEFAULT_MIGRATION_004_PATH = Path(__file__).resolve().parents[2] / 'db' / 'migrations' / '004_traceability_vault_notifications.sql'
DEFAULT_MIGRATION_005_PATH = Path(__file__).resolve().parents[2] / 'db' / 'migrations' / '005_work_inbox_and_presence.sql'
SECRETS_ENV_FILENAME = 'secrets.env'
_SECRETS_ENV_LOADED: set = set()


def parse_secrets_env(text: str) -> Dict[str, str]:
    """Parse KEY=VALUE lines (comments, blanks, optional export/quotes) into a dict."""
    out: Dict[str, str] = {}
    for line in str(text or '').splitlines():
        raw = line.strip()
        if not raw or raw.startswith('#') or '=' not in raw:
            continue
        key, _, value = raw.partition('=')
        key = key.strip()
        if key.startswith('export '):
            key = key[len('export '):].strip()
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in ('"', "'"):
            value = value[1:-1]
        if key:
            out[key] = value
    return out


def load_secrets_env(repo_root: Union[str, Path, None] = None) -> Dict[str, str]:
    """Load per-PC secrets.env once per process without overriding real env vars.

    Search order: $STUDIO_SECRETS_ENV, <repo_root>/secrets.env,
    <repo_root>/paper new nov/runtime/secrets.env. Missing file is a clean no-op,
    so an empty NEON_DATABASE_URL falls back to local SQLite WAL factory.db.
    """
    if repo_root is not None:
        candidates = [Path(repo_root) / SECRETS_ENV_FILENAME]
    else:
        here = Path(__file__).resolve()
        repo = here.parents[3]
        candidates = [repo / SECRETS_ENV_FILENAME, repo / 'paper new nov' / 'runtime' / SECRETS_ENV_FILENAME]
    override = (os.environ.get('STUDIO_SECRETS_ENV') or '').strip()
    if override:
        candidates.insert(0, Path(override))
    loaded: Dict[str, str] = {}
    for path in candidates:
        key = str(path.resolve())
        if key in _SECRETS_ENV_LOADED or not path.is_file():
            continue
        _SECRETS_ENV_LOADED.add(key)
        for k, v in parse_secrets_env(path.read_text(encoding='utf-8', errors='ignore')).items():
            if not os.environ.get(k):
                os.environ[k] = v
                loaded[k] = v
    return loaded


class JobLockConflictError(RuntimeError):
    """Raised when a mutating job is already active on the same (subject, step)."""


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def parse_utc(ts: str) -> datetime:
    return datetime.strptime(ts, '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=timezone.utc)


def validate_subject_slug(slug: str) -> str:
    val = str(slug or '').strip()
    if not SLUG_RE.match(val):
        raise ValueError(f'Invalid subject slug: {slug!r}')
    return val


def to_repo_relative_posix(path_val: Union[str, Path], repo_root: Union[str, Path]) -> str:
    """Normalize any path into a clean repo-relative POSIX path with no host prefix."""
    raw = str(path_val or '').strip()
    if not raw:
        return ''
    root = Path(repo_root).resolve()
    raw_norm = raw.replace('\\', '/')
    if raw_norm.startswith('/working_dir/') or re.match(r'^[A-Za-z]:/', raw_norm):
        p = Path(raw)
        try:
            rel = p.resolve().relative_to(root)
            return rel.as_posix()
        except Exception:
            for anchor in ('work/subjects/', 'paper new nov/', 'db/', 'tools/'):
                idx = raw_norm.lower().find(anchor)
                if idx != -1:
                    return raw_norm[idx:]
            raise ValueError(f'Absolute host path outside repo root is forbidden: {raw}')
    if raw_norm.startswith('/'):
        p = Path(raw_norm)
        try:
            return p.resolve().relative_to(root).as_posix()
        except Exception:
            raise ValueError(f'Absolute path outside repo root is forbidden: {raw}')
    return raw_norm.lstrip('./')


def _json_dumps(obj: Any) -> str:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True)


def _json_loads(raw: Any, default: Any) -> Any:
    if raw is None or raw == '':
        return default
    if isinstance(raw, (dict, list)):
        return raw
    try:
        return json.loads(raw)
    except Exception:
        return default


def _step_report_view(step: str, kind: str, row: Optional[Dict[str, Any]], repo_root: Any = None) -> Optional[Dict[str, Any]]:
    """DB report row plus the canonical file's per-check rows, so the Step Report
    Bar can show a real check breakdown. The file is the same one the gate reads;
    its checks are added only when the row does not already carry them."""
    if not row:
        return None
    view = dict(row)
    payload = view.get('payload')
    if isinstance(payload, dict) and not view.get('checks'):
        checks = payload.get('checks')
        if isinstance(checks, list):
            view['checks'] = checks
    if view.get('checks') or repo_root is None:
        return view
    try:
        from subject_reports import read_report
        report = read_report(Path(repo_root), step, kind, str(view.get('subject_slug') or ''))
    except Exception:
        report = None
    if isinstance(report, dict):
        checks = report.get('checks')
        if isinstance(checks, list):
            view['checks'] = checks
        if not view.get('counts') and isinstance(report.get('counts'), dict):
            view['counts'] = report['counts']
    return view


DRIVE_SYNC_HINTS = (
    'google drive',
    'googledrive',
    'my drive',
    'gdrive',
    'drivefs',
    'onedrive',
)


def _assert_not_in_drive_sync(path: Union[str, Path]) -> None:
    """Refuse SQLite boot when the DB file sits inside a live cloud-sync folder.

    SQLite WAL sidecar files (-wal/-shm) corrupt or wedge under Google Drive
    for Desktop / OneDrive Files-On-Demand sync. Postgres backends have no
    local file and never call this. Set FACTORY_ALLOW_DRIVE_SYNC=1 to override.
    """
    if (os.environ.get('FACTORY_ALLOW_DRIVE_SYNC') or '').strip().lower() in ('1', 'true'):
        return
    resolved = Path(path).resolve()
    lowered_full = str(resolved).lower()
    lowered_parts = [part.lower() for part in resolved.parts]
    matched = next(
        (
            hint
            for hint in DRIVE_SYNC_HINTS
            if hint in lowered_full or any(hint in part for part in lowered_parts)
        ),
        None,
    )
    if matched:
        raise RuntimeError(
            f"Refusing to start: SQLite database path is inside a cloud sync folder "
            f"(matched hint '{matched}'): {resolved}. "
            f"SQLite WAL files corrupt under Drive/OneDrive sync. "
            f"Move factory.db outside the sync folder, or set FACTORY_ALLOW_DRIVE_SYNC=1 to override."
        )


class FactoryDBStore(ControlPlaneMixin, PresenceAndInboxMixin, TraceabilityMixin):
    """Single-active-DB repository supporting SQLite WAL or Neon Postgres."""

    def __init__(
        self,
        repo_root: Union[str, Path],
        sqlite_path: Optional[Union[str, Path]] = None,
        postgres_url: Optional[str] = None,
        migration_path: Optional[Union[str, Path]] = None,
    ) -> None:
        self.repo_root = Path(repo_root).resolve()
        load_secrets_env(self.repo_root)
        env_pg = (os.environ.get('NEON_DATABASE_URL') or os.environ.get('DATABASE_URL') or '').strip()
        self.postgres_url = (postgres_url if postgres_url is not None else env_pg).strip()
        self.migration_path = Path(migration_path) if migration_path else DEFAULT_MIGRATION_PATH

        if self.postgres_url:
            self.backend = 'postgres'
            self.sqlite_path = None
        else:
            self.backend = 'sqlite'
            default_sqlite = self.repo_root / 'paper new nov' / 'runtime' / 'factory.db'
            self.sqlite_path = Path(sqlite_path).resolve() if sqlite_path else default_sqlite
            _assert_not_in_drive_sync(self.sqlite_path)
            self.sqlite_path.parent.mkdir(parents=True, exist_ok=True)

        self.ensure_schema()

    def _sql(self, query: str) -> str:
        return query.replace('?', '%s') if self.backend == 'postgres' else query

    @contextmanager
    def _connect(self):
        if self.backend == 'postgres':
            try:
                import psycopg  # type: ignore
                conn = psycopg.connect(self.postgres_url)
            except ImportError:
                import psycopg2  # type: ignore
                conn = psycopg2.connect(self.postgres_url)
            try:
                yield conn
                conn.commit()
            except Exception:
                conn.rollback()
                raise
            finally:
                conn.close()
        else:
            assert self.sqlite_path is not None
            conn = sqlite3.connect(str(self.sqlite_path), timeout=30.0)
            conn.row_factory = sqlite3.Row
            conn.execute('PRAGMA journal_mode=WAL;')
            conn.execute('PRAGMA synchronous=NORMAL;')
            conn.execute('PRAGMA foreign_keys=ON;')
            try:
                yield conn
                conn.commit()
            except Exception:
                conn.rollback()
                raise
            finally:
                conn.close()

    def ensure_schema(self) -> None:
        sql_lines = [
            ln for ln in self.migration_path.read_text(encoding='utf-8').splitlines()
            if not ln.strip().startswith('--')
        ]
        statements = [s.strip() for s in '\n'.join(sql_lines).split(';') if s.strip()]
        extra_statements = []
        for extra_path in (DEFAULT_MIGRATION_003_PATH, DEFAULT_MIGRATION_004_PATH, DEFAULT_MIGRATION_005_PATH):
            if not extra_path.exists():
                continue
            m003_lines = [
                ln for ln in extra_path.read_text(encoding='utf-8').splitlines()
                if not ln.strip().startswith('--')
            ]
            joined = chr(10).join(m003_lines)
            extra_statements.extend(s.strip() for s in joined.split(';') if s.strip())
        with self._connect() as conn:
            cur = conn.cursor()
            for stmt in statements + extra_statements:
                cur.execute(stmt)
            self._apply_003_column_upgrades(conn)

    def _fetchall_dicts(self, cur) -> List[Dict[str, Any]]:
        cols = [d[0] for d in cur.description] if cur.description else []
        rows = cur.fetchall()
        return [dict(r) if isinstance(r, sqlite3.Row) else dict(zip(cols, r)) for r in rows]

    # ------------------------------------------------------------------
    # Subjects & Books
    # ------------------------------------------------------------------

    def upsert_subject(
        self,
        slug: str,
        label: Optional[str] = None,
        domain_profile: str = 'exam_psc',
        is_active: bool = True,
        sync_status: str = 'SYNCED',
    ) -> Dict[str, Any]:
        clean_slug = validate_subject_slug(slug)
        if domain_profile not in VALID_DOMAIN_PROFILES:
            raise ValueError(f'Invalid domain_profile: {domain_profile!r}')
        now = utc_now()
        clean_label = (label or clean_slug.replace('-', ' ').replace('_', ' ').title()).strip()
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                self._sql(
                    """
                    INSERT INTO subjects (slug, label, domain_profile, sync_status, is_active, created_at, updated_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                    ON CONFLICT(slug) DO UPDATE SET
                        label = excluded.label,
                        domain_profile = excluded.domain_profile,
                        sync_status = excluded.sync_status,
                        is_active = excluded.is_active,
                        updated_at = excluded.updated_at
                    """
                ),
                (clean_slug, clean_label, domain_profile, sync_status, 1 if is_active else 0, now, now),
            )
            for gate in ('step0_accept', 'step1_accept_toc', 'pilot_calibration', 'step5_signoff'):
                cur.execute(
                    self._sql(
                        """
                        INSERT INTO owner_gates (subject_slug, gate_name, status, accepted_by, accepted_at, artifact_sha256, notes, updated_at)
                        VALUES (?, ?, 'PENDING_M4_REVIEW', '', '', '', '', ?)
                        ON CONFLICT(subject_slug, gate_name) DO NOTHING
                        """
                    ),
                    (clean_slug, gate, now),
                )
        return self.get_subject_summary(clean_slug)

    def upsert_book(
        self,
        subject_slug: str,
        book_id: str,
        title: str,
        source_type: str = 'pdf',
        md_path: Union[str, Path] = '',
        sha256: str = '',
        pages_count: int = 0,
        status: str = 'READY',
        linked_subjects: Optional[List[str]] = None,
        step0_meta: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        clean_slug = validate_subject_slug(subject_slug)
        rel_md_path = to_repo_relative_posix(md_path, self.repo_root) if md_path else ''
        clean_links = sorted({validate_subject_slug(s) for s in (linked_subjects or []) if s})
        now = utc_now()
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                self._sql(
                    """
                    INSERT INTO books (
                        book_id, subject_slug, title, source_type, md_path, sha256,
                        pages_count, status, linked_subjects_json, step0_meta_json, updated_at
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ON CONFLICT(book_id) DO UPDATE SET
                        subject_slug = excluded.subject_slug,
                        title = excluded.title,
                        source_type = excluded.source_type,
                        md_path = excluded.md_path,
                        sha256 = excluded.sha256,
                        pages_count = excluded.pages_count,
                        status = excluded.status,
                        linked_subjects_json = excluded.linked_subjects_json,
                        step0_meta_json = excluded.step0_meta_json,
                        updated_at = excluded.updated_at
                    """
                ),
                (
                    book_id,
                    clean_slug,
                    title,
                    source_type,
                    rel_md_path,
                    sha256,
                    int(pages_count or 0),
                    status,
                    _json_dumps(clean_links),
                    _json_dumps(step0_meta or {}),
                    now,
                ),
            )
        return {
            'book_id': book_id,
            'subject_slug': clean_slug,
            'title': title,
            'source_type': source_type,
            'md_path': rel_md_path,
            'sha256': sha256,
            'pages_count': int(pages_count or 0),
            'status': status,
            'linked_subjects': clean_links,
            'updated_at': now,
        }

    def prune_missing_work_books(self, subject_slug: str, active_book_ids: Iterable[str]) -> List[str]:
        clean_slug = validate_subject_slug(subject_slug)
        keep = set(active_book_ids)
        removed: List[str] = []
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                self._sql(
                    "SELECT book_id FROM books WHERE subject_slug = ? AND source_type IN ('md_research', 'current_affairs')"
                ),
                (clean_slug,),
            )
            for row in self._fetchall_dicts(cur):
                bid = row['book_id']
                if bid not in keep:
                    cur.execute(self._sql('DELETE FROM books WHERE book_id = ?'), (bid,))
                    removed.append(bid)
        return removed

    def list_subjects_fast(self, active_only: bool = True) -> List[Dict[str, Any]]:
        """Sub-50ms DB-only summary for /api/subjects with zero filesystem crawling."""
        with self._connect() as conn:
            cur = conn.cursor()
            where = 'WHERE is_active = 1' if active_only else ''
            cur.execute(f'SELECT slug, label, domain_profile, sync_status, is_active, updated_at FROM subjects {where} ORDER BY slug')
            subjects = self._fetchall_dicts(cur)
            if not subjects:
                return []

            cur.execute('SELECT subject_slug, status, COUNT(*) AS cnt FROM books GROUP BY subject_slug, status')
            book_counts: Dict[str, Dict[str, int]] = {}
            for row in self._fetchall_dicts(cur):
                book_counts.setdefault(row['subject_slug'], {})[row['status']] = int(row['cnt'])

            cur.execute('SELECT subject_slug, gate_name, status, accepted_at, artifact_sha256 FROM owner_gates')
            gates_map: Dict[str, Dict[str, Any]] = {}
            for row in self._fetchall_dicts(cur):
                gates_map.setdefault(row['subject_slug'], {})[row['gate_name']] = {
                    'status': row['status'],
                    'accepted_at': row['accepted_at'],
                    'artifact_sha256': row['artifact_sha256'],
                }

            cur.execute(
                """
                SELECT r.subject_slug, r.step, r.verdict, r.input_sha256, r.output_sha256, r.summary_json, r.finished_at
                FROM step_runs r
                INNER JOIN (
                    SELECT subject_slug, step, MAX(finished_at) AS max_fin
                    FROM step_runs
                    GROUP BY subject_slug, step
                ) latest
                ON r.subject_slug = latest.subject_slug
                   AND r.step = latest.step
                   AND r.finished_at = latest.max_fin
                """
            )
            runs_map: Dict[str, Dict[str, Any]] = {}
            for row in self._fetchall_dicts(cur):
                runs_map.setdefault(row['subject_slug'], {})[row['step']] = {
                    'verdict': row['verdict'],
                    'input_sha256': row['input_sha256'],
                    'output_sha256': row['output_sha256'],
                    'summary': _json_loads(row['summary_json'], {}),
                    'finished_at': row['finished_at'],
                }

            out = []
            for s in subjects:
                slug = s['slug']
                bc = book_counts.get(slug, {})
                out.append({
                    'subject_id': slug,
                    'slug': slug,
                    'label': s['label'],
                    'domain_profile': s['domain_profile'],
                    'sync_status': s['sync_status'],
                    'is_active': bool(s['is_active']),
                    'books_total': sum(bc.values()),
                    'books_ready': bc.get('READY', 0),
                    'books_by_status': bc,
                    'gates': gates_map.get(slug, {}),
                    'steps': runs_map.get(slug, {}),
                    'updated_at': s['updated_at'],
                })
            return out

    def get_subject_summary(self, slug: str) -> Dict[str, Any]:
        clean_slug = validate_subject_slug(slug)
        for item in self.list_subjects_fast(active_only=False):
            if item['slug'] == clean_slug:
                return item
        raise KeyError(f'Subject not found: {clean_slug}')

    # ------------------------------------------------------------------
    # Atomic 3-Report Persistence Bound to Input/Output SHA-256
    # ------------------------------------------------------------------

    def record_step_bundle(
        self,
        subject_slug: str,
        step: str,
        implementation: Dict[str, Any],
        testing: Dict[str, Any],
        validation: Dict[str, Any],
        input_sha256: str = '',
        output_sha256: str = '',
        verdict: Optional[str] = None,
        summary: Optional[Dict[str, Any]] = None,
        git_sha: str = '',
        mirror_json: bool = True,
    ) -> Dict[str, Any]:
        clean_slug = validate_subject_slug(subject_slug)
        clean_step = str(step or '').strip().lower()
        if clean_step not in VALID_STEPS:
            raise ValueError(f'Invalid step: {step!r}')

        reports_input = {
            'implementation': implementation,
            'testing': testing,
            'validation': validation,
        }
        for kind, payload in reports_input.items():
            if not isinstance(payload, dict) or not payload:
                raise ValueError(f'Missing required non-empty {kind} report payload')

        statuses = [str(reports_input[k].get('status') or 'PASS').upper() for k in VALID_REPORT_KINDS]
        computed_verdict = verdict.upper() if verdict else ('FAIL' if 'FAIL' in statuses else 'PASS')
        now = utc_now()
        run_id = f'{clean_slug}_{clean_step}_{uuid.uuid4().hex[:10]}'

        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                self._sql(
                    """
                    INSERT INTO step_runs (
                        run_id, subject_slug, step, verdict, input_sha256, output_sha256,
                        summary_json, git_sha, started_at, finished_at
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """
                ),
                (run_id, clean_slug, clean_step, computed_verdict, input_sha256, output_sha256, _json_dumps(summary or {}), git_sha, now, now),
            )
            for kind in VALID_REPORT_KINDS:
                payload = reports_input[kind]
                rep_id = f'{run_id}_{kind}'
                rep_status = str(payload.get('status') or 'PASS').upper()
                passed = int(payload.get('checks_passed') or 0)
                total = int(payload.get('checks_total') or 0)
                cur.execute(
                    self._sql(
                        """
                        INSERT INTO step_reports (
                            report_id, run_id, subject_slug, step, kind, status,
                            checks_passed, checks_total, input_sha256, output_sha256, payload_json, created_at
                        )
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                        """
                    ),
                    (rep_id, run_id, clean_slug, clean_step, kind, rep_status, passed, total, input_sha256, output_sha256, _json_dumps(payload), now),
                )

        if mirror_json:
            canonical_dir = self.repo_root / 'work' / 'subjects' / clean_slug / 'reports' / clean_step
            canonical_dir.mkdir(parents=True, exist_ok=True)
            for kind in VALID_REPORT_KINDS:
                out_payload = dict(reports_input[kind])
                out_payload.setdefault('run_id', run_id)
                out_payload.setdefault('subject', clean_slug)
                out_payload.setdefault('step', clean_step)
                out_payload.setdefault('kind', kind)
                out_payload.setdefault('input_sha256', input_sha256)
                out_payload.setdefault('output_sha256', output_sha256)
                out_payload.setdefault('recorded_at', now)
                (canonical_dir / f'{kind}.json').write_text(
                    json.dumps(out_payload, indent=2, ensure_ascii=False) + '\n',
                    encoding='utf-8',
                )

        return self.get_step_reports(clean_slug, clean_step)

    def get_step_reports(self, subject_slug: str, step: str, expected_input_sha256: str = '') -> Dict[str, Any]:
        clean_slug = validate_subject_slug(subject_slug)
        clean_step = str(step or '').strip().lower()
        if clean_step not in VALID_STEPS:
            raise ValueError(f'Invalid step: {step!r}')

        gate_name = {
            'step0': 'step0_accept',
            'step1': 'step1_accept_toc',
            'step5': 'step5_signoff',
        }.get(clean_step)

        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                self._sql(
                    """
                    SELECT run_id, verdict, input_sha256, output_sha256, summary_json, git_sha, finished_at
                    FROM step_runs
                    WHERE subject_slug = ? AND step = ?
                    ORDER BY finished_at DESC, run_id DESC
                    LIMIT 1
                    """
                ),
                (clean_slug, clean_step),
            )
            runs = self._fetchall_dicts(cur)
            run = runs[0] if runs else None

            reports: Dict[str, Optional[Dict[str, Any]]] = {k: None for k in VALID_REPORT_KINDS}
            if run:
                cur.execute(
                    self._sql(
                        """
                        SELECT kind, status, checks_passed, checks_total, input_sha256, output_sha256, payload_json, created_at
                        FROM step_reports
                        WHERE run_id = ?
                        """
                    ),
                    (run['run_id'],),
                )
                for row in self._fetchall_dicts(cur):
                    reports[row['kind']] = {
                        'status': row['status'],
                        'checks_passed': int(row['checks_passed']),
                        'checks_total': int(row['checks_total']),
                        'input_sha256': row['input_sha256'],
                        'output_sha256': row['output_sha256'],
                        'payload': _json_loads(row['payload_json'], {}),
                        'created_at': row['created_at'],
                    }

            acceptance = 'PENDING_M4_REVIEW'
            if gate_name:
                cur.execute(
                    self._sql('SELECT status FROM owner_gates WHERE subject_slug = ? AND gate_name = ?'),
                    (clean_slug, gate_name),
                )
                g_rows = self._fetchall_dicts(cur)
                if g_rows:
                    acceptance = g_rows[0]['status']

        verdict = run['verdict'] if run else 'NOT_RUN'
        is_stale = False
        if run and expected_input_sha256 and run.get('input_sha256') and run['input_sha256'] != expected_input_sha256:
            verdict = 'STALE'
            is_stale = True

        return {
            'ok': True,
            'subject': clean_slug,
            'step': clean_step,
            'run_id': run['run_id'] if run else None,
            'verdict': verdict,
            'is_stale': is_stale,
            'input_sha256': run['input_sha256'] if run else '',
            'output_sha256': run['output_sha256'] if run else '',
            'acceptance': acceptance,
            'summary': _json_loads(run['summary_json'], {}) if run else {},
            'updated_at': run['finished_at'] if run else None,
            'implementation': _step_report_view(clean_step, 'implementation', reports['implementation'], self.repo_root),
            'testing': _step_report_view(clean_step, 'testing', reports['testing'], self.repo_root),
            'validation': _step_report_view(clean_step, 'validation', reports['validation'], self.repo_root),
            'has_implementation': reports['implementation'] is not None,
            'has_testing': reports['testing'] is not None,
            'has_validation': reports['validation'] is not None,
        }

    # ------------------------------------------------------------------
    # Manual-Only Owner Gates
    # ------------------------------------------------------------------

    def set_owner_gate(
        self,
        subject_slug: str,
        gate_name: str,
        status: str,
        accepted_by: str,
        artifact_sha256: str = '',
        notes: str = '',
        explicit_owner_action: bool = False,
    ) -> Dict[str, Any]:
        clean_slug = validate_subject_slug(subject_slug)
        if gate_name not in VALID_GATES:
            raise ValueError(f'Unknown owner gate: {gate_name!r}')
        clean_status = str(status or '').strip().upper()
        if clean_status not in VALID_GATE_STATUSES:
            raise ValueError(f'Invalid gate status: {status!r}')
        if clean_status == 'ACCEPTED' and not explicit_owner_action:
            raise PermissionError('Owner gates cannot be auto-accepted; explicit_owner_action=True is required')
        if clean_status == 'ACCEPTED' and not str(accepted_by or '').strip():
            raise ValueError('accepted_by is required when accepting an Owner gate')

        now = utc_now()
        accepted_at = now if clean_status == 'ACCEPTED' else ''
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                self._sql(
                    """
                    INSERT INTO owner_gates (
                        subject_slug, gate_name, status, accepted_by, accepted_at,
                        artifact_sha256, notes, updated_at
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    ON CONFLICT(subject_slug, gate_name) DO UPDATE SET
                        status = excluded.status,
                        accepted_by = excluded.accepted_by,
                        accepted_at = excluded.accepted_at,
                        artifact_sha256 = excluded.artifact_sha256,
                        notes = excluded.notes,
                        updated_at = excluded.updated_at
                    """
                ),
                (clean_slug, gate_name, clean_status, accepted_by, accepted_at, artifact_sha256, notes, now),
            )
        return {
            'subject_slug': clean_slug,
            'gate_name': gate_name,
            'status': clean_status,
            'accepted_by': accepted_by,
            'accepted_at': accepted_at,
            'artifact_sha256': artifact_sha256,
            'updated_at': now,
        }

    def detect_pending_pdfs(self, subject_slug: str) -> List[str]:
        clean_slug = validate_subject_slug(subject_slug)
        subj_dir = self.repo_root / 'work' / 'subjects' / clean_slug
        if not subj_dir.is_dir():
            return []
        pending: List[str] = []
        for pdf in sorted(subj_dir.rglob('*.pdf')):
            if not (pdf.parent / 'book.md').is_file():
                pending.append(to_repo_relative_posix(pdf, self.repo_root))
        return pending

    # ------------------------------------------------------------------
    # Per-(Subject, Step) Mutex Locks, Jobs, SSE Events & Crash Recovery
    # ------------------------------------------------------------------

    def acquire_step_lock(self, subject_slug: str, step: str, job_id: str, ttl_seconds: int = 900) -> None:
        """Per-(subject, step) job mutex on the canonical active_locks table."""
        clean_slug = validate_subject_slug(subject_slug)
        clean_step = str(step or '').strip().lower()
        resource_id = f'subject:{clean_slug}:{clean_step}'
        now = utc_now()
        exp = (datetime.now(timezone.utc) + timedelta(seconds=max(1, int(ttl_seconds)))).strftime('%Y-%m-%dT%H:%M:%SZ')
        with self._connect() as conn:
            cur = conn.cursor()
            # Reap an expired lock first so a dead job never wedges the step forever.
            cur.execute(
                self._sql('DELETE FROM active_locks WHERE resource_id = ? AND expires_at <= ?'),
                (resource_id, now),
            )
            cur.execute(
                self._sql('SELECT job_id FROM active_locks WHERE resource_id = ?'),
                (resource_id,),
            )
            existing = self._fetchall_dicts(cur)
            if existing and existing[0]['job_id'] != job_id:
                raise JobLockConflictError(
                    f'Mutating job {existing[0]["job_id"]} is already active for ({clean_slug}, {clean_step})'
                )
            cur.execute(
                self._sql(
                    """
                    INSERT INTO active_locks (
                        resource_id, lock_kind, subject_slug, step, owner_agent, job_id,
                        ttl_seconds, acquired_at, heartbeat_at, expires_at
                    )
                    VALUES (?, 'job', ?, ?, ?, ?, ?, ?, ?, ?)
                    ON CONFLICT(resource_id) DO UPDATE SET
                        job_id = excluded.job_id,
                        owner_agent = excluded.owner_agent,
                        ttl_seconds = excluded.ttl_seconds,
                        heartbeat_at = excluded.heartbeat_at,
                        expires_at = excluded.expires_at
                    """
                ),
                (
                    resource_id, clean_slug, clean_step, f'job:{job_id}', job_id,
                    int(ttl_seconds), now, now, exp,
                ),
            )

    def release_step_lock(self, subject_slug: str, step: str, job_id: Optional[str] = None) -> None:
        clean_slug = validate_subject_slug(subject_slug)
        clean_step = str(step or '').strip().lower()
        resource_id = f'subject:{clean_slug}:{clean_step}'
        with self._connect() as conn:
            cur = conn.cursor()
            if job_id:
                cur.execute(
                    self._sql('DELETE FROM active_locks WHERE resource_id = ? AND job_id = ?'),
                    (resource_id, job_id),
                )
            else:
                cur.execute(
                    self._sql('DELETE FROM active_locks WHERE resource_id = ?'),
                    (resource_id,),
                )

    def create_job(
        self,
        subject_slug: str,
        job_type: str,
        step: str = '',
        message: str = '',
        acquire_lock: bool = True,
        job_id: Optional[str] = None,
    ) -> Dict[str, Any]:
        clean_slug = validate_subject_slug(subject_slug) if subject_slug else ''
        clean_step = str(step or '').strip().lower()
        now = utc_now()
        job_id = str(job_id).strip() if job_id else f'job_{uuid.uuid4().hex[:12]}'
        if acquire_lock and clean_slug and clean_step:
            self.acquire_step_lock(clean_slug, clean_step, job_id)
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                self._sql(
                    """
                    INSERT INTO jobs (job_id, subject_slug, step, job_type, status, progress_pct, message, result_json, heartbeat_at, created_at, updated_at)
                    VALUES (?, ?, ?, ?, 'RUNNING', 0, ?, '{}', ?, ?, ?)
                    """
                ),
                (job_id, clean_slug, clean_step, job_type, message, now, now, now),
            )
        return {
            'job_id': job_id,
            'subject_slug': clean_slug,
            'step': clean_step,
            'job_type': job_type,
            'status': 'RUNNING',
            'progress_pct': 0,
            'heartbeat_at': now,
            'created_at': now,
        }

    def heartbeat_job(self, job_id: str) -> str:
        now = utc_now()
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(self._sql('UPDATE jobs SET heartbeat_at = ?, updated_at = ? WHERE job_id = ?'), (now, now, job_id))
            cur.execute(self._sql('UPDATE active_locks SET heartbeat_at = ? WHERE job_id = ?'), (now, job_id))
        return now

    def recover_interrupted_jobs(self, stale_after_seconds: int = 45) -> List[Dict[str, Any]]:
        """On server boot, transition zombie RUNNING jobs with stale heartbeats to INTERRUPTED."""
        cutoff = datetime.now(timezone.utc) - timedelta(seconds=max(0, int(stale_after_seconds)))
        now = utc_now()
        recovered: List[Dict[str, Any]] = []
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute("SELECT job_id, subject_slug, step, heartbeat_at, updated_at FROM jobs WHERE status = 'RUNNING'")
            for row in self._fetchall_dicts(cur):
                hb = row.get('heartbeat_at') or row.get('updated_at') or ''
                is_stale = True
                if hb:
                    try:
                        is_stale = parse_utc(hb) <= cutoff
                    except Exception:
                        is_stale = True
                if is_stale:
                    cur.execute(
                        self._sql("UPDATE jobs SET status = 'INTERRUPTED', message = ?, updated_at = ? WHERE job_id = ?"),
                        ('Interrupted by server restart; ready to resume from checkpoint', now, row['job_id']),
                    )
                    cur.execute(self._sql('DELETE FROM active_locks WHERE job_id = ?'), (row['job_id'],))
                    recovered.append({'job_id': row['job_id'], 'subject': row['subject_slug'], 'step': row['step'], 'status': 'INTERRUPTED'})
        return recovered

    def emit_job_event(
        self,
        job_id: str,
        subject_slug: str,
        step: str,
        substep: str,
        status: str = 'RUNNING',
        progress_pct: int = 0,
        agent_name: str = '',
        model: str = '',
        current_item: str = '',
        total_items: int = 0,
        detail: str = '',
        elapsed_ms: int = 0,
    ) -> Dict[str, Any]:
        clean_slug = validate_subject_slug(subject_slug) if subject_slug else ''
        now = utc_now()
        pct = max(0, min(100, int(progress_pct or 0)))
        upper_st = status.upper()
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(self._sql('SELECT COALESCE(MAX(seq), 0) AS max_seq FROM job_events WHERE job_id = ?'), (job_id,))
            rows = self._fetchall_dicts(cur)
            seq = int(rows[0]['max_seq'] or 0) + 1 if rows else 1
            event_id = f'{job_id}_{seq:06d}'
            cur.execute(
                self._sql(
                    """
                    INSERT INTO job_events (
                        event_id, seq, job_id, subject_slug, step, substep, agent_name, model,
                        status, progress_pct, current_item, total_items, detail, elapsed_ms, created_at
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """
                ),
                (event_id, seq, job_id, clean_slug, step, substep, agent_name, model, upper_st, pct, current_item, int(total_items or 0), detail, int(elapsed_ms or 0), now),
            )
            job_status = 'DONE' if upper_st == 'DONE' and pct >= 100 else ('FAILED' if upper_st in ('FAILED', 'GATE_FAIL') else 'RUNNING')
            cur.execute(
                self._sql('UPDATE jobs SET status = ?, progress_pct = ?, message = ?, heartbeat_at = ?, updated_at = ? WHERE job_id = ?'),
                (job_status, pct, detail or substep, now, now, job_id),
            )
            if job_status in ('DONE', 'FAILED'):
                cur.execute(self._sql('DELETE FROM active_locks WHERE job_id = ?'), (job_id,))
        return {
            'event_id': event_id,
            'seq': seq,
            'job_id': job_id,
            'subject': clean_slug,
            'step': step,
            'substep': substep,
            'agent_name': agent_name,
            'model': model,
            'status': upper_st,
            'progress_pct': pct,
            'current_item': current_item,
            'total_items': int(total_items or 0),
            'detail': detail,
            'elapsed_ms': int(elapsed_ms or 0),
            'created_at': now,
        }

    def list_job_events(self, job_id: str, after_seq: int = 0) -> List[Dict[str, Any]]:
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                self._sql('SELECT * FROM job_events WHERE job_id = ? AND seq > ? ORDER BY seq ASC'),
                (job_id, int(after_seq or 0)),
            )
            return self._fetchall_dicts(cur)

    def list_global_events(self, limit: int = 50) -> List[Dict[str, Any]]:
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                self._sql('SELECT * FROM job_events ORDER BY created_at DESC, seq DESC LIMIT ?'),
                (max(1, min(500, int(limit or 50))),),
            )
            rows = self._fetchall_dicts(cur)
            rows.reverse()
            return rows

    def get_job(self, job_id: str) -> Optional[Dict[str, Any]]:
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(self._sql('SELECT * FROM jobs WHERE job_id = ?'), (job_id,))
            rows = self._fetchall_dicts(cur)
            return rows[0] if rows else None

    def cancel_job(self, job_id: str, reason: str = 'Cancelled by Owner') -> Dict[str, Any]:
        now = utc_now()
        with self._connect() as conn:
            cur = conn.cursor()
            cur.execute(
                self._sql("UPDATE jobs SET status = 'CANCELLED', message = ?, updated_at = ? WHERE job_id = ?"),
                (reason, now, job_id),
            )
            cur.execute(self._sql('DELETE FROM active_locks WHERE job_id = ?'), (job_id,))
        return {'job_id': job_id, 'status': 'CANCELLED', 'message': reason, 'updated_at': now}

    def flag_linked_subjects_for_rebuild(
        self,
        subject_slugs: Iterable[str],
        reason: str = 'Linked source book updated',
        from_step: str = 'step2',
    ) -> List[Dict[str, Any]]:
        """Step 0D fan-out: flag linked subjects NEEDS_DELTA_REBUILD and mark downstream steps STALE."""
        order = ('step0', 'step1', 'step2', 'step3', 'step4', 'step5')
        if from_step not in order:
            raise ValueError(f'Invalid from_step: {from_step!r}')
        target_steps = order[order.index(from_step):]
        now = utc_now()
        marked: List[Dict[str, Any]] = []
        with self._connect() as conn:
            cur = conn.cursor()
            for slug in sorted({validate_subject_slug(s) for s in subject_slugs if s}):
                cur.execute(self._sql('SELECT slug FROM subjects WHERE slug = ?'), (slug,))
                if not cur.fetchall():
                    continue
                cur.execute(
                    self._sql("UPDATE subjects SET sync_status = 'NEEDS_DELTA_REBUILD', updated_at = ? WHERE slug = ?"),
                    (now, slug),
                )
                for st in target_steps:
                    run_id = f'{slug}_{st}_stale_{uuid.uuid4().hex[:8]}'
                    cur.execute(
                        self._sql(
                            """
                            INSERT INTO step_runs (
                                run_id, subject_slug, step, verdict, input_sha256, output_sha256,
                                summary_json, git_sha, started_at, finished_at
                            )
                            VALUES (?, ?, ?, 'STALE', '', '', ?, '', ?, ?)
                            """
                        ),
                        (run_id, slug, st, _json_dumps({'stale_reason': reason}), now, now),
                    )
                    marked.append({'subject': slug, 'step': st, 'verdict': 'STALE', 'sync_status': 'NEEDS_DELTA_REBUILD', 'reason': reason})
        return marked

    def mark_downstream_stale(self, subject_slugs: Iterable[str], from_step: str = 'step2', reason: str = 'Upstream source changed') -> List[Dict[str, Any]]:
        return self.flag_linked_subjects_for_rebuild(subject_slugs, reason=reason, from_step=from_step)
