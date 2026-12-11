# Command: work-webapp (.studio/commands/work-webapp.md)

Standard workflow for Kilo, Aniket, Qoder, Researcher 2, and all coding agents operating in `mode="webapp"`.

## Startup Protocol
1. Read `.studio/NORTH-STAR.md` and `.studio/skills/webapp-engineering.md`.
2. Fetch the mission brief via `python3 tools/studio_cli.py brief --mode webapp`.
3. Claim resource locks before editing routers, schemas, or UI workspaces.

## Execution Steps
1. **Contract-First Development:** Align all backend routes and frontend types with `.studio/contracts/api_v2_openapi.json`, `.studio/contracts/state_schema.json`, and `.studio/contracts/ui_and_event_schema.json`.
2. **Backend (FastAPI v2):** Keep routers modular under `/api/v2/`, enforce `auto_signed: false` on all Owner gates, and enforce `409 Conflict` protection on `human_locked: true` edits.
3. **Single Active DB:** Use SQLite WAL (`runtime/factory.db` outside Google Drive sync) locally or Neon Postgres when `NEON_DATABASE_URL` is set. Never dual-write and never commit secrets or `.env` files.
4. **Frontend (6-Workspace UI):** Maintain the calm 6-Workspace React / Tiptap / React Flow architecture with initial gzipped JS bundle strictly `< 150 KB` and resilient SSE streaming in `LiveAgentDock`.
5. **Hooks & Telemetry:** Validate edited files with `.studio/hooks/pre_tool_use.py` and report completion events via `.studio/hooks/post_tool_use.py` to `POST /api/v2/jobs/events` (or `db_store`).
6. **Verify & Handoff:** Run `.studio/commands/verify-all.md` checks, record a handoff via `record-handoff`, and release all locks.
