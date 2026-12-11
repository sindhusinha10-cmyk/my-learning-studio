# Spec-Kit 003 Tasks: Complete Verified Checklist

## Phase 0: Local Hygiene, Staged Zip Sync & Git Code Truth
- [ ] `T0.1` On local Windows checkout, unzip `staged_update_2026-12-11.zip` first (brings `canonical_topics.{geography,science}.json`, `syllabus/{geography,science}.json`, and `ca_01..06` `linked_subjects` bringing `economy` to `100.0%` `127/127`).
- [ ] `T0.2` Merge `specs/001-universal-book-pipeline` into `.specify/specs/`, deduplicate `.planning/` folders, and lock Git (`arena/deepai-master-factory`) as sole code/spec/test truth (Drive = heavy binaries only).
- [ ] `T0.3` Clean em-dashes in `work/status/claude.md` and run `tools/nodash.py` repo-wide.
- [ ] `T0.4` Quarantine remaining Drive conflict files only after Owner final sign-off.

## Phase 1: Single-Active-DB, Atomic Reports, `job_events` & Contract Guard [COMPLETE LOCALLY]
- [x] `T1.1` Finalize Spec-Kit 003 (`DEEP-INSPECTION-AUDIT.md`, `spec.md`, `plan.md`, `tasks.md`) and GSD (`ROADMAP.md`, `STATE.md`) with all Mak + Aniket audit findings.
- [x] `T1.2` Create `db/migrations/002_unified_factory.sql` (8 portable tables including `job_events`, SQLite WAL + Neon Postgres compatible).
- [x] `T1.3` Build `paper new nov/step0/db_store.py` (single active DB per env, `record_step_bundle()`, `create_job()`, `emit_job_event()`, `list_job_events()`, `cancel_job()`, `mark_downstream_stale()`, POSIX path normalizer, strict slug regex, manual-only Owner gates).
- [x] `T1.4` Build `tools/db_snapshot_push.py` (explicit one-way SQLite -> Neon Postgres snapshot push including `job_events`).
- [x] `T1.5` Build `paper new nov/testing/test_api_ui_contract.py` and `test_db_store_and_reports.py` (`12/12` PASS locally, `0` bad dashes).

## Phase 2: Strangler-Fig Backend Routes, Live SSE, Concurrency & Step 0/1 Hardening
- [ ] `T2.1` Wire `db_store.py`, `record_step_bundle()`, `GET /api/v2/jobs/{job_id}/stream` (SSE with `Last-Event-ID`), `POST /api/v2/jobs/{job_id}/cancel`, `GET /api/v2/subjects/{slug}/steps/{step}/reports`, and missing routes (`/api/step0/amend-subject`, `/api/step1/gap-notification`, `/api/step3/ai-action`) into `server.py`.
- [ ] `T2.2` Fix backend concurrency & safety: move unlocked `ThreadingHTTPServer` JSON mutations to DB transactions, replace 13 silent `except: pass` blocks with structured errors/events, add `Content-Length` payload cap.
- [ ] `T2.3` Collapse duplicate Step 1 accept routes into 1 canonical Owner accept endpoint, auto-hook `material_linker` in Step 1 build, and wire `linked_subjects` fan-out -> `mark_downstream_stale()`.
- [ ] `T2.4` Apply all 5 `HANDOFF-CLAUDE-KILO-STEP0-STEP1-FIXES.md` hardening items (POSIX relative paths, `linked_subjects`/`title` diffing, deleted-book pruning, raw `.pdf` `pending_pdfs` detection, strict slug validation) + Step 0 encrypted/corrupt Quarantine queue + Step 1 TOC Diff Preview.
- [ ] `T2.5` Re-run Step 0 + Step 1 through `record_step_bundle()` for `economy`, `polity`, `modern-history`, `current_affairs`, `geography`, and `science`; Owner inspects live UI reports and manually approves Step 0 and Step 1 TOC gates.

