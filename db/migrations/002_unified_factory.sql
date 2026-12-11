-- Migration 002: Unified Fast Factory Single-Source-of-Truth Schema (v2)
-- Compatible with both SQLite WAL (local default) and Neon Postgres (NEON_DATABASE_URL).
-- Never dual-write: one active database per environment.

CREATE TABLE IF NOT EXISTS subjects (
    slug TEXT PRIMARY KEY,
    label TEXT NOT NULL,
    domain_profile TEXT NOT NULL DEFAULT 'exam_psc',
    sync_status TEXT NOT NULL DEFAULT 'SYNCED',
    is_active INTEGER NOT NULL DEFAULT 1,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS books (
    book_id TEXT PRIMARY KEY,
    subject_slug TEXT NOT NULL REFERENCES subjects(slug) ON DELETE CASCADE,
    title TEXT NOT NULL,
    source_type TEXT NOT NULL DEFAULT 'pdf',
    md_path TEXT NOT NULL DEFAULT '',
    sha256 TEXT NOT NULL DEFAULT '',
    pages_count INTEGER NOT NULL DEFAULT 0,
    status TEXT NOT NULL DEFAULT 'READY',
    linked_subjects_json TEXT NOT NULL DEFAULT '[]',
    step0_meta_json TEXT NOT NULL DEFAULT '{}',
    updated_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_books_subject ON books(subject_slug);
CREATE INDEX IF NOT EXISTS idx_books_status ON books(subject_slug, status);

CREATE TABLE IF NOT EXISTS material_links (
    link_id TEXT PRIMARY KEY,
    source_subject TEXT NOT NULL,
    book_id TEXT NOT NULL,
    target_subject TEXT NOT NULL,
    link_role TEXT NOT NULL DEFAULT 'supplement',
    created_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_material_links_target ON material_links(target_subject);

CREATE TABLE IF NOT EXISTS step_runs (
    run_id TEXT PRIMARY KEY,
    subject_slug TEXT NOT NULL REFERENCES subjects(slug) ON DELETE CASCADE,
    step TEXT NOT NULL,
    verdict TEXT NOT NULL DEFAULT 'NOT_RUN',
    input_sha256 TEXT NOT NULL DEFAULT '',
    output_sha256 TEXT NOT NULL DEFAULT '',
    summary_json TEXT NOT NULL DEFAULT '{}',
    git_sha TEXT NOT NULL DEFAULT '',
    started_at TEXT NOT NULL,
    finished_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_step_runs_lookup ON step_runs(subject_slug, step, finished_at);

CREATE TABLE IF NOT EXISTS step_reports (
    report_id TEXT PRIMARY KEY,
    run_id TEXT NOT NULL REFERENCES step_runs(run_id) ON DELETE CASCADE,
    subject_slug TEXT NOT NULL,
    step TEXT NOT NULL,
    kind TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'PASS',
    checks_passed INTEGER NOT NULL DEFAULT 0,
    checks_total INTEGER NOT NULL DEFAULT 0,
    input_sha256 TEXT NOT NULL DEFAULT '',
    output_sha256 TEXT NOT NULL DEFAULT '',
    payload_json TEXT NOT NULL DEFAULT '{}',
    created_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_step_reports_lookup ON step_reports(subject_slug, step, kind, created_at);

CREATE TABLE IF NOT EXISTS owner_gates (
    subject_slug TEXT NOT NULL REFERENCES subjects(slug) ON DELETE CASCADE,
    gate_name TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'PENDING_M4_REVIEW',
    accepted_by TEXT NOT NULL DEFAULT '',
    accepted_at TEXT NOT NULL DEFAULT '',
    artifact_sha256 TEXT NOT NULL DEFAULT '',
    notes TEXT NOT NULL DEFAULT '',
    updated_at TEXT NOT NULL,
    PRIMARY KEY (subject_slug, gate_name)
);

CREATE TABLE IF NOT EXISTS jobs (
    job_id TEXT PRIMARY KEY,
    subject_slug TEXT NOT NULL DEFAULT '',
    step TEXT NOT NULL DEFAULT '',
    job_type TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'QUEUED',
    progress_pct INTEGER NOT NULL DEFAULT 0,
    message TEXT NOT NULL DEFAULT '',
    result_json TEXT NOT NULL DEFAULT '{}',
    heartbeat_at TEXT NOT NULL DEFAULT '',
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_jobs_subject_status ON jobs(subject_slug, status);

CREATE TABLE IF NOT EXISTS job_locks (
    subject_slug TEXT NOT NULL,
    step TEXT NOT NULL,
    job_id TEXT NOT NULL,
    acquired_at TEXT NOT NULL,
    heartbeat_at TEXT NOT NULL,
    PRIMARY KEY (subject_slug, step)
);

CREATE TABLE IF NOT EXISTS job_events (
    event_id TEXT PRIMARY KEY,
    seq INTEGER NOT NULL DEFAULT 0,
    job_id TEXT NOT NULL REFERENCES jobs(job_id) ON DELETE CASCADE,
    subject_slug TEXT NOT NULL DEFAULT '',
    step TEXT NOT NULL DEFAULT '',
    substep TEXT NOT NULL DEFAULT '',
    agent_name TEXT NOT NULL DEFAULT '',
    model TEXT NOT NULL DEFAULT '',
    status TEXT NOT NULL DEFAULT 'RUNNING',
    progress_pct INTEGER NOT NULL DEFAULT 0,
    current_item TEXT NOT NULL DEFAULT '',
    total_items INTEGER NOT NULL DEFAULT 0,
    detail TEXT NOT NULL DEFAULT '',
    elapsed_ms INTEGER NOT NULL DEFAULT 0,
    created_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_job_events_stream ON job_events(job_id, seq);
CREATE INDEX IF NOT EXISTS idx_job_events_subject ON job_events(subject_slug, created_at);
