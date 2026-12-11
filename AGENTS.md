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
