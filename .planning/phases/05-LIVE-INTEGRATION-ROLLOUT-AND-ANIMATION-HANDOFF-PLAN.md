# Phase 05 Plan: Live Integration, Parallel Agent Rollout, Exit Gates & Animation Handoff

**Date:** 2026-12-12
**Branch:** `arena/deepai-master-factory`
**Applies To:** Book Studio Webapp, Content Factory DB, Visual/SVG Engine, Proactive Suggestions, Multi-Book Series & Code Repos, and Separate Cartoon/Video Studio Boundary
**Status:** READY FOR LOCAL GIT CHECKOUT EXECUTION (Zero Drive Writes Until Exit Gate Passes)

---

## 1. End-to-End Architecture Summary (Book to Animation)

Every piece of content follows one traceable, deterministic lineage from raw source to commercial book and optional animation seed:

1. **Step 0 (Sources, Normalization & Quarantine):** Raw PDFs/MDs, `series/<series_slug>/` world bibles, and read-only `shared_inputs/code_repos/` are hashed (SHA-256), normalized via `pdf_normalizer.py`, and scored for OCR/table integrity. Encrypted, watermarked, or ambiguous files go to `quarantine_tickets` (1-click Replace / Skip / Assign).
2. **Step 1 (Story-First Arc & Frozen TOC):** Opens on `story.json` (narrative arc) first, with `skeleton.json` lazy-loaded on a secondary tab. Step `1E` Gap Drawer proposes missing topics via `suggestions`. Manual Owner Gate `step1_accept_toc` freezes the TOC.
3. **Step 2 & 2.5 (Claims Triage & 2-Chapter Pilot Calibration):** Front-matter filtering, orphan claim triage, and `ca_01..06` current affairs bindings feed the Step 2.5 Split-Screen Pilot Lab. Owner inspects 2 rendered chapters alongside `ai_judge` flags and manually signs `pilot_calibration` (`PENDING_M4_REVIEW`) to lock the book's style fingerprint.
4. **Step 3 & 4 (Exception-First Editorial & Visual Studio):**
   - Active critics (`CRIT-STAKES`, `CRIT-FLOW`, `CRIT-FRAME`, `CRIT-DATE`, `CRIT-MP`), `AC-STORY-06` claim-lineage/quote grounding (yellow X-Ray lens spans), 3C/4C verbatim-copy guard, hard `NEEDS_CLEAN_REGEN` quarantine for legacy `phase-*` tokens, P11 cross-chapter consistency, and max-2-retry `OWNER_TRIAGE` circuit breaker.
   - Visuals follow **Researcher 2's Media & SVG Policy**:
     - Lane 1 Deterministic SVGs (`timeline`, `before_after_diff`, `fact_relation_web`, `power_web`, `domino_chain`, `decision_tree`) with `>= 12px (9pt at 96 DPI)` print font floor, semantic `<g data-step="1,2,3...">` animation layers, and strict XSS sanitization.
     - 2-Layer SVG Map Composer (verified base map + editable overlay JSON).
     - Optional Annotated Image-Overlay SVG Frame ONLY when callout pins/arrows add teaching value (never forcing plain raster images inside SVG).
     - `CRIT-COMM-LIC` hard-rejects `CC-BY-NC`, unknown licenses, and third-party watermarked/logoed stock assets (never crop/hide third-party logos; replace or quarantine instead).
     - `CRIT-MEDIA-DISC` requires explicit disclosure on `AI_GENERATED_IMAGINATION`.
   - Owner inline edits stamp `human_locked: true` so automated reruns cannot overwrite human prose.
5. **Step 5 (Commercial Release, Errata & Story Seed Export):**
   - Dual-edition Digital + Print PDF preflight (`5B-Preflight`: embedded fonts, `>= 300 DPI` print rasters, 0 stale/unapproved chapters, SHA-256 manifest, `owner_signed=False` until manual Owner sign-off).
   - P15 Single-Block Errata Patcher (`v1.0 -> v1.1`) targeting `chapter_id + block_id` while respecting `human_locked: true`.
   - Read-only `Export Story Seed JSON` (`GET /api/v2/books/{slug}/export-story-seed` -> `story_seed.json`, `schema_version: "story_seed.v1"`) exporting approved documentary beats, verified claims, timelines, and `data-step` SVG specs to the separate Cartoon/Video Studio Webapp.

---

