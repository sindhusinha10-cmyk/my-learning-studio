# GSD Roadmap: Universal Commercial Book Studio & Multi-Agent Factory

**Branch:** `arena/deepai-master-factory`
**Last Updated:** 2026-12-12
**Active Priority:** Milestone M3 (`003-unified-fast-architecture-and-audit`, APPROVED + 5 Reconciliations Locked)

## Milestones Overview

### M1: Webapp Scaling & Quality Evaluator (`001-webapp-scaling-and-quality`)
- **Status:** COMPLETED / ABSORBED INTO M3
- **Delivered:** `system_health.py` router, `step4/quality_evaluator.py`, geo `catalog.json`, Spec-Kit `001`. Remaining DB, modular router, and caching work moved cleanly into M3.

### M2: Step 0 Material Linking & Step 1 TOC Repair (`002-step0-linking-step1-toc-fixes`)
- **Status:** COMPLETED / ABSORBED INTO M3
- **Delivered:** `material_linker.py`, `fix_toc_validation.py`, frozen-TOC guard, unified `Step0View.jsx` / `Step1View.jsx`, 27 sourced research and CA books, plus `staged_update_2026-12-11.zip` (`geography`/`science` canonical topics & syllabi + `ca_01..06` `linked_subjects` bringing `economy` to `100.0%` `127/127`).

### M3: Universal Book Studio Architecture, Quality, Visuals & 6-Workspace UI (`003-unified-fast-architecture-and-audit`) [ACTIVE P0]

