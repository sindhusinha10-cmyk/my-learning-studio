# Step0 backend (Milestone 1)

Local FastAPI service for the Step0 catalog. Run from this directory:

    set STEP0_TOKEN=<random secret>
    python -m step0_backend            # binds 127.0.0.1:8765 by default
    python -m pytest -q tests

Configuration (environment): `STEP0_TOKEN` (required), `STEP0_DB`, `STEP0_SOURCE_ROOTS`,
`STEP0_TRANSCRIPT_ROOTS` (`alias=absolute path;...`). Runtime data lives in `runtime/` (gitignored).

Implemented: health, capabilities, subjects, books, book transcript candidates, transcript list/detail,
bounded UTF-8 preview, download with SHA-256 header, scan (token required), import events.
Transcripts are registered as EXISTING_UNVERIFIED and are never bound to a book automatically.
All other planned operations return 501 NOT_IMPLEMENTED.
