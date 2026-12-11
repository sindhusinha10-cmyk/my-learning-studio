# Implementation Plan: Fast, Unified Architecture, Sub-Pipelines & Live UI (Spec-Kit 003)

**Date:** 2026-12-11
**Status:** APPROVED
**Target Runtime:** Port `8089` (Incremental Strangler-Fig migration from `server.py` to modular FastAPI/Uvicorn routers + Vite React Frontend)
**Storage:** Single Active DB per Environment: SQLite WAL (`runtime/factory.db`) by default OR Neon Postgres (`NEON_DATABASE_URL`) directly (never dual-write). Explicit one-way backup via `tools/db_snapshot_push.py`.

## 1. Target Architecture

```text
[ React + Vite Frontend (React.lazy, <LiveAgentDock/>, <SubstepPipelineTrack/>, <StepReportBar/>) ]
                                        |
                    HTTP/JSON + SSE (text/event-stream) on Port 8089
                                        |
[ Strangler-Fig Backend: Hot Read Routers + Async Job Runner (202 Accepted) -> FastAPI ]
                  |                                         |
    [ Background Workers + SSE Bus ]             [ db_store.py (8 Tables, ACID) ]
    (Cancelable, Checkpointed Substeps)          (SQLite WAL OR Neon Postgres)
                  |                                         |
    [ Per-Subject Disk Store: work/subjects/<slug>/{books,step1..step5,reports}/ ]
```

## 2. Canonical 15-Table Schema (`002_unified_factory.sql` + `003_control_plane_and_media.sql`)

Portable across SQLite WAL and Neon Postgres:
1. `subjects` (`slug`, `label`, `domain_type`: `exam_psc`/`technical`/`general`, `is_active`)
2. `books` (`book_id`, `subject_slug`, `title`, `source_type`, `md_path` POSIX relative, `sha256`, `pages_count`, `status`, `linked_subjects_json`, `step0_meta_json`)
3. `material_links` (`link_id`, `source_subject`, `book_id`, `target_subject`, `link_role`)
4. `step_runs` (`run_id`, `subject_slug`, `step`, `verdict`: `PASS`/`FAIL`/`STALE`/`RUNNING`/`NOT_RUN`, `summary_json`, `git_sha`)
5. `step_reports` (`report_id`, `run_id`, `subject_slug`, `step`, `kind`: `implementation`/`testing`/`validation`, `status`, `checks_passed`, `checks_total`, `payload_json`)
6. `owner_gates` (`subject_slug`, `gate_name`, `status`: `PENDING_M4_REVIEW`/`ACCEPTED`/`REJECTED`, `accepted_by`, `accepted_at`, `artifact_sha256`)
7. `jobs` (`job_id`, `subject_slug`, `job_type`, `status`, `progress_pct`, `message`, `result_json`)
8. `job_events` (`event_id`, `seq`, `job_id`, `subject_slug`, `step`, `substep`, `agent_name`, `model`, `status`, `progress_pct`, `current_item`, `total_items`, `detail`, `elapsed_ms`, `created_at`)

## 3. Approved 4-Phase Execution Plan

- **Phase 0 (Local Hygiene, Unzip & Git Truth):** Unzip `staged_update_2026-12-11.zip` (brings `canonical_topics.{geography,science}.json`, `syllabus/{geography,science}.json`, and `ca_01..06` `linked_subjects` with `economy` at `100.0%` `127/127`), merge `specs/` into `.specify/specs/`, clean `claude.md` em-dashes, lock Git (`arena/deepai-master-factory`) as sole code/spec/test truth, keep Drive changes deferred until Owner sign-off.
- **Phase 1 (Single-Active-DB + Atomic Reports + `job_events` + Stale Cascade + Contract Guard):** [DONE LOCALLY - `12/12` TESTS PASS] `002_unified_factory.sql`, `db_store.py` (`record_step_bundle()`, `create_job()`, `emit_job_event()`, `list_job_events()`, `cancel_job()`, `mark_downstream_stale()`, POSIX path normalizer, strict slug validation), `tools/db_snapshot_push.py`, `test_api_ui_contract.py`.
- **Phase 2 (Strangler-Fig Backend Routes, Live SSE, Concurrency/Safety & Step 0/1 Hardening):**
  - Wire `db_store.py`, `record_step_bundle()`, `GET /api/v2/jobs/{job_id}/stream` (SSE), `POST /api/v2/jobs/{job_id}/cancel`, `GET /api/v2/subjects/{slug}/steps/{step}/reports`, and missing routes (`/api/step0/amend-subject`, `/api/step1/gap-notification`, `/api/step3/ai-action`) into `server.py`.
  - Fix concurrency/robustness: replace unlocked `ThreadingHTTPServer` JSON writes with DB transactions, remove 13 silent `except: pass` blocks, add `Content-Length` body cap, collapse duplicate Step 1 accept routes, auto-hook `material_linker`, and wire `linked_subjects` -> `mark_downstream_stale()`.
  - Apply all 5 `HANDOFF-CLAUDE-KILO` hardening fixes and run Step 0 + Step 1 through `record_step_bundle()` across all active subjects (`economy`, `polity`, `modern-history`, `current_affairs`, `geography`, `science`) so UI displays live reports before Owner manual TOC acceptance.