- **Phase 0: Local Git Checkout Prep & Hygiene [PENDING ON LOCAL GIT CHECKOUT]**
  - Unzip `staged_update_2026-12-11.zip` on the local Git checkout (not present in sandbox copy).
  - Clean any `U+2013`/`U+2014` dashes in local `claude.md` / repo docs.
  - Run SHA-256 disambiguation on the 3 same-named Modern History Drive copies (Candidate A provisional per Researcher 2's `MODERN-HISTORY-DRIVE-COPY-DISAMBIGUATION-01.md`).
  - Lock Git worktree outside live Google Drive sync; keep zero Drive writes until Phase 1 Exit Gate passes on `economy`.

- **Phase 1: Foundation, Single-Active DB, Vendor-Neutral Control Plane, MCP/CLI & SSE Router [BUILT & VERIFIED LOCALLY - 20/20 CORE TESTS PASS]**
  - Single-active DB (`runtime/factory.db` SQLite WAL locally OR Neon Postgres via `NEON_DATABASE_URL`; never dual-write) with `003_control_plane_and_media.sql` (unified `active_locks`, `suggestions`, `quarantine_tickets`, `chapter_checkpoints`, `continuity_ledger`, `agent_handoffs`, `media_assets`, `signoff_ledger`, `pilot_calibration` 4th manual Owner gate, `subjects.series_id`, `subjects.code_repo_links_json`, `human_locked` protection).
  - `tools/migrate_legacy_to_db.py` (dry-run, auto-backup, Drive-sync check, SHA-256 duplicate detection) + `tools/mcp/learning_studio_mcp.py` + 1-to-1 CLI mirror `tools/studio_cli.py`.
  - Vendor-neutral `.studio/` control plane (21 files: `NORTH-STAR.md`, 4 skills, 7 YAML style packs including `comic_storyboard.yaml` with Researcher 2's 5 truth guardrails, `topic_goal_charter.schema.json`, 3 canonical contracts, 4 commands, `pre_tool_use.py` + `post_tool_use.py`, `AGENTS.md`, `.kilorules`).
  - `paper new nov/step0/routers/factory_v2.py` (boot-time lock reaper + interrupted-job recovery, SSE live streams, suggestions apply/dismiss, quarantine inbox) + `llm_runtime.py` + `pdf_normalizer.py`.

- **Phase 2: Book Quality, Active Critics, Multi-Domain Readiness & 6-Workspace Editorial UI [BUILT & VERIFIED LOCALLY - 9/9 QUALITY TESTS PASS + 7 UI MODULES VERIFIED]**
  - `step3/quality_gate.py`: Replaces all 5 static `ADVISORY` stubs (`CRIT-STAKES`, `CRIT-FLOW`, `CRIT-FRAME`, `CRIT-DATE`, `CRIT-MP`) with active checks under `TEACHING-STANDARD-02.md`, plus `AC-STORY-06` claim-lineage/quote grounding, 3C/4C verbatim-copy copyright guard, hard `NEEDS_CLEAN_REGEN` quarantine for banned `phase-*` tokens, P11 cross-chapter/cross-subject consistency, max-2-retry `OWNER_TRIAGE` circuit breaker, and proactive `suggestions[]`.
  - `step3/book_readiness_v2.py`: Multi-domain readiness (`exam_psc`, `current_affairs`, `technical` with `ast.parse` Python verification, `general`).
  - `frontend/src/studio_v2/`: 7 modular React JSX/JS files (`StudioShell.jsx`, `LiveAgentDock.jsx`, `SubstepPipelineTrack.jsx`, `StepReportBar.jsx`, `SuggestionCards.jsx`, `Workspaces.jsx`, `index.js`) with warm `#FAF8F5`/`#1E293B` Editorial Desk theme, throttled SSE (`<= 4 renders/sec`), `Ctrl+K` quick-jump, `J`/`K`/`A`/`E`/`R` shortcuts, X-Ray Grounding Lens, Documentary Storyboard Filmstrip, 2-Layer Map Label Editor, and `Export Story Seed JSON`.

- **Phase 3: Visual SVG Engine, Commercial Preflight, Errata Patcher & Story Seed [BUILT & VERIFIED LOCALLY - 11/11 VISUAL/COMMERCIAL TESTS PASS]**
  - `step4/visual_svg_engine.py`: Lane 1 deterministic SVG compiler (`>= 12px` / 9pt at 96 DPI font floor, semantic `<g data-step="...">` animation layers, XSS sanitization), auto-split mega-infographics, 2-Layer SVG Map Composer, and optional annotated image-overlay frames (per Researcher 2's review: never forcing plain rasters into SVG).
  - `step4/commercial_release.py`: `CRIT-COMM-LIC` (hard-rejecting `CC-BY-NC`, unknown licenses, third-party watermarks, and logo-cropping attempts), `CRIT-MEDIA-DISC`, `CRIT-IMG-QUAL`, `5B-Preflight` (keeping `owner_signed=False` until manual Owner sign-off), P15 surgical errata patcher (`v1.0 -> v1.1` respecting `human_locked`), and read-only `export_story_seed()` (`story_seed.json`).

- **Phase 4: End-to-End Book-to-Animation Contract, Series Universe & Proactive Suggestions [SPECIFIED & WIRED LOCALLY]**
  - Single traceable content model (`Source -> Claim -> Chapter Beat -> Optional Visual/SVG -> Commercial Book -> Read-Only Story Seed JSON`).
  - Shared `series/<series_slug>/` (`world_bible.md`, `characters/`, `visual_style_sheet.yaml`) and read-only `shared_inputs/code_repos/` mounts.
  - Proactive Suggestion Engine across Steps 0-5 (`suggestions` table + MCP/CLI + REST + 1-click UI cards).

- **Phase 5: Live Git Checkout Integration, Parallel Agent Rollout, Economy Exit Gate & Cartoon Studio Boundary [NEXT EXECUTION RUNBOOK]**
  - Wire `factory_v2.py` into live `server.py` (strangler-fig mount, `Content-Length` cap, boot recovery) and mount `StudioShell` alongside legacy `Step0View`/`Step1View` in `frontend/src/App.jsx`.
  - Execute zero-overlap parallel rollout across **Aniket**, **Kilo**, **Qoder**, and **Researcher 2** (blind `S-Transfer` + `JUDGE-CALIBRATION-BENCHMARK-01.md` validation).
  - Pass Phase 1 Exit Gate on `economy` (Steps 0 -> 1 -> 2 + live SSE + 100% API-UI route parity) and get explicit Owner sign-off before any Google Drive push.

### M4: Separate Cartoon & Video Studio Webapp [FUTURE - STRICTLY DECOUPLED]
- Consumes read-only `story_seed.json` (`schema_version: "story_seed.v1"`) exported from Step 5.
- Maintains its own animation-specific review gates, voice/motion pacing, and learner testing without adding video complexity to the Book Studio Webapp.
