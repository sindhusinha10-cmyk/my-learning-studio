# 04. Quality Gates, Testing Pyramid & Subject Closure Playbook (Spec-Kit 003)

**Date:** 2026-12-11
**Scope:** Mandatory 3-report schema, automated test pyramid, reconciliation of 48 pre-existing unit test failures, subject-by-subject closure plan, and Git-only multi-agent governance.

## 1. Mandatory 3-Report JSON Contract

Every `record_step_bundle()` call persists and mirrors three normalized payloads:
- **`implementation.json`**: `{ run_id, subject, step, kind: "implementation", status, checks_passed, checks_total, inputs_sha256, outputs_sha256, counts: { books, nodes, chapters }, git_sha, recorded_at }`
- **`testing.json`**: `{ run_id, subject, step, kind: "testing", status, checks_passed, checks_total, suites: [...], failed_tests: [...], duration_ms, recorded_at }`
- **`validation.json`**: `{ run_id, subject, step, kind: "validation", status, checks_passed, checks_total, coverage_pct, promoted_body_headings, c1_06_missing_kind, critic_advisories: [...], recorded_at }`

## 2. Automated Testing Pyramid & CI Gates

| Layer | Suite / File | What It Enforces | Gate Policy |
| --- | --- | --- | --- |
| **Static Hygiene** | `tools/nodash.py` + `py_compile` + `vite build` | `0` `U+2013`/`U+2014` dashes; zero syntax/build errors | Hard CI block |
| **API-UI Contract** | `paper new nov/testing/test_api_ui_contract.py` | Every `/api/*` string in `frontend/src/` exists in backend routers | Hard CI block (prevents 404 buttons forever) |
| **DB & State Unit** | `paper new nov/testing/test_db_store_and_reports.py` | Single-active-DB WAL speed (`< 50 ms`), atomic 3-report bundles, `job_events` replay, `mark_downstream_stale`, POSIX relative paths, slug validation, manual-only Owner gates | Hard CI block (`10/10` PASS) |
| **Step Logic Unit** | `test_step0_linking_and_step1_fixes.py`, `test_quality_evaluator.py`, `test_step1_toc_quality_guards.py` | Material linking, `C1-06` + `promoted_body_headings` = `0`, frozen-TOC guard, Step 4 evaluator | Hard CI block |
| **Legacy Suite Reconciliation** | 48 pre-existing failing unit tests noted in `kilo.md` / `claude.md` | Audit Drive-vs-Git signature drift in `test_compiled_books.py`, `test_legibility.py`, `test_mak_step1_guards.py`, `test_server_step1.py`, `test_toc_extractor.py`, `test_skeleton_builder.py`, `test_fiction.py`, `test_service.py`; align to canonical Git API or archive obsolete mocks | Phase 3 closure |
| **Live E2E Smoke** | `test_scaling_and_quality_e2e.py` + Port `8089` SSE & browser check | Live server startup, SSE event stream delivery, cancel, `<StepReportBar />` rendering | Pre-release gate |

## 3. Subject-by-Subject Quality Closure Plan