- **Phase 3 (FastAPI Hot Routers, Animated Live UI & Step 2-5 Sub-Pipeline Closure):**
  - Extract hot read routers (`/api/subjects`, `/api/step0/*`, `/api/step1/*`, `/api/reports/*`, `/api/v2/jobs/*`) into FastAPI/Uvicorn with paginated TOC queries.
  - Ship `<LiveAgentDock />`, `<SubstepPipelineTrack />`, `<StepReportBar />`, and `React.lazy` code splitting (`< 200 KB` gzipped bundle).
  - Fix global vs `<slug>` path collisions (`our_data.json`, `step3/chapters`, `step4/book.html`, `step4/book_proof.pdf`, `step5/manifest`); eliminate hardcoded `include_ai=False` and `mppsc`/`upsc` domain leaks.
  - Implement Step 2 Front-Matter Filter + Orphan Claim Triage (`economy` `83.0% -> >= 90%`), Step 3 Per-Chapter Checkpoint/Resume + Bounded Critique-Revise Loop + CA Absorption Pass, Step 4 Visual Asset Completeness Gate + Targeted Repair, and Step 5 Full Provenance Hash Chain & Versioned Releases (`v1.0`, `v1.1`).


## 4. Resilience, Content Quality & Multi-Domain Alignment (Docs 05, 06 & 07)
- **Schema & Runtime Alignment:** `subjects.domain_profile` (`exam_psc | technical | general | current_affairs`), `subjects.sync_status` (`NEEDS_DELTA_REBUILD`), `active_locks` per-`(subject, step)` mutex (`409 Conflict`), and `jobs.heartbeat_at` crash recovery (`INTERRUPTED`).
- **Phase 2 Additions:** Wire `step3/checkers/run_all.py`, `step4/quality_evaluator.py`, `ai_question_registry.py`, `story_readiness.py`, and `ai_judge.py` into `db_store.record_step_bundle()`; fix `story_builder.py` subject-leak + `economy` `PART_MAPS`; replace the 5 static advisory stubs in `step_critic.py`; close `AC-STORY-06` (source-ledger quote check), `AC-STORY-12` (`>= 12px` SVG + overlap), and `AC-STORY-14` (4-part aggregate gate); enforce `TEACHING-STANDARD-02.md` and `NEEDS_CLEAN_REGEN` quarantine for legacy `phase-*` chapters.
- **Phase 3 Additions:** Wire missing phases `P8`, `P9`, **`P11` (Cross-Chapter & Cross-Subject Consistency)**, `P14`, `P15`, `P16`; default `Step1View.jsx` to `story.json` (Narrative Arc) with `skeleton.json` as drill-down; enforce `IQ-S4-02` monochrome palette (`#FAF8F5`/`#1E293B`) + Playwright visual preflight; add blind `S-Transfer` test, `chapter_memory.json` anti-repetition ledger, 6 goal-led storytelling modes across all 4 `domain_profile`s, and `TC-CQ-01..06` CI fixtures.


## 5. Locked Pre-Phase-1 Contract Reconciliations
- **15 Canonical Tables (`002` + `003_control_plane_and_media.sql`):** Base 8 (`subjects`, `books`, `material_links`, `step_runs`, `step_reports`, `owner_gates`, `jobs`, `job_events`) + 7 Control-Plane & Media tables (`active_locks` unifying job mutexes & coding-agent resource locks, `quarantine_tickets`, `chapter_checkpoints`, `continuity_ledger`, `agent_handoffs`, `media_assets`, `signoff_ledger`, plus `suggestions` -> 16 tables total with `suggestions`).
- **Series & Code Repos:** First-class `series/<series_slug>/` (`world_bible.md`, `characters/`, `visual_style_sheet.yaml`) and read-only `shared_inputs/code_repos/`; nullable `series_id` and `code_repo_links_json` on `subjects` and `book_profile.yaml`.
- **Proactive Suggestion Engine:** `suggestions` table + `record_suggestion` in MCP/CLI + `POST /api/v2/suggestions/{id}/{apply|dismiss}`.
- **Aligned Thresholds:** SVG print font floor `>= 12px (9pt at 96 DPI)` and initial JS bundle `< 150 KB gzipped`.
