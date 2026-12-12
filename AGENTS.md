# CANONICAL STACK LOCK - READ THIS FIRST

- ONLY Canonical Server: `paper new nov/step0/server.py` on Port `8089`.
- ONLY Canonical UI: `paper new nov/frontend/src/studio_v2/` served at `http://localhost:8089/#/home`.
- Deprecated and Archived (NEVER RUN): `webapp/` (port 3000), `subjects/polity/app.py` (port 8095), `work/researcher-2/auditor3-coordination/`, and the legacy `HomeView.jsx`.
- NOT deprecated: `paper new nov/backend/step0_backend/` is a LIVE library dependency of the
  canonical pipeline. It is imported by `paper new nov/step1/service.py`,
  `paper new nov/step2/service.py`, `paper new nov/backend/migrations/env.py` and the backend
  tests. Never move, archive, or delete it. It is a module, not a server, and must not be started.
- Drive Sync Isolation: NEVER install `node_modules`, `.venv`, caches, or a live SQLite DB inside the Drive-synced repo folder.

The deprecated items listed above have been moved to `_legacy_archive/`. They are
archived history only. Never start, import, or restore them. Any runbook, prompt, or
doc that still names port 3000 or port 8095 is stale and must not be followed.

---

# AGENTS.md - Thin Vendor-Neutral Studio Adapter

Every coding agent (Kilo, Aniket, Qoder, Researcher 2, and all background or IDE workers) MUST treat `.studio/NORTH-STAR.md` as the single immutable source of truth.

## Mandatory Startup Sequence
1. Read `.studio/NORTH-STAR.md`.
2. Load the matching command runbook:
   - Book authoring: `.studio/commands/work-book.md` and `.studio/commands/pilot-chapter.md`
   - Webapp engineering: `.studio/commands/work-webapp.md`
   - Verification: `.studio/commands/verify-all.md`
3. Load relevant skills from `.studio/skills/` (`book-craft.md`, `visual-svg-composer.md`, `webapp-engineering.md`, `qa-and-judging.md`).
4. Validate against contracts in `.studio/contracts/` and `.studio/pedagogy/`.
5. Run `.studio/hooks/pre_tool_use.py` before/on writes and `.studio/hooks/post_tool_use.py` to emit heartbeats to `POST /api/v2/jobs/events` or `db_store`.

## Non-Negotiable Reminders
- Zero `U+2013` (en-dash) and zero `U+2014` (em-dash); plain ASCII `-` only.
- Owner gates (`step0_accept`, `step1_accept_toc`, `pilot_calibration`, `step5_signoff`) remain `PENDING_M4_REVIEW` with `auto_signed: false` until manually signed by the Owner.
- Single active DB outside Drive sync (`runtime/factory.db` SQLite WAL locally, or Neon Postgres when `NEON_DATABASE_URL` is set).
- Per-`<slug>` isolation under `work/<slug>/`; never overwrite `human_locked: true` Owner edits.

## Environment & Process Policy (AVD vs. Legion Desktop)
- **On AVD (Azure Virtual Desktop - restricted/managed environment):**
  - NEVER install auto-startup scripts, Task Scheduler jobs, or persistent background daemons. Server start/stop is strictly manual.
  - Bind strictly to loopback `127.0.0.1:8089` (NEVER `0.0.0.0`).
  - Run all Playwright checks strictly `headless: true` and launch Windows test helpers with `CREATE_NO_WINDOW` on ephemeral ports (e.g. `18089`) so no visible CMD/browser popups appear and live `127.0.0.1:8089` is never killed or restarted.
- **On Personal Legion Desktop (`LEGION`):**
  - Optional auto-start shortcuts, visible Playwright debugging (`headless: false`), and Tailscale/LAN `--host 0.0.0.0` (strictly with `STEP0_PASSWORD` set) are permitted.
- **Universal Agent Rules (Both Machines):**
  - Reason from first principles, verify real paths before editing, deploy parallel subagents on strictly disjoint file slices, and independently verify claims before committing.
  - Pull/rebase first, stage only your own slice, never touch another agent's uncommitted files, keep `node_modules`/`.venv`/DB outside Drive-synced folders, never stage/commit `secrets.env`, and check `/api/v2/work-inbox` for open Owner notes.
