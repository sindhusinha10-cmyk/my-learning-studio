-- Learning Studio initial Neon Postgres schema (001_init.sql)
-- Enforces manual Owner-only gate acceptance and private-only raw source storage.

CREATE TABLE IF NOT EXISTS subjects (
    slug TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'NOT_RUN'
        CHECK (status IN ('PASS', 'FAIL', 'BLOCKED', 'NOT_RUN', 'PENDING', 'NO_EVIDENCE')),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS source_books (
    book_id TEXT PRIMARY KEY,
    subject_slug TEXT NOT NULL REFERENCES subjects(slug) ON DELETE CASCADE,
    title TEXT NOT NULL,
    source_sha256 TEXT NOT NULL UNIQUE,
    archive_path TEXT,
    gdrive_folder_id TEXT,
    is_private_source BOOLEAN NOT NULL DEFAULT TRUE,
    md_ready BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT private_sources_only CHECK (is_private_source = TRUE)
);

CREATE TABLE IF NOT EXISTS pipeline_gates (
    gate_id TEXT PRIMARY KEY,
    subject_slug TEXT NOT NULL REFERENCES subjects(slug) ON DELETE CASCADE,
    stage TEXT NOT NULL CHECK (stage IN ('step0', 'step1', 'step2', 'step3', 'step4', 'step5')),
    gate_name TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'PENDING'
        CHECK (status IN ('PENDING', 'HELD_STEP3', 'ACCEPTED', 'REJECTED', 'BLOCKED')),
    decided_by TEXT,
    decided_at TIMESTAMPTZ,
    artifact_sha256 TEXT,
    notes TEXT,
    CONSTRAINT owner_only_accept CHECK (
        status <> 'ACCEPTED' OR (decided_by = 'Owner' AND decided_at IS NOT NULL)
    )
);

CREATE TABLE IF NOT EXISTS step1_validation_runs (
    run_id TEXT PRIMARY KEY,
    subject_slug TEXT NOT NULL REFERENCES subjects(slug) ON DELETE CASCADE,
    state TEXT NOT NULL CHECK (state IN ('PASS', 'FAIL', 'NO_EVIDENCE', 'NOT_RUN')),
    ok BOOLEAN,
    checks_total INTEGER NOT NULL DEFAULT 0,
    checks_passed INTEGER NOT NULL DEFAULT 0,
    fiction_segments INTEGER NOT NULL DEFAULT 0,
    coverage_pct NUMERIC(5, 2),
    report_json JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_source_books_subject ON source_books(subject_slug);
CREATE INDEX IF NOT EXISTS idx_pipeline_gates_subject_stage ON pipeline_gates(subject_slug, stage);
CREATE INDEX IF NOT EXISTS idx_step1_runs_subject_created ON step1_validation_runs(subject_slug, created_at DESC);