| Subject | Current Baseline | Exact Actions to Reach Production Quality |
| --- | --- | --- |
| **`economy`** | 141 books + `ca_01..06` linked in staged zip (`100.0%`, `127/127`, `0` GAP, `0` PARTIAL); Step 2 `83.0%` FAIL | Unzip staged zip -> run unified Step 0 + Step 1 through `record_step_bundle()` -> Owner Accept TOC -> run Step 2 with `2C` Front-Matter Filter (`83.0% -> >= 90%`) -> Steps 3-5. |
| **`polity`** | 45+5 books; Mak local Step 1 `97.3%` (`17/17 PASS`); Dec 7 ledger noted 19/40 PDFs; CA files `6-10` pending | Reconcile 19/40 vs 40/40 PDF extraction count -> finish Polity CA `6-10` -> run unified Step 0 + Step 1 through `record_step_bundle()` -> Owner Accept TOC -> Steps 2-5. |
| **`modern-history`** | 37 books + 1 encrypted PDF (`Vision_2021_Modern_History.pdf`); Mak local Step 1 `96.1%` (`17/17 PASS`) | Mark encrypted PDF explicitly in `0E` Quarantine queue (replace or skip) -> run unified Step 0 + Step 1 through `record_step_bundle()` -> Owner Accept TOC -> Steps 2-5. |
| **`current_affairs`** | 6 books (`ca_01..06`, `100%` `8/8` depth, 2 SVG prototypes) | Run unified Step 0 + Step 1 through `record_step_bundle()` -> verify `linked_subjects` fan-out (`polity`, `economy`, `modern-history`, `geography`) -> bind sections in Step 2 (`2F`). |
| **`geography`** | ~35 PDFs; `canonical_topics.geography.json` + `syllabus/geography.json` ready in staged zip; 1 misclassified Java book | Unzip staged zip -> quarantine Java book (`49c9ee2a3463df28520d6eed`) in `0E` -> run unified Step 0 + Step 1 -> inspect gap notification & research if `< 90%`. |
| **`science`** | ~3 PDFs; `canonical_topics.science.json` + `syllabus/science.json` ready in staged zip | Unzip staged zip -> run unified Step 0 + Step 1 -> inspect coverage gaps & research books if needed. |
| **11 Scaffold Folders** | Empty or duplicate (`history` duplicates `modern-history`) | Mark `is_active = 0` in `subjects` table and document canonical active list. |

## 4. Multi-Agent Git Governance (Preventing Future Drift)

1. **Git (`arena/deepai-master-factory`) = Sole Source of Truth** for all `.py`, `.jsx`, `.sql`, `.json` configs, specs (`.specify/`), and GSD (`.planning/`).
2. **Google Drive = Heavy Binary Assets Only** (raw PDFs, images, backups). Never treat Drive copies of `.py`/`.jsx` as competing branches.
3. **One Spec Tree & One Planning Tree:** Merge `specs/` into `.specify/specs/` and keep one root `.planning/` directory.
4. **Pre-Commit Gate:** Every agent commit must pass `tools/nodash.py`, `test_api_ui_contract.py`, and `test_db_store_and_reports.py`.


---

## 7. Complete 6-Layer Testing & Validation Matrix (Unified Across Coding Agents & Book Pipeline)

Every coding agent (**Kilo, Aniket, Qoder, Researcher 2**, and background workers) runs tests through one unified entrypoint: `run_gate_check(step, substep, target)` via `learning-studio-mcp` or `python -m studio_cli`.

### Layer 1: Technical & Webapp Testing (`run_gate_check(mode="webapp")` Before Merge)
- **Unit & Guardrail Tests (`pytest` / Vitest):** Parsers, hashers, `compute_dirty_units()`, max-2-retry circuit breaker, zero-dash (`U+2013`/`U+2014`) filter, banned `phase-*` detector.
- **API-UI Contract Parity Test:** Static + runtime check comparing every frontend `fetch()` call against `.studio/contracts/api_v2_openapi.json` and live FastAPI/server routes (prevents missing routes like `/api/step0/amend-subject`, `/api/step3/ai-action`).
- **State Machine & DB Integrity Tests:** Monotonic transitions, single schema enforcement, frozen-TOC write rejection, `active_locks` race-condition test (2 agents claiming same chapter), checkpoint/resume after mid-run crash.
- **SSE & Performance Tests:** Live event ordering, `Last-Event-ID` reconnect replay, concurrent book + webapp jobs, paginated TOC latency on 4,000+ nodes.
- **E2E Browser Tests (Playwright):** Full Step 0 to Step 5 click-through, manual Owner gate lock (`auto_signed` can never flip `true`), live `<LiveAgentDock />` animations, zero console errors.
- **Security & Sanitization Tests:** Path-traversal blocking on uploads/exports, SVG XSS stripping (`4A`), SHA-256 manifest tamper detection (`5A`).

### Layer 2: Ingestion, Source & Independent Research Testing (Step 0 & Step 1E)
- **Extraction Fidelity & Garble Testing (`0B`):** Character density, broken-encoding ratio, page-count parity, encrypted/scanned PDF routing (`Vision_2021_Modern_History.pdf`) into `0E` `quarantine_tickets`.
- **Subject Classification & Hygiene (`0E`):** Verifies target subject match (catching misclassified books like Java in Geography) and prunes ghost/duplicate entries on delta re-index.
- **Research Grounding & Source Verification (`1E`):** Validates AI gap-closure `.md` research books before registering in `0C` (verifiable primary sources: acts, reports, dates, official bodies; blocks hallucinated citations/thin fluff; confirms Step `1D` gap actually closes on delta rebuild).

