"""Explicit one-way SQLite -> Neon Postgres snapshot push tool.

Usage:
    python tools/db_snapshot_push.py --dry-run
    python tools/db_snapshot_push.py --apply

Never runs automatically during HTTP requests (prevents dual-write split-brain).
"""

from __future__ import annotations

import argparse
import os
import sqlite3
import sys
from pathlib import Path
from typing import Dict, List, Tuple

TABLES_IN_ORDER: Tuple[str, ...] = (
    'subjects',
    'books',
    'material_links',
    'step_runs',
    'step_reports',
    'owner_gates',
    'jobs',
    'job_events',
)


def inspect_sqlite_counts(sqlite_path: Path) -> Dict[str, int]:
    if not sqlite_path.is_file():
        raise FileNotFoundError(f'SQLite database not found: {sqlite_path}')
    conn = sqlite3.connect(str(sqlite_path))
    try:
        counts: Dict[str, int] = {}
        for table in TABLES_IN_ORDER:
            try:
                cur = conn.execute(f'SELECT COUNT(*) FROM {table}')
                counts[table] = int(cur.fetchone()[0])
            except sqlite3.OperationalError:
                counts[table] = 0
        return counts
    finally:
        conn.close()


def _pg_columns(cur, table: str) -> List[str]:
    """Target column list from information_schema (Neon-created tables may lag
    the source SQLite schema, e.g. missing 003 upgrade columns)."""
    cur.execute(
        "SELECT column_name FROM information_schema.columns WHERE table_name = %s AND table_schema = 'public'",
        (table,),
    )
    return [r[0] for r in cur.fetchall()]


def push_snapshot(sqlite_path: Path, neon_url: str, apply: bool = False) -> Dict[str, int]:
    counts = inspect_sqlite_counts(sqlite_path)
    if not apply:
        return counts
    if not neon_url:
        raise RuntimeError('NEON_DATABASE_URL must be set when running with --apply')

    try:
        import psycopg  # type: ignore
        pg_conn = psycopg.connect(neon_url)
    except ImportError:
        import psycopg2  # type: ignore
        pg_conn = psycopg2.connect(neon_url)

    sq_conn = sqlite3.connect(str(sqlite_path))
    sq_conn.row_factory = sqlite3.Row
    try:
        pg_cur = pg_conn.cursor()
        for table in TABLES_IN_ORDER:
            rows = sq_conn.execute(f'SELECT * FROM {table}').fetchall()
            if not rows:
                continue
            # Intersect source columns with the actual Neon target schema so a
            # Neon DB created from raw migration files (without the 003 upgrade
            # columns a migrated SQLite DB carries) does not raise
            # UndefinedColumn. ON CONFLICT DO NOTHING without a target is valid
            # Postgres and fires on any PK/unique conflict.
            source_cols = list(rows[0].keys())
            target_cols = _pg_columns(pg_cur, table)
            cols = [c for c in source_cols if c in target_cols] if target_cols else source_cols
            if not cols:
                continue
            placeholders = ', '.join(['%s'] * len(cols))
            col_list = ', '.join(cols)
            sql = f'INSERT INTO {table} ({col_list}) VALUES ({placeholders}) ON CONFLICT DO NOTHING'
            for r in rows:
                pg_cur.execute(sql, tuple(r[c] for c in cols))
        pg_conn.commit()
    except Exception:
        pg_conn.rollback()
        raise
    finally:
        sq_conn.close()
        pg_conn.close()
    return counts


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description='One-way SQLite to Neon Postgres snapshot push.')
    parser.add_argument('--sqlite', default='paper new nov/runtime/factory.db', help='Path to local SQLite DB')
    parser.add_argument('--apply', action='store_true', help='Actually push rows to NEON_DATABASE_URL (default is dry-run)')
    args = parser.parse_args(argv)

    sqlite_path = Path(args.sqlite).resolve()
    neon_url = (os.environ.get('NEON_DATABASE_URL') or '').strip()
    counts = push_snapshot(sqlite_path, neon_url, apply=args.apply)
    mode = 'APPLIED' if args.apply else 'DRY-RUN'
    print(f'[{mode}] SQLite snapshot counts from {sqlite_path.name}:')
    for table, cnt in counts.items():
        print(f'  {table}: {cnt}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