## 2. Phase 0: Local Git Checkout Prerequisites (Run First)

Run these steps on the real local Git checkout (outside live Google Drive sync):

1. **Create Isolated Integration Worktree:**
   - Ensure SQLite runtime DB lives at `runtime/factory.db` outside any Google Drive sync folder.
   - Create a clean branch/worktree off `arena/deepai-master-factory`.
2. **Apply `staged_update_2026-12-11.zip`:**
   - Unzip `staged_update_2026-12-11.zip` into the repo root so `geography` and `science` canonical topics/syllabi and `ca_01..06` `linked_subjects` are live.
3. **Hygiene & Disambiguation:**
   - Scan and replace any `U+2013`/`U+2014` dashes in local `claude.md` or legacy docs with plain ASCII `-`.
   - Verify SHA-256 hashes of the 3 same-named Modern History Drive copies (per Researcher 2's `MODERN-HISTORY-DRIVE-COPY-DISAMBIGUATION-01.md`) before locking the canonical Step 0 input.
4. **Dry-Run Legacy Migration:**
   - Run `python3 tools/migrate_legacy_to_db.py --dry-run` to confirm zero Drive-sync path violations, zero unresolved duplicate filenames, and 100% subject/claim parity before writing `runtime/factory.db`.

---

## 3. Live Wiring Checklist (Strangler-Fig Integration)

### 3.1 Backend Wiring (`paper new nov/step0/server.py`)
- [ ] Mount `routers/factory_v2.py` (`app.include_router(factory_v2_router)`) alongside existing Step 0/Step 1 routes without breaking legacy endpoints.
- [ ] Wire FastAPI `lifespan` startup hook to call `store.reap_expired_locks()` and `store.recover_interrupted_jobs()` on every boot.
- [ ] Enforce request `Content-Length` upload cap (e.g., 50 MB for PDF ingest, 2 MB for JSON payloads) and structured JSON error responses (`409` on active lock collision, `423` on `human_locked` overwrite attempt).
- [ ] Expose `GET /api/v2/books/{slug}/export-story-seed` calling `step4.commercial_release.export_story_seed()`.
- [ ] Run `python3 tools/studio_cli.py health` and `python3 "paper new nov/testing/test_api_ui_contract.py"` to verify 100% OpenAPI-to-UI route parity.

### 3.2 Frontend Wiring (`paper new nov/frontend/src/`)
- [ ] Mount `StudioShell` from `src/studio_v2/index.js` as the primary route (keeping legacy `Step0View.jsx` / `Step1View.jsx` accessible under `/legacy` during transition).
- [ ] Connect `LiveAgentDock` SSE stream to `/api/v2/events/stream` and `/api/v2/jobs/{id}/stream` and verify `<= 4 renders/sec` throttling under burst events.
- [ ] Run production Vite build (`npm run build`) and verify initial JS bundle stays `< 150 KB gzipped` (via `React.lazy` workspace code splitting).
- [ ] Run Playwright smoke test across all 6 workspaces: verify warm `#FAF8F5` Editorial Desk layout, `Ctrl+K` quick-jump, `J`/`K`/`A`/`E`/`R` triage shortcuts, X-Ray Grounding Lens highlights, and `Export Story Seed JSON` download.

### 3.3 Proactive Suggestion Engine Loop (Steps 0-5)
- [ ] Step 0 emits quarantine/OCR/series-link suggestions via `record_suggestion()`.
- [ ] Step 1E emits TOC gap-closure and cross-subject linking suggestions.
- [ ] Step 2 emits orphan-claim cluster merge/assign suggestions.
- [ ] Step 3/4 emits ungrounded-span repair, style-pack switch, optional SVG callout overlay, and visual density split suggestions.
- [ ] Step 5 emits preflight remediation and errata-patch suggestions.
- [ ] Owner reviews all `OPEN` suggestions in `SuggestionCards.jsx` with 1-click `Apply` or `Dismiss` (`POST /api/v2/suggestions/{id}/{apply|dismiss}`).

---

## 4. Zero-Overlap Parallel Agent Execution Matrix

Every coding agent claims a lock via `learning_studio_mcp.py` (`claim_lock`) or `studio_cli.py claim-lock` before editing and releases it on commit.

| Agent | Exclusive Write Scope | Primary Tasks | Verification Required |
| :--- | :--- | :--- | :--- |
| **Aniket** | `db/`, `tools/`, `paper new nov/step0/routers/`, `paper new nov/step0/server.py`, `paper new nov/frontend/src/studio_v2/`, `.planning/` | Phase 0 migration dry-run, `server.py` strangler-fig mount, `App.jsx` route wiring, Vite `< 150 KB` bundle check, `economy` E2E run | `40/40` unit tests + route parity + live SSE check |
| **Kilo** | `paper new nov/step1/story_builder.py`, `paper new nov/step2/`, `paper new nov/step3/step_critic.py`, `paper new nov/step3/ai_judge.py` | Wire live `story_builder.py` subject-leak fix, connect `step3/quality_gate.py` & `book_readiness_v2.py` into Step 3 runner, wire `ai_question_registry.py` + Step 2 orphan triage | Clean Step 1-3 run on `economy` + `0` legacy `phase-*` leaks |
| **Qoder** | `paper new nov/step4/pdf_renderer.py`, `paper new nov/testing/playwright/` | Wire `Paged.js` / `WeasyPrint` dual Digital+Print PDF build into `5B-Preflight`, run Playwright SVG font-floor (`>= 12px`) and visual regression checks | `5B-Preflight` PASS + `0` font-floor violations |
| **Researcher 2** | `work/researcher-2/` (read-only audit across repo) | Run blind `S-Transfer` learner evaluation on 2-chapter Pilot, run `JUDGE-CALIBRATION-BENCHMARK-01.md` (5 PASS / 5 FAIL smoke test), audit media licenses & provenance | Signed independent audit report in `work/researcher-2/` |
| **Owner (Mak)** | Manual Approval Gates Only | Approve `step0_accept`, `step1_accept_toc`, `pilot_calibration` (Step 2.5), `step5_signoff`, and green-light final Drive sync | Explicit manual sign-off recorded in `signoff_ledger` |

---

## 5. Phase 1 & Release Exit Gate Criteria (Hard Stop Before Any Drive Push)

No files are uploaded to Google Drive until ALL gates below pass on `economy`:

1. **Automated Unit & Contract Tests:** All 5 `unittest` suites (`40/40+` tests) pass with exit code `0`, including `test_api_ui_contract.py` at 100% parity.
2. **Hygiene & Security:** `0` `U+2013`/`U+2014` dashes across all authored files, `0` leaked secrets, `0` banned `.phase-*` tokens, and `pre_tool_use.py` + `post_tool_use.py` hooks active.
3. **Live `economy` Pipeline Proof:**
   - Step 0 ingest + normalization + Quarantine Inbox verified (`127/127` `100.0%` coverage with `ca_01..06` linked).
   - Step 1 Story-First UI loads `story.json` cleanly; `skeleton.json` lazy-loads; `step1_accept_toc` stays `PENDING_M4_REVIEW` until manual click.
   - Live SSE `<LiveAgentDock />` streams real substep events at `<= 4 renders/sec` and cleanly cancels a running job via `POST /api/v2/jobs/{id}/cancel`.
4. **Quality & Visual Proof:**
   - `quality_gate.py` + `JUDGE-CALIBRATION-BENCHMARK-01.md` pass 5/5 positive and reject 5/5 negative fixtures.
   - `visual_svg_engine.py` passes XSS sanitization, `>= 12px` print font floor, and 2-layer map composition.
   - `commercial_release.py` passes `CRIT-COMM-LIC`, `CRIT-MEDIA-DISC`, `5B-Preflight`, P15 errata `human_locked` protection, and `story_seed.json` export.
5. **Owner Review:** Owner reviews the local `economy` output and explicitly approves pushing the verified bundle to Google Drive.

---

## 6. Decoupled Cartoon / Video Studio Handoff Contract (M4 Boundary)

To keep the Book Studio Webapp fast and calm, zero video rendering or timeline editing code lives inside this repo:

- **Interface:** Read-only `story_seed.json` (`schema_version: "story_seed.v1"`, `read_only: true`, canonical SHA-256 hash) generated only from `APPROVED` chapters.
- **Included Payload:** Documentary beats, verified Step 2 claim IDs + citations, chronology/timelines, character/series references (`series_id`), and `data-step="1,2,3..."` semantic SVG scene specs.
- **Separate M4 Responsibilities:** The future Cartoon/Video Studio Webapp owns shot storyboarding, voiceover/TTS pacing, motion choreography, animation-specific quality gates, and separate learner comprehension testing.
