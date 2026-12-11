# GSD Phase 01 Plan: Foundation, Unified DB, `.studio/` MCP/CLI, Live SSE & 1-Subject Vertical Slice

**Goal:** Eliminate split-brain state, frozen UI, route drift, and multi-agent collisions, and prove Steps 0 to 2 + live SSE streaming end-to-end on `1` Golden Subject (`economy`) before scaling.
**Estimated Scope:** Tasks `T2.1..T2.9`, `T2.14..T2.19` (Core)

---

## Step-by-Step Build Sequence

### Step 1.1 - Schema Upgrade & Legacy Cutover (`Aniket`)
1. Extend `db/migrations/002_unified_factory.sql` with coordination & media tables: `active_locks` (TTL + `heartbeat_at`), `quarantine_tickets`, `chapter_checkpoints`, `continuity_ledger`, `agent_handoffs`, `media_assets`, `signoff_ledger`, plus `input_hash` / `prompt_version` / `rubric_version` columns on `step_runs`.
2. Build `tools/migrate_legacy_to_db.py`:
   - Supports `--dry-run` diffing, automatic timestamped local backup snapshot, SHA-256 duplicate detection (flagging the 3 same-named Modern History Drive copies noted by Researcher 2), and post-cutover parity check (book counts, TOC nodes, report statuses).
   - Enforces POSIX-relative paths and verifies `runtime/factory.db` is strictly outside any Google Drive sync path.

### Step 1.2 - Vendor-Neutral `.studio/` Control Plane (`Aniket`)
1. Scaffold `.studio/`:
   - `NORTH-STAR.md` (1-page immutable anchor), `skills/{book-craft,webapp-engineering,qa-and-judging}.md`, `contracts/{api_v2_openapi,state_schema,ui_and_event_schema}.json`, `pedagogy/styles/` (7 YAML packs including `comic_storyboard.yaml` incorporating Researcher 2's 5 truth guardrails), and `commands/{work-book,pilot-chapter,work-webapp,verify-all}.md`.
   - Thin adapters (`AGENTS.md`, `.kilorules`, `.cursor/`) pointing to `.studio/`.
2. Implement `tools/mcp/learning_studio_mcp.py` AND 1-to-1 `studio_cli.py` (`python -m studio_cli`) exposing the 10 shared actions (`get_mission_brief`, `claim_lock`, `release_lock`, `open_live_job`, `emit_live_event`, `get_style_fingerprint`, `get_step2_claims`, `save_artifact`, `run_gate_check`, `request_owner_gate`, plus `create_quarantine_ticket`, `save_checkpoint`, `record_handoff`).
3. Implement `.studio/hooks/pre_tool_use.py` & `post_tool_use.py` + Git pre-commit:
   - Hard-blocks `U+2013`/`U+2014`, banned `.phase-*` classes, legacy non-`<slug>` paths, unauthorized `is_accepted_toc`/`owner_signed` writes, and leaked secrets (`NEON_DATABASE_URL`, `.env`, API keys).
   - Refreshes `jobs.heartbeat_at` and posts progress to `POST /api/v2/jobs/events`.

### Step 1.3 - FastAPI Strangler-Fig Hot Routers, SSE & Job Control (`Aniket`)
1. Extract modular async FastAPI routers under `paper new nov/step0/routers/`:
   - `books.py`, `ingest.py`, `toc.py` (paginated `?parent_id=...` `< 100 ms`), `jobs_sse.py` (`POST /api/v2/jobs/events`, `GET /api/v2/events/stream`, `GET /api/v2/jobs/{job_id}/stream` with `Last-Event-ID` & 15s `: ping`, `POST /api/v2/jobs/{job_id}/cancel`), `agent_coordination.py`.
2. Wire missing routes (`/api/step0/amend-subject`, `/api/step1/gap-notification`, `/api/step3/ai-action`), collapse duplicate Step 1 accept endpoints to 1 canonical route, add `Content-Length` payload cap, replace 13 silent `except: pass` blocks, and wire `linked_subjects` -> `NEEDS_DELTA_REBUILD` fan-out.
3. Implement Startup & Heartbeat TTL **Zombie-Lock Reaper** (`RUNNING -> INTERRUPTED` + lock release) and cooperative `cancel_requested` checks.
4. Build `llm_runtime.py`: Context Budget Packer, Broken JSON/Truncated HTML Auto-Healer, version stamper, and provider RPM/TPM cooldown scheduler.

### Step 1.4 - Step 0/1/2 Hardening & Pre-Index PDF Normalization (`Aniket` + `Kilo`)
1. **Step 0 (`Aniket`):** Pre-Index PDF Layout Reconstruction (2-column reading order, hyphen rejoin, header/footer strip, Unicode NFC, Markdown/JSON tables), single-book Delta Re-Index, `0E` Quarantine Tickets (`Vision_2021_Modern_History.pdf`, misclassified files), and `book_profile.yaml` selector.
2. **Step 1 (`Kilo`):** Fix `story_builder.py` (`economy` `PART_MAPS` + subject-domain guard stopping Polity title leaks), close `1E -> 0C` research auto-registration + delta `1A..1D` rebuild, and enforce Hard Frozen-TOC Lock after manual Owner Accept (`1G`).
3. **Step 2 (`Aniket` + `Kilo`):** Pre-placement Front-Matter Filter (`economy` `83.0% -> >= 90%`), pauseable Orphan Cluster Triage Queue (`2E`), explicit `ca_01..06` node binding (`2F`), and wired `compute_dirty_units()`.

### Step 1.5 - Persistent Top Shell, `<LiveAgentDock />` & Workspaces 1-3 (`Kilo`)
1. Refactor frontend shell (`React + Vite + Tailwind + shadcn/ui + TanStack Query/Virtual`, `< 150 KB` initial bundle):
   - Persistent Top Shell: Book Switcher + Profile Badge, 7-Stop Stepper, Router Health Pill, `Ctrl+K` quick-jump, collapsible dual-mode `<LiveAgentDock />` (`mode="book"` + `mode="webapp"`, `<= 4 renders/sec`, Pause/Stop button, pulsing amber "Review & Decide" Owner gate handoff).
   - Workspace 1 (Studio Home + `+ New Book Wizard`), Workspace 2 (Sources & Quarantine Desk), Workspace 3 (**Story-First `story.json` primary view**, lazy `skeleton.json` tab, `1E` Gap Drawer, Pre-Accept TOC Diff).

---

## Phase 1 Exit Gate (Must All PASS Before Phase 2)
- `migrate_legacy_to_db.py --dry-run` + sandbox Migration Parity test = `PASS` (`0` data loss).
- `test_api_ui_contract.py` = `100%` route parity against auto-generated `api_v2_openapi.json`.
- `pytest` unit + DB lock race + Zombie Reaper + Hook guardrail tests = `100%` PASS.
- `economy` runs cleanly through Step 0 -> Step 1 -> Step 2 with live SSE animation in `<LiveAgentDock />`, atomic 3-report bundles visible in UI, and manual Owner gates strictly `PENDING_M4_REVIEW`.
