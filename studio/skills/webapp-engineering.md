# Skill: webapp-engineering (.studio/skills/webapp-engineering.md)

Maintained for all Universal Book Studio coding agents (Kilo, Aniket, Qoder, Researcher 2, and background workers).

## Purpose
Specify backend, database, frontend, and real-time event architecture for the Universal Book Studio Webapp (`mode="webapp"`).

## Backend Architecture: FastAPI v2 Routers
- Organize all v2 HTTP endpoints under modular FastAPI routers prefixed with `/api/v2/` (conformant to `.studio/contracts/api_v2_openapi.json`):
  - `projects` - per-`<slug>` book workspace lifecycle, metadata, and charter management
  - `chapters` - chapter drafts, `human_locked` edit protection, and diff snapshots
  - `gates` - manual Owner gate status (`PENDING_M4_REVIEW` -> `APPROVED` only via explicit Owner signature; `auto_signed: false` enforced in server logic)
  - `qa` - trigger and inspect 6-layer + 7 in-between QA runs, `step_critic`, `ai_judge`, and quarantine tickets
  - `jobs` - background worker job status, `POST /api/v2/jobs/events` ingestion, and `GET /api/v2/jobs/stream` SSE stream
  - `exports` - Digital PDF, Print PDF, and read-only `story_seed.json` export endpoints
- Validate all payloads with strict Pydantic v2 models matching `.studio/contracts/state_schema.json` and `.studio/contracts/ui_and_event_schema.json`.
- Never allow an API route to auto-approve Owner gates or write to legacy global paths.

## Single Active Database Outside Drive Sync
- **Local mode:** SQLite in WAL mode (`PRAGMA journal_mode=WAL; PRAGMA foreign_keys=ON; PRAGMA busy_timeout=5000;`) stored at `runtime/factory.db`, strictly **outside** Google Drive sync folders to prevent sync corruption and lock contention.
- **Cloud mode:** Neon Postgres activated solely when `NEON_DATABASE_URL` is configured.
- **Zero dual-write:** Exactly one active database backend runs per process. Use explicit snapshot/migration scripts when syncing environments.
- Never commit `.env` files, DSNs, or API keys.

## Frontend Architecture: 6-Workspace React / Tiptap / React Flow UI (`< 150 KB`)
- Keep the initial gzipped JavaScript bundle strictly **under `150 KB`** via route-level code splitting, lazy loading heavy editors/graphs, and zero bloated UI frameworks.
- Organize the studio into **6 calm, focused Workspaces**:
  1. **Charter & TOC Workspace** - `TopicGoalCharter` editor, Style Pack composer, and Step 0 / Step 1 Owner gate review.
  2. **Chapter Studio (Tiptap)** - Rich prose editing with `human_locked` block indicators, inline source citations, and zero-dash live linting.
  3. **Visual & Flow Graph (React Flow)** - Causal map, 2-Layer TopoJSON preview, Lane 1 SVG `data-step` stepper, and Media Waterfall inspector.
  4. **Pilot & QA Console** - Step 2.5 pilot calibration, 6-layer + 7 in-between QA matrix, `step_critic` / `ai_judge` scores, and quarantine queue.
  5. **Print & Export Desk** - Digital/Print PDF pagination preview (`break-inside: avoid`), preflight checks (`5B-Preflight`), and `story_seed.json` export.
  6. **Control Plane & Handoffs** - Active resource locks, agent handoff log (Kilo, Aniket, Qoder, Researcher 2), and suggestion resolution queue.

## Real-Time Observability: SSE `LiveAgentDock`
- Stream structured job and hook events over Server-Sent Events (`GET /api/v2/jobs/stream`) conforming to `.studio/contracts/ui_and_event_schema.json`.
- `LiveAgentDock` displays active agent heartbeats, tool outcomes, lock acquisitions, QA progress, and Owner-gate alerts with automatic reconnect (`Last-Event-ID`) and bounded ring-buffer history so the UI remains fast and calm.