## Phase 3: FastAPI Hot Routers, Animated Live UI & Step 2-5 Sub-Pipeline Closure
- [ ] `T3.1` Extract hot read routers (`/api/subjects`, `/api/step0/*`, `/api/step1/*`, `/api/reports/*`, `/api/v2/jobs/*`) to FastAPI/Uvicorn on Port `8089` with paginated TOC tree queries.
- [ ] `T3.2` Build animated live UI components: `<LiveAgentDock />`, `<SubstepPipelineTrack />`, `<StepReportBar />`, and `React.lazy` code splitting (`< 150 KB` gzipped initial bundle).
- [ ] `T3.3` Eliminate global vs `<slug>` path collisions (`our_data.json`, `step3/chapters`, `step4/book.html`, `step4/book_proof.pdf`, `step5/manifest`), collapse duplicate Step 2-5 routes, remove hardcoded `include_ai=False`, and make all `mppsc`/`upsc` behavior `domain_type`-driven.
- [ ] `T3.4` Step 2 sub-pipelines: Pre-placement Front-Matter Filter (`economy` `83.0% -> >= 90%`), Orphan Claim Triage UI, CA-to-TOC Node Binding, incremental `compute_dirty_units` skip.
- [ ] `T3.5` Step 3 sub-pipelines: Per-Chapter Checkpoint & Resume, Bounded Critique-Revise Loop, Current Affairs Absorption Pass, Citation/Zero-Dash Grounding Check; finish Polity CA `6-10`.
- [ ] `T3.6` Step 4 & Step 5 sub-pipelines: Visual Asset Completeness Gate + Targeted Failed-Chapter Repair + live `Step4View.jsx` API binding; Step 5 Freshness Gate + Full Step 0 to Step 4 SHA-256 Provenance Hash Chain + Versioned Releases (`v1.0`, `v1.1`); reconcile 48 pre-existing unit test mismatches.


## Phase 2 & 3 Addendum (Spec 05 Integration)
- [ ] `T2.6` Enforce per-`(subject, step)` mutex lock (`active_locks`, HTTP `409` on duplicate mutating job) and boot-time zombie-job recovery (`heartbeat_at` stale -> `INTERRUPTED`).
- [ ] `T2.7` Wire global SSE `GET /api/v2/events/stream` + per-job `GET /api/v2/jobs/{job_id}/stream` strictly on FastAPI/Uvicorn ASGI (never blocking `BaseHTTPRequestHandler`), with 15s `: ping` keepalive and `Last-Event-ID` replay.
- [ ] `T2.8` Wire Step `0D` `linked_subjects` fan-out to set `subjects.sync_status = 'NEEDS_DELTA_REBUILD'` and expose 1-click "Sync linked subjects" UI action.
- [ ] `T2.9` Eliminate duplicate `test` vs `validate` routes (`/api/step0/test-books`, `/api/step3/test-subject`); bind `validation.json` to `input_sha256` + `output_sha256` and implement all 14 inline substep contract gates (`job_events`).
- [ ] `T3.7` Add free-model router 429/quota circuit breaker + cooldown + pre-run dry-run chapter estimate before heavy Step 3 runs.
- [ ] `T3.8` Add negative/adversarial test suite (em-dash `3C` fail, encrypted PDF `0E` quarantine, unaccepted TOC `2A` HTTP `409`, stale chapter `5B` block, mutex `409`) + 3 multi-domain golden fixtures (`exam_psc`, `technical`, `general`).
- [ ] `T3.9` Add UI event throttling (`max 4 renders/sec`), `prefers-reduced-motion`, and pulsing amber "Review & Decide" Owner gate handoff button in `<LiveAgentDock />`.