### Layer 3: Structure, Gap & Coverage Testing (Step 1 & Step 2)
- **TOC & Narrative Arc (`1B/1C`):** Body-heading noise removal, `STEP1-ERA-PARENTING` hierarchy rules, coherent teaching sequence in `story.json` (not raw `skeleton.json` dump).
- **Syllabus & Goal-Charter Coverage (`1D`):** Flags missing core topics, underweight chapters, and unmapped Current Affairs (`ca_01..06`).
- **Claim Placement & Orphans (`2C/2D/2E/2F`):** Front-matter stripping (`2C`), `>= 90%` substantive claim placement (`2D`), pauseable orphan cluster triage (`2E`), exact `ca_01..06` target chapter binding (`2F`).

### Layer 4: Content, Factual, Pedagogical & Storytelling Quality Testing (Steps 2.5, 3, 4)
Every check carries positive and negative discriminating fixtures (`ai_question_registry.py`):
- **Claim-Lineage & Fact Grounding (`3C`):** Maps factual assertions back to Step 2 `claim_id`s and Step 0 source chunks; highlights ungrounded dates, statistics, quotes, or invented dialogue/motives in yellow.
- **Expanded Subject Story-Readiness (`story_readiness.py`):** Modern History (`>= 99%` grounded real history), Polity (real case vs teaching frame), Economy (labelled fiction with zero factual claims inside fiction), Geography (real terrain/map anchors), Science (empirical mechanism accuracy), Current Affairs (dated primary updates), Technical/General (reproducible code/examples).
- **Storytelling Craft & Anti-Template Evaluation (`ai_judge.py` + `step_critic.py`):** Replaces the 5 static `"ADVISORY"` stubs with active evaluation of Topic Goal Charter alignment, active information-gap pacing, concrete scale anchoring, appropriate narrative mode (History Connect, Alif Laila, Bookstawa 1-1-1, Veritasium misconception-first, Vox spatial zoom, Courtroom drama, Technical postmortem), zero banned `phase-*` classes, and clean `.exam_companion.html` separation.
- **Blind Student Comprehension & Transfer Test (`P10-B` / `S-Transfer`):** Independent evaluator receives ONLY the finished chapter (no search, no PDFs) and solves unseen PYQs / application edge cases.
- **Cross-Chapter & Cross-Subject Consistency (`P11`):** Audits against `continuity_ledger` and Step 2.5 `style_fingerprint.json` for repeated definitions, conflicting dates/articles across History/Polity/Economy, broken cross-references, and chapter-length/tone swings.

### Layer 5: Visual, Layout, Print & Release Validation (Steps 4 & 5)
- **Diagram & Visual Pedagogy (`4A/4C`):** Valid SVG geometry, `>= 12px` text, zero overlapping labels, readable contrast, and genuine conceptual clarity.
- **Headless Print & Palette Preflight (`4E`):** Headless Chromium render of `.twin.html` and `book.html` checking `#FAF8F5`/`#1E293B` palette, zero horizontal overflow/clipped tables, no orphaned headings, sane proof-PDF size.
- **Release Gate & Regression (`5A/5B/P10.5`):** SHA-256 manifest parity, zero `STALE` / `PENDING_RE_SIGNOFF` / legacy `phase-*` chapters, and verified manual Owner sign-off records for Step 1 `accept_toc` and Step 5 `sign_off`.

### Layer 6: Live Multi-Agent Execution & Hard Governance
- Atomic 3-report bundle (`implementation.json`, `testing.json`, `validation.json`) written to `db_store` + streamed live (`PASS` / `FAIL` / `FLAGGED_FOR_OWNER`) to `<LiveAgentDock />` and `<SubstepPipelineTrack />`.
- Automated tests and `ai_judge.py` can block/flag any chapter or PR and trigger up to `2` targeted repairs (`4D`), but can **never** auto-approve Pilot Calibration (`2.5`), Step 1 `accept_toc`, or Step 5 `sign_off`.
