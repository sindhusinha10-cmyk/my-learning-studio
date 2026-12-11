# GSD Live State

**Date:** 2026-12-12
**Branch:** `arena/deepai-master-factory`
**Active Spec:** `.specify/specs/003-unified-fast-architecture-and-audit/` (**SPEC + GSD PLANNING 100% COMPLETE & FROZEN**)
**Master Audit:** `.specify/specs/003-unified-fast-architecture-and-audit/DEEP-INSPECTION-AUDIT.md`

## Approved Architecture & Governance Invariants (Locked)
1. **Single Active DB per Environment (No Dual-Write):** `db_store.py` uses SQLite WAL (`runtime/factory.db`, strictly outside live Google Drive sync) locally OR Neon Postgres when `NEON_DATABASE_URL` is set. Explicit one-way backup via `tools/db_snapshot_push.py`.
2. **Git = Sole Code/Spec/Test Truth:** Keep active Git worktrees and SQLite strictly outside live Google Drive sync. **ZERO Google Drive writes** until Phase 1 Exit Gate passes on `economy` and Owner explicitly approves pushing.
3. **Vendor-Neutral Multi-Agent Control Plane:** `.studio/` Shared Resource Registry + `learning_studio_mcp.py` / `studio_cli.py` 1-to-1 parity serving **Aniket, Kilo, Qoder, Researcher 2**, and local workers.
4. **Pedagogy & Media Integrity (`TEACHING-STANDARD-02.md` + Researcher 2 Review):**
   - "Freedom in Form, Rigor in Outcomes": ban `.phase-trigger`, `.phase-mech`, `.phase-mechanism`, `.phase-outcome`, `.phase-trap`; never enforce rigid beat or visual quotas.
   - Optional SVG callout overlays only when annotations add teaching value (never force plain raster images inside SVG).
   - Hard-reject third-party copyrighted stock/publisher logos, watermarks, `CC-BY-NC`, and unknown licenses; **never** crop or hide third-party logos/credits.
   - Mandatory AI disclosure (`CRIT-MEDIA-DISC`) on `AI_GENERATED_IMAGINATION`.
   - Print SVG font floor `>= 12px (9pt at 96 DPI)` and initial JS bundle `< 150 KB gzipped`.
5. **Hygiene & Ownership:** `0` `U+2013`/`U+2014` dashes across all files, `0` leaked secrets, `human_locked: true` Owner-edit protection, and 4 manual-only Owner gates.

## Owner Gates (Manual Only - Never Auto-Signed)
- `step0_accept`: `PENDING_M4_REVIEW`
- `step1_accept_toc`: `PENDING_M4_REVIEW` (`is_accepted_toc: false`)
- `pilot_calibration` (Step 2.5): `PENDING_M4_REVIEW`
- `step5_signoff`: `PENDING_M4_REVIEW` (`owner_signed: false`)

## Verified Local Implementation Status (40/40 Unit Tests PASS)
- **Test Suites (5/5 PASS):**
  - `paper new nov/testing/test_db_store_and_reports.py`: **11/11 PASS**
  - `paper new nov/testing/test_api_ui_contract.py`: **2/2 PASS**
  - `paper new nov/testing/test_phase1_control_plane.py`: **7/7 PASS**
  - `paper new nov/testing/test_quality_gate_v2.py`: **9/9 PASS**
  - `paper new nov/testing/test_visual_and_commercial.py`: **11/11 PASS**
- **Hygiene Audit (66 Files Scanned):** `0` `U+2013`/`U+2014` dashes, `0` leaked secrets, `0` Drive writes.
- **Completed Local Tracks:**
  - Spec-Kit `003` (`17` `.md` docs) + GSD `.planning/` (`ROADMAP.md`, `STATE.md`, Phases `00` through `05`).
  - Phase 1 Core DB/Runtime/MCP/CLI/Router (`003_control_plane_and_media.sql`, `control_plane_mixin.py`, `db_store.py`, `migrate_legacy_to_db.py`, `learning_studio_mcp.py`, `studio_cli.py`, `factory_v2.py`, `llm_runtime.py`, `pdf_normalizer.py`).
  - Vendor-Neutral `.studio/` Control Plane (`21` files + `AGENTS.md` + `.kilorules`).
  - Phase 2 Quality Gate & Readiness (`step3/quality_gate.py`, `step3/book_readiness_v2.py`).
  - Phase 3 Visual SVG Engine & Commercial Release (`step4/visual_svg_engine.py`, `step4/commercial_release.py`).
  - Six-Workspace Editorial Studio UI (`frontend/src/studio_v2/`: `7` modular JSX/JS files).

## Honest Gap List (Pending on User's Real Local Git Checkout)
1. **Phase 0 Local Prep:** `staged_update_2026-12-11.zip` and `claude.md` were absent from the sandbox copy; must be run on the user's real Git checkout.
2. **Live Server & Frontend Wiring:** Mount `factory_v2.py` into live `server.py` (with `Content-Length` cap and boot recovery), mount `StudioShell` in `frontend/src/App.jsx` behind a `/studio-v2` route or feature flag alongside legacy `Step0View`/`Step1View`, and verify `< 150 KB` gzipped Vite bundle size.
3. **Live Pipeline & External Validation:** Run live `economy` Step 0 -> 1 -> 2 -> 2.5 -> 3-4 -> 5B test, Kilo's `story_builder.py` / `step_critic.py` live wiring, Playwright visual/font-floor preflight, and Researcher 2's blind `S-Transfer` + `JUDGE-CALIBRATION-BENCHMARK-01.md` sign-off.
4. **Drive Disambiguation:** Confirm SHA-256 of the 3 Modern History Drive copies before linking canonical inputs.

## Next Execution Step
Execute `.planning/phases/05-LIVE-INTEGRATION-ROLLOUT-AND-ANIMATION-HANDOFF-PLAN.md` starting at Phase 0 on the local Git checkout.
