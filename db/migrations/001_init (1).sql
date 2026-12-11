-- Learning Studio Neon Postgres Initial Schema (001_init.sql)
-- Static HTML book reading remains 100% independent of this database.
-- Zero U+2013 / U+2014 dashes.

CREATE TABLE IF NOT EXISTS subjects (
    subject_slug TEXT PRIMARY KEY,
    display_name TEXT NOT NULL,
    current_step INTEGER NOT NULL DEFAULT 0 CHECK (current_step BETWEEN 0 AND 5),
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS books (
    book_id TEXT PRIMARY KEY,
    subject_slug TEXT NOT NULL REFERENCES subjects(subject_slug) ON DELETE CASCADE,
    title TEXT NOT NULL,
    source_sha256 TEXT NOT NULL,
    archive_path TEXT,
    step0_status TEXT NOT NULL DEFAULT 'PENDING',
    page_count INTEGER,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE (subject_slug, source_sha256)
);

CREATE TABLE IF NOT EXISTS pipeline_runs (
    run_id TEXT PRIMARY KEY,
    subject_slug TEXT NOT NULL REFERENCES subjects(subject_slug) ON DELETE CASCADE,
    step_no INTEGER NOT NULL CHECK (step_no BETWEEN 0 AND 5),
    status TEXT NOT NULL CHECK (status IN ('PENDING', 'RUNNING', 'PASS', 'FAIL', 'NO_EVIDENCE', 'NOT_RUN')),
    git_commit TEXT,
    started_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    finished_at TIMESTAMPTZ
);

CREATE TABLE IF NOT EXISTS step_gates (
    gate_id TEXT PRIMARY KEY,
    subject_slug TEXT NOT NULL REFERENCES subjects(subject_slug) ON DELETE CASCADE,
    gate_name TEXT NOT NULL CHECK (gate_name IN ('step1_accept_toc', 'step5_signoff')),
    status TEXT NOT NULL DEFAULT 'PENDING' CHECK (status IN ('PENDING', 'ACCEPTED', 'REJECTED')),
    decided_by TEXT,
    artifact_sha256 TEXT,
    decided_at TIMESTAMPTZ,
    CONSTRAINT owner_only_accept CHECK (
        status <> 'ACCEPTED' OR (decided_by = 'Owner' AND decided_at IS NOT NULL)
    )
);

CREATE TABLE IF NOT EXISTS validation_reports (
    report_id TEXT PRIMARY KEY,
    subject_slug TEXT NOT NULL REFERENCES subjects(subject_slug) ON DELETE CASCADE,
    step_no INTEGER NOT NULL CHECK (step_no BETWEEN 0 AND 5),
    kind TEXT NOT NULL CHECK (kind IN ('implementation', 'testing', 'validation')),
    ok BOOLEAN,
    state TEXT NOT NULL CHECK (state IN ('PASS', 'FAIL', 'NO_EVIDENCE', 'NOT_RUN')),
    payload JSONB NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS drive_assets (
    asset_id TEXT PRIMARY KEY,
    subject_slug TEXT NOT NULL REFERENCES subjects(subject_slug) ON DELETE CASCADE,
    asset_kind TEXT NOT NULL CHECK (asset_kind IN ('raw_source_pdf', 'book_html', 'book_proof_pdf', 'allure_report', 'validation_json')),
    drive_file_id TEXT,
    visibility TEXT NOT NULL DEFAULT 'private' CHECK (visibility IN ('private', 'shared_outputs')),
    sha256 TEXT NOT NULL,
    synced_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT private_sources_only CHECK (
        asset_kind <> 'raw_source_pdf' OR visibility = 'private'
    )
);
