-- Migration 003: Control Plane, Proactive Suggestions, Series/Repos & Media Assets
-- Compatible with SQLite WAL (local default) and Neon Postgres (NEON_DATABASE_URL).
-- Unifies job mutexes and coding-agent resource locks into one canonical active_locks table.

CREATE TABLE IF NOT EXISTS active_locks (
    resource_id TEXT PRIMARY KEY,
    lock_kind TEXT NOT NULL DEFAULT 'resource',
    subject_slug TEXT NOT NULL DEFAULT '',
    step TEXT NOT NULL DEFAULT '',
    owner_agent TEXT NOT NULL DEFAULT '',
    job_id TEXT NOT NULL DEFAULT '',
    ttl_seconds INTEGER NOT NULL DEFAULT 900,
    acquired_at TEXT NOT NULL,
    heartbeat_at TEXT NOT NULL,
    expires_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_active_locks_subject_step ON active_locks(subject_slug, step);
CREATE INDEX IF NOT EXISTS idx_active_locks_expires ON active_locks(expires_at);

CREATE TABLE IF NOT EXISTS quarantine_tickets (
    ticket_id TEXT PRIMARY KEY,
    subject_slug TEXT NOT NULL,
    file_path TEXT NOT NULL,
    reason_code TEXT NOT NULL,
    detail TEXT NOT NULL DEFAULT '',
    assigned_to TEXT NOT NULL DEFAULT 'owner',
    status TEXT NOT NULL DEFAULT 'OPEN',
    resolution_note TEXT NOT NULL DEFAULT '',
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_quarantine_subject_status ON quarantine_tickets(subject_slug, status);

CREATE TABLE IF NOT EXISTS chapter_checkpoints (
    subject_slug TEXT NOT NULL,
    step TEXT NOT NULL,
    chapter_id TEXT NOT NULL,
    attempt_no INTEGER NOT NULL DEFAULT 1,
    status TEXT NOT NULL DEFAULT 'IN_PROGRESS',
    input_hash TEXT NOT NULL DEFAULT '',
    output_sha256 TEXT NOT NULL DEFAULT '',
    human_locked INTEGER NOT NULL DEFAULT 0,
    approval_state TEXT NOT NULL DEFAULT 'PENDING',
    approved_text_sha256 TEXT NOT NULL DEFAULT '',
    prompt_version TEXT NOT NULL DEFAULT '',
    rubric_version TEXT NOT NULL DEFAULT '',
    model_id TEXT NOT NULL DEFAULT '',
    style_fingerprint_hash TEXT NOT NULL DEFAULT '',
    diff_from_prev TEXT NOT NULL DEFAULT '',
    metadata_json TEXT NOT NULL DEFAULT '{}',
    updated_at TEXT NOT NULL,
    PRIMARY KEY (subject_slug, step, chapter_id)
);

CREATE TABLE IF NOT EXISTS continuity_ledger (
    entry_id TEXT PRIMARY KEY,
    subject_slug TEXT NOT NULL,
    entry_type TEXT NOT NULL,
    key_term TEXT NOT NULL,
    chapter_id TEXT NOT NULL DEFAULT '',
    value_json TEXT NOT NULL DEFAULT '{}',
    updated_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_continuity_subject_type ON continuity_ledger(subject_slug, entry_type);

CREATE TABLE IF NOT EXISTS agent_handoffs (
    handoff_id TEXT PRIMARY KEY,
    from_agent TEXT NOT NULL,
    to_agent TEXT NOT NULL DEFAULT '',
    mode TEXT NOT NULL DEFAULT 'webapp',
    subject_slug TEXT NOT NULL DEFAULT '',
    step TEXT NOT NULL DEFAULT '',
    summary TEXT NOT NULL DEFAULT '',
    files_touched_json TEXT NOT NULL DEFAULT '[]',
    tests_passed_json TEXT NOT NULL DEFAULT '[]',
    open_blockers_json TEXT NOT NULL DEFAULT '[]',
    released_locks_json TEXT NOT NULL DEFAULT '[]',
    created_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_handoffs_created ON agent_handoffs(created_at);

CREATE TABLE IF NOT EXISTS media_assets (
    asset_id TEXT PRIMARY KEY,
    subject_slug TEXT NOT NULL,
    chapter_id TEXT NOT NULL DEFAULT '',
    slot_id TEXT NOT NULL DEFAULT '',
    source_type TEXT NOT NULL,
    asset_path TEXT NOT NULL DEFAULT '',
    source_url TEXT NOT NULL DEFAULT '',
    creator TEXT NOT NULL DEFAULT '',
    license TEXT NOT NULL DEFAULT '',
    era_year TEXT NOT NULL DEFAULT '',
    width_px INTEGER NOT NULL DEFAULT 0,
    height_px INTEGER NOT NULL DEFAULT 0,
    dpi INTEGER NOT NULL DEFAULT 0,
    disclosure_text TEXT NOT NULL DEFAULT '',
    status TEXT NOT NULL DEFAULT 'PENDING_CURATION',
    metadata_json TEXT NOT NULL DEFAULT '{}',
    updated_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_media_subject_chapter ON media_assets(subject_slug, chapter_id);

CREATE TABLE IF NOT EXISTS signoff_ledger (
    signoff_id TEXT PRIMARY KEY,
    subject_slug TEXT NOT NULL,
    gate_name TEXT NOT NULL,
    edition_version TEXT NOT NULL DEFAULT 'v1.0',
    owner_name TEXT NOT NULL,
    owner_signed INTEGER NOT NULL DEFAULT 1,
    artifact_sha256 TEXT NOT NULL DEFAULT '',
    preflight_json TEXT NOT NULL DEFAULT '{}',
    notes TEXT NOT NULL DEFAULT '',
    signed_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_signoff_subject ON signoff_ledger(subject_slug, signed_at);

CREATE TABLE IF NOT EXISTS suggestions (
    id TEXT PRIMARY KEY,
    subject_slug TEXT NOT NULL,
    step TEXT NOT NULL,
    category TEXT NOT NULL,
    payload_json TEXT NOT NULL DEFAULT '{}',
    status TEXT NOT NULL DEFAULT 'OPEN',
    created_at TEXT NOT NULL,
    resolved_at TEXT NOT NULL DEFAULT ''
);

CREATE INDEX IF NOT EXISTS idx_suggestions_lookup ON suggestions(subject_slug, step, status);
