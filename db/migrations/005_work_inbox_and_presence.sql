-- Migration 005: Multi-Agent Work Inbox and Live Agent Presence
-- Compatible with SQLite WAL (local default) and Neon Postgres (NEON_DATABASE_URL).
-- Portable types only: TEXT, INTEGER. Timestamps are ISO-8601 UTC TEXT strings.

CREATE TABLE IF NOT EXISTS agent_presence (
    agent_name TEXT NOT NULL,
    machine_id TEXT NOT NULL,
    subject_slug TEXT NOT NULL DEFAULT '',
    chapter_id TEXT NOT NULL DEFAULT '',
    step TEXT NOT NULL DEFAULT '',
    current_action TEXT NOT NULL DEFAULT '',
    status TEXT NOT NULL DEFAULT 'IDLE',
    last_heartbeat_at TEXT NOT NULL,
    PRIMARY KEY (agent_name, machine_id)
);

CREATE INDEX IF NOT EXISTS idx_agent_presence_subject ON agent_presence(subject_slug, status);
CREATE INDEX IF NOT EXISTS idx_agent_presence_heartbeat ON agent_presence(last_heartbeat_at);

CREATE TABLE IF NOT EXISTS work_inbox (
    id TEXT PRIMARY KEY,
    subject_slug TEXT NOT NULL,
    task_type TEXT NOT NULL,
    target_type TEXT NOT NULL,
    target_id TEXT NOT NULL DEFAULT '',
    selected_text TEXT NOT NULL DEFAULT '',
    owner_note TEXT NOT NULL DEFAULT '',
    assigned_agent TEXT NOT NULL DEFAULT 'auto',
    status TEXT NOT NULL DEFAULT 'OPEN',
    claimed_by TEXT NOT NULL DEFAULT '',
    result_summary TEXT NOT NULL DEFAULT '',
    changed_files_json TEXT NOT NULL DEFAULT '[]',
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL,
    resolved_at TEXT NOT NULL DEFAULT ''
);

CREATE INDEX IF NOT EXISTS idx_work_inbox_subject_status ON work_inbox(subject_slug, status);
CREATE INDEX IF NOT EXISTS idx_work_inbox_status_created ON work_inbox(status, created_at);
