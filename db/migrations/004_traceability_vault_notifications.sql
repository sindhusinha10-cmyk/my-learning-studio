-- Migration 004: Traceability, Allure, Blueprints, Notifications, Registry and Studio Settings
-- Compatible with SQLite WAL (local default) and Neon Postgres (NEON_DATABASE_URL).
-- Portable types only: TEXT, INTEGER. Booleans are stored as INTEGER 0/1.

CREATE TABLE IF NOT EXISTS user_stories (
    story_id TEXT PRIMARY KEY,
    subject_slug TEXT NOT NULL,
    feature_id TEXT NOT NULL DEFAULT '',
    feature_name TEXT NOT NULL DEFAULT '',
    step_id TEXT NOT NULL DEFAULT '',
    title TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'in_progress',
    acceptance_criteria_json TEXT NOT NULL DEFAULT '[]',
    planned_vs_delivered_json TEXT NOT NULL DEFAULT '{}',
    updated_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_user_stories_subject ON user_stories(subject_slug, step_id);

CREATE TABLE IF NOT EXISTS ai_trace_logs (
    id TEXT PRIMARY KEY,
    subject_slug TEXT NOT NULL,
    story_id TEXT NOT NULL DEFAULT '',
    step_id TEXT NOT NULL DEFAULT '',
    questions_asked_json TEXT NOT NULL DEFAULT '[]',
    ai_thought_before TEXT NOT NULL DEFAULT '',
    ai_did_summary TEXT NOT NULL DEFAULT '',
    created_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_ai_trace_subject_story ON ai_trace_logs(subject_slug, story_id);

CREATE TABLE IF NOT EXISTS allure_test_runs (
    run_id TEXT PRIMARY KEY,
    subject_slug TEXT NOT NULL,
    story_id TEXT NOT NULL DEFAULT '',
    step_id TEXT NOT NULL DEFAULT '',
    suite_name TEXT NOT NULL DEFAULT '',
    passed INTEGER NOT NULL DEFAULT 0,
    failed INTEGER NOT NULL DEFAULT 0,
    skipped INTEGER NOT NULL DEFAULT 0,
    duration_ms INTEGER NOT NULL DEFAULT 0,
    allure_report_path TEXT NOT NULL DEFAULT '',
    created_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_allure_runs_subject ON allure_test_runs(subject_slug, step_id);

CREATE TABLE IF NOT EXISTS allure_test_cases (
    case_id TEXT PRIMARY KEY,
    run_id TEXT NOT NULL,
    linked_ac_id TEXT NOT NULL DEFAULT '',
    name TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'unknown',
    duration_ms INTEGER NOT NULL DEFAULT 0,
    ai_thought_test_design TEXT NOT NULL DEFAULT '',
    failure_detail TEXT NOT NULL DEFAULT ''
);

CREATE INDEX IF NOT EXISTS idx_allure_cases_run ON allure_test_cases(run_id);

CREATE TABLE IF NOT EXISTS step_blueprints (
    subject_slug TEXT NOT NULL,
    step_id TEXT NOT NULL,
    image_blueprint TEXT NOT NULL DEFAULT '',
    svg_blueprint TEXT NOT NULL DEFAULT '',
    writing_blueprint TEXT NOT NULL DEFAULT '',
    ai_thought TEXT NOT NULL DEFAULT '',
    ai_delivered TEXT NOT NULL DEFAULT '',
    updated_at TEXT NOT NULL,
    PRIMARY KEY (subject_slug, step_id)
);

CREATE TABLE IF NOT EXISTS notifications (
    id TEXT PRIMARY KEY,
    severity TEXT NOT NULL DEFAULT 'info',
    subject_slug TEXT NOT NULL DEFAULT '',
    target_step TEXT NOT NULL DEFAULT '',
    target_report_mode TEXT NOT NULL DEFAULT '',
    target_story_id TEXT NOT NULL DEFAULT '',
    title TEXT NOT NULL,
    detail TEXT NOT NULL DEFAULT '',
    action_label TEXT NOT NULL DEFAULT '',
    is_read INTEGER NOT NULL DEFAULT 0,
    created_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_notifications_unread ON notifications(is_read, created_at);

CREATE TABLE IF NOT EXISTS skills_mcp_registry (
    id TEXT PRIMARY KEY,
    kind TEXT NOT NULL DEFAULT 'skill',
    name TEXT NOT NULL,
    description TEXT NOT NULL DEFAULT '',
    connection_status TEXT NOT NULL DEFAULT 'available',
    internal_enabled INTEGER NOT NULL DEFAULT 1,
    external_enabled INTEGER NOT NULL DEFAULT 1,
    config_json TEXT NOT NULL DEFAULT '{}'
);

CREATE TABLE IF NOT EXISTS studio_settings (
    key TEXT PRIMARY KEY,
    value_json TEXT NOT NULL DEFAULT '{}',
    updated_at TEXT NOT NULL
);