## Phase 2 & 3 Content Quality, Storytelling & Unwired-Phase Addendum (Docs 06 & 07)
- [ ] `T2.10` Fix `story_builder.py` (`economy` `PART_MAPS` + strict subject-domain guard stopping Polity title leaks) and expand `ai_question_registry.py` + `story_readiness.py` across all 4 `domain_profile`s (`exam_psc`, `technical`, `general`, `current_affairs`).
- [ ] `T2.11` Replace the 5 static `"ADVISORY"` stubs in `step_critic.py` (`CRIT-STAKES`, `CRIT-FLOW`, `CRIT-FRAME`, `CRIT-DATE`, `CRIT-MP`); wire `ai_question_registry.py`, `ai_judge.py`, `step3/checkers/run_all.py`, and `step4/quality_evaluator.py` into `db_store.record_step_bundle()` and SSE.
- [ ] `T2.12` Close high-risk `TEST_PENDING` storytelling checks (`TEACHING-STANDARD-02.md`): `AC-STORY-06` (Step 2 claim-ledger quote/scene verifier), `AC-STORY-14` (4-part aggregate gate), `AC-STORY-01` concrete-anchor check, and `AC-STORY-12` (`section_10.py` `>= 12px` SVG floor).
- [ ] `T2.13` Add hard pre-Step 4 / pre-Step 5 **Legacy Contamination Quarantine Gate** (`NEEDS_CLEAN_REGEN` blocking legacy `phase-*` chapters such as `27/28` History chapters from assembly/release).
- [ ] `T3.10` Wire unwired phases `P8` (Depth), `P9` (Editorial), **`P11` (Cross-Chapter & Cross-Subject Consistency)**, `P14` (Preview), `P15` (Learner Feedback), and `P16` (Benchmarking) + `chapter_memory.json` anti-repetition ledger and 6 goal-led storytelling modes.
- [ ] `T3.11` Update `Step1View.jsx` to lead with `story.json` (Narrative Arc) by default and move raw 4,000-node `skeleton.json` to a secondary drill-down tab; surface Tier 3 Owner Quality Risk Digest + `S-Transfer` verdicts in `<StepReportBar />`.
- [ ] `T3.12` Enforce Step 4 `IQ-S4-02` monochrome palette (`#FAF8F5`/`#1E293B`) + Playwright headless visual preflight (SVG overlap, clipped tables, orphan headings) before PDF render; add `TC-CQ-01..06` Golden/Poisoned CI fixtures and `8`-layer post-build webapp QA suite.

## Multi-Agent Control Plane Tasks (Doc 08 - Stage 1/2)
- [ ] `T2.14` Scaffold `.studio/` Shared Resource Registry (`NORTH-STAR.md`, `skills/{book-craft,webapp-engineering,qa-and-judging}.md`, `contracts/{api_v2_openapi,state_schema,ui_and_event_schema}.json`) and `.studio/commands/{work-book,pilot-chapter,work-webapp,verify-all}.md`.
- [ ] `T2.15` Implement `tools/mcp/learning_studio_mcp.py` (10 tools wrapping `db_store.py` + Port `8089` `POST /api/v2/jobs/events`) and deterministic `.studio/hooks/{pre_tool_use,post_tool_use}.py` guardrails (zero-dash, no `.phase-*`, per-`<slug>` path enforcement, Owner-gate lock, heartbeat).
- [ ] `T2.16` Add 1-to-1 CLI mirror (`python -m studio_cli`), vendor adapters (`AGENTS.md`, `.kilorules`, `.cursor/` pointing to `.studio/`), 6 coordination DB tables (`active_locks`, `job_events`, `quarantine_tickets`, `chapter_checkpoints`, `continuity_ledger`, `agent_handoffs`), per-agent Git worktree convention, and dual-mode `<LiveAgentDock />` (`mode="book"` + `mode="webapp"`).

## Production Plumbing & Edge-Testing Tasks (Doc 09 - Waves 1 & 2)
- [ ] `T2.17` Build `tools/migrate_legacy_to_db.py` (`--dry-run` diff, auto-backup, duplicate-file flagging, parity test) + substep `input_hash` content-addressed caching + Pre-Index PDF Layout Reconstruction (2-column reading order, hyphen rejoin, header/footer strip, Unicode NFC, table preservation).
- [ ] `T2.18` Build `llm_runtime.py` (Context Budget Packer, Broken JSON/Truncated HTML Auto-Healer, `prompt_version`/`rubric_version`/`model_id`/`style_fingerprint_hash` stamping, provider RPM/TPM cooldown scheduler) + cooperative Cancel/Pause/Resume + Zombie-Lock TTL Reaper + compact Attempt 1->2 diff retention + Visual Fallback & Broken-Asset Scanner.
- [ ] `T3.13` Build the 7 in-between verification suites: Judge Calibration (`5 great / 5 flawed`, `>= 90%` agreement), 3-chapter Golden Canary, Chaos & Fault-Injection (`429`/crash/lock race/SSE drop), PDF/OCR Spot-Check, Migration Parity, Determinism (`< 2%` drift), and Readability/Link/Print Integrity.
- [ ] `T2.19` Add final 6 red-team safeguards: `human_locked: true` Owner-edit protection, `book_profile.yaml` (including sandboxed Code-Snippet Execution Runner for `technical` books), `3C/4C` N-gram verbatim-copy copyright guard, `P15` single-block Errata Patch Flow (`v1.0 -> v1.1`), and `pre_tool_use.py` / pre-commit secret scanner (`NEON_DATABASE_URL`, `.env`, API keys).

## Text Approval, Hybrid SVG/Comic & Style Pack Tasks (Doc 10)
- [ ] `T3.14` Implement 3-checkpoint Final Text Approval Flow (`approval_state = APPROVED` + `approved_text_sha256`, `Inline Edit + human_locked: true`, `Switch Style / Regenerate Block`, `Return to 4D`, and Step `5C` pre-release checklist + immutable `owner_signed = true`).
- [ ] `T3.15` Build Two-Lane Visual Renderer (Lane 1: Visual Spec JSON -> deterministic `#FAF8F5`/`#1E293B` SVG compiler + Chromium overlap check; Lane 2: text-free art + crisp SVG/HTML speech-bubble/caption overlay with `break-inside: avoid`) and `.studio/pedagogy/styles/<style_id>.yaml` Style Pack loader (including `comic_storyboard.yaml`).
- [ ] `T3.16` Implement Dual-Artifact Documentary (`scene_manifest.json`) vs. Relational SVG Exam Companion (`.exam_companion.html` with auto-split `Part 1 / Part 2` `>= 9pt` infographics), `media_assets` table + Real-First `3D-Media` waterfall (`REAL_ARCHIVAL` -> `DATA_SVG` -> `AI_GENERATED_IMAGINATION` with mandatory disclosure badge), `CRIT-MEDIA-DISC`/`CRIT-IMG-QUAL`/`CRIT-REV-SVG`/`CRIT-DOC-PACE` gates, and Step `4B` provenance-pill Visual Curation UI.

## Maps, Composable Visuals & Commercial PDF Tasks (Doc 11)
- [ ] `T3.17` Build 2-Layer SVG Map Engine (open TopoJSON/GeoJSON base maps for World/India/MP/Rivers/Eras + editable overlay JSON `<g>` renderer) and composable visual block renderers (Primary-Source Dossier, Power-Web, Domino Chain, Decision-Tree, Split-Screen Contrast, Annotated Math/Code Trace, A4/A3 `.exam_companion.pdf` posters).
- [ ] `T3.18` Upgrade Step `4E`/`5D` to Commercial CSS Paged Media (`Paged.js` / `WeasyPrint`) dual-edition export (`book_digital.pdf` + `book_print.pdf` `300 DPI` / `100%` embedded fonts / mirror gutters / front+back matter), `CRIT-COMM-LIC` commercial license filter, `4A-Image-Clean` safe margin-trim (hard-rejecting third-party watermarked stock/publisher logos), and `5B-Preflight` (PyMuPDF/`pdffonts`).
- [ ] `T3.19` Refactor frontend into the Persistent Top Shell (7-stop stepper, Router Health Pill, `Ctrl+K`, dual-mode `<LiveAgentDock />`) + 6 lazy-loaded Workspaces (`< 150 KB` initial bundle, `J/K/A/E/R` keyboard triage, visual diffs everywhere) + `GET /api/v2/books/{slug}/export-story-seed` + semantic `data-step` `<g>` attributes on `DATA_SVG` outputs.
