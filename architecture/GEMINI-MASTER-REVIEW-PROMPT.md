# Master Context & Review Prompt: Learning Studio (`arena/deepai-master-factory`)

Use this document as the complete onboarding context and review prompt for Google Gemini (or any external architect/reviewer) to inspect the project, verify the plan, catch architectural or integration flaws, and design the **Google Drive + Neon (Postgres) + Unified `secrets.env`** completion roadmap.

---

## 1. Repository, Branches & External Evidence Links

- **Primary GitHub Repository:** `https://github.com/sindhusinha10-cmyk/my-learning-studio.git`
- **Active Development Branch:** `arena/deepai-master-factory` (HEAD: `87e54010`)
- **Researcher2 Audit Branch:** `origin/arena/0bc8aeb1-mp`
  - Key audit report: `work/reports/DEEPAI-MASTER-FACTORY-AUDIT-199c8d0e.md` (audited at `199c8d0e`, covering all 13 subjects, Step 1 validators, Next.js `webapp/`, Vite `frontend/`, Python `step0/server.py`, and full test suite).
- **Researcher2 Swarm & Dossier Branch:** `origin/arena/457a4487-mp` (HEAD: `728d9608`)
  - `728d9608`: Dedicated launch directives for Squad 1, Squad 2, Squad 3, and Researcher
  - `afffccbe`: Swarm Operating Charter, Doubts Registry, and Squad directives
  - `d971d984`: Polity Chapter 08b Article 16(5) reservation grouping & EWS review dismissal date fix
  - `cd96a22d`: Topic Understanding Dossier template & Display 01 gold-standard sample
  - `b8ed5d06`: `tools/build_book.py` compiler, history speckits H16/H17, distribution HTML sync
- **Other Remote Branches in Repo:**
  - `origin/main`
  - `origin/arena/74dbb66f-mp`, `origin/arena/861081c9-mp`, `origin/arena/edcf8c4f-mp`, `origin/arena/f3417d95-mp`, `origin/arena/fee-master`, `origin/arena/fee670f7-mp`
  - `origin/arena/deepai-corpus-conv`, `origin/arena/deepai-glyph-mail-protocol`, `origin/arena/deepai-legion-f-accessible-release`, `origin/arena/deepai-legion-step1`, `origin/arena/deepai-ui-redesign`
  - `origin/arena/deepai-ocr-grover`, `origin/arena/deepai-ocr-ncert`, `origin/arena/deepai-ocr-slides`
  - `origin/arena/deepai-squad1-mh01-04-v2`, `origin/arena/deepai-squad2-mh05-08`, `origin/arena/deepai-squad3-mh09-12`, `origin/arena/deepai-lane5-mh17-20`, `origin/arena/squad-5-4-modern-history`
  - `origin/codex/mh-run-log-view`, `origin/implementor1`

---

## 2. What This Project Is & Non-Negotiable Rules (`AGENTS.md`)

**Learning Studio** is an evidence-backed, multi-stage book-production factory and web console ("Factory Studio" / "Learning Studio") that transforms raw PDFs/notes into static HTML books and print-safe PDF proofs across MPPSC/UPSC subjects.

### Core Rules (`AGENTS.md` Sections 0 through 12):
1. **Static HTML + Print-Safe PDF:** Teaching must remain 100% complete with JavaScript disabled. Do not replace books with animation/3D/video engines.
2. **Zero Forbidden Dashes:** Newly authored or modified prose, Markdown, HTML, and SVG must contain **zero U+2013 (en-dash) and zero U+2014 (em-dash)**. Use ordinary hyphens, colons, or parentheses. Verified via `tools/nodash.py`.
3. **Never Auto-Accept Owner Gates:** `Step 1 accept_toc` and `Step 5 sign-off` are strictly manual Owner decisions. No agent or test may press or auto-approve them.
4. **Source Traceability & Rights:** Possession of a PDF is not upload/redistribution permission. Keep raw copyrighted source PDFs private; only generated outputs/books may be shared. Keep secrets out of prompts, logs, client code, and Git.
5. **Free-Only Model Routing:** Use `$0.00` free admitted routes only (`paper new nov/step0/free_model_router.py`); no paid spillover or account rotation.
6. **Honest Statuses:** Distinguish `PREPARED`, `DISPATCHED`, `RUNNING`, `RESULT_READY`, `REVIEWED`, `ACCEPTED`, `NO_EVIDENCE`, `NOT_RUN`, `FAIL`, and `PASS`. Never fabricate tests or approvals.
7. **No Temp Script Droppers or Port Polling:** Never write `.bat`, `.ps1`, or `.py` scripts to `C:\tmp\` / `%TEMP%`, and never run repetitive port-8089 polling loops (`AGENTS.md` Section 11).
8. **Single Workspace:** Keep one `learning-studio` workspace (`AGENTS.md` Section 12).
9. **Architecture Log:** Every AI session must read `architecture/ARCHITECTURE-LOG.md` at startup and append a timestamped UTC entry before committing (`AGENTS.md` Section 10).

---

## 3. Repository & Folder Layout

- **`paper new nov/`** *(renamed from `mppsc new nov/` in `97965930`)*:
  - `step0/` through `step5/`: Pipeline backend stages. `step0/server.py` is the main HTTP server (default port `8090`, test/Vite proxy expects `8089`).
  - `backend/`: FastAPI `step0_backend` (default port `8765`).
  - `frontend/`: React + Vite + Tailwind Factory Studio UI (`src/App.jsx`, `src/views/HomeView.jsx`, `Step0View.jsx`..`Step5View.jsx`, `LineageView.jsx`, built to `frontend/dist/`).
  - `runtime/step0/` & `runtime/step1/<slug>/`: Runtime state, `book_md_index.json`, and per-subject `toc.json`, `skeleton.json`, `coverage.json`, `validation.json`.
  - `testing/`: Kind-separated suites (`unit/`, `integration/`, `e2e/`, `ui/`), `run_all_suites.py`, `reports/BUGS-AND-FIXES.md`, `allure-results/`, `allure-report/`.
  - `book_md/` & `sources/`: Extracted Markdown books and local source files.
- **`subjects/<slug>/`** *(13 subject slugs: `ancient-history`, `economy`, `exam`, `geography`, `history`, `language`, `medieval-history`, `modern-history`, `other`, `polity`, `science`, `webapp-planning`)*:
  - Standardized scaffold (`tools/scaffold_subjects.py`): `sources/`, `pipeline/step0..step5/`, `books/<book-id>/{implementation.json, user-stories.md, acceptance-criteria.md}`, `reports/`.
- **`webapp/`**: Root Next.js `16.5.1` dashboard (separate from Vite `paper new nov/frontend/`), configured with `output: 'standalone'` and rewrites to `127.0.0.1:8089`.
- **`paper important/`** *(renamed from `mppsc important/` in `97965930`)*: Operational guides and multi-agent specs.
- **`tools/`**: CLI utilities (`step1_validate_snapshot.py`, `run_step1_subject.py`, `build_subject_scaffold.py`, `stamp_syllabus_provenance.py`, `rebuild_book_md_index.py`, `scaffold_subjects.py`, `nodash.py`, `dedupe_toc.py`).
- **`architecture/`**: `ARCHITECTURE-LOG.md`, `FOLDER-AND-TEST-STRUCTURE-PLAN.md`, `PLAN-AI-TESTER-2026-12-09.md`, and this prompt.
- **`work/`**: Agent mailboxes, session logs, `work/reports/` (including `STEP1-SUBJECT-READINESS-2026-12-10.md`), and `work/subjects/<slug>/pipeline-state.json`.

---

## 4. Recent Commit History on `arena/deepai-master-factory` (Last 30 Commits)

1. `87e54010` `[antigravity]` Remove `All subjects (unscoped)` option from `App.jsx`, rename header to `Learning Studio`, rebuild `frontend/dist/`.
2. `bd939631` `[freebuff]` Sync Step 1 artifacts and `build/dist` changes.
3. `33ce3d79` `[freebuff]` Step 1 TOC validation: `polity`, `economy`, `modern-history` all `ok=True` (14 checks each).
4. `7b6dfe13` `[freebuff]` Repair Step 1 TOC: per-subject `canonical_topics.<slug>.json` (`economy`: 24 topics, `modern-history`: 23 topics), purge quarantined book `1307f2201fea6637d62961de` from Polity, sync artifact timestamps, add syllabus provenance (`tools/stamp_syllabus_provenance.py`), audit remaining 10 subjects (`work/reports/STEP1-SUBJECT-READINESS-2026-12-10.md`).
5. `f326b2d8` `[kilo]` Repo hygiene (untracked 2,336 vendored `paper new nov/Python/` files), `webapp/` API envelope unwrapping + Next `16.5.1` security upgrade + `next.config.js` rewrite to `8089`, new `LineageView.jsx` in Vite UI, fixed `worker` import path, `C1_CRITERIA` (`13`), `ROOT` paths, and added Priority-1 GET route regression test.
6. `ff5f3f0d` `[antigravity]` Add `AGENTS.md` Section 12 (single workspace & Freebuff rule).
7. `97965930` `[antigravity]` Rename `mppsc new nov/` -> `paper new nov/` and `mppsc important/` -> `paper important/` (updated 410 files); move 5 Priority-1 GET routes (`/api/step0/book-index`, `/api/step2/proposals`, `/api/step3/chapter`, `/api/step4/visual-options`, `/api/step4/image-prompts`) above generic `/api/stepN/` handlers in `step0/server.py`.
8. `cb3776ad` `[antigravity]` Add `AGENTS.md` Section 11 (ban `C:\tmp\` script droppers and port-8089 polling).
9. `199c8d0e` `[freebuff]` Refuse legacy font headings (`LEGACY_FONT_CODEPOINTS`) and strip dot leaders in Step 1 (`step1/legibility.py`, `topic_dedup.py`, `validator_guard.py`).
10. `e4f6a14a` `[backend-fix]` Add per-subject API routes for Steps 0-5 and wire Step 1 reject endpoint.
11. `56d82584` `[antigravity]` Wire AI-tester, legibility, word-match, and dedup suites into `Step1Service._run_unit_tests`.
12. `f1154fa0` `[freebuff]` Add subject scaffold (`tools/scaffold_subjects.py`) and nested per-step sub-pipelines (`StepSubPipeline.jsx`).
13. `a3f8b2bf` `[kilo]` Lane B complete: Step 1 UI fixes and validation infrastructure.
14. `afda6f57` `[frontend-fix]` Add API routes for subjects and chapters; replace hardcoded data with API calls.
15. `710a5a2e` `[topic-dedup]` Merge duplicate TOC topics/subtopics in code (`step1/topic_dedup.py`).
16. `31c829fb` `[kilo]` Add `testing/run_all_suites.py` test-kind runner with Allure reporting and `summary.json`.
17. `de0f56ba` `[lane-b]` Organize `testing/` directory (`unit/`, `integration/`, `e2e/`, `ui/`, `reports/BUGS-AND-FIXES.md`).
18. `119b130c` `[kilo]` Aggregate all test results in `/api/reports/html` endpoint.
19. `47b96af1`, `6b2901c1`, `cfcdf187`, `986f0cb1` TOC cleanups for economy, modern-history, and polity.
20. `47293f5e`, `a2e686a1`, `5a687cac`, `ea042b48`, `50638958`, `dda5d738`, `e8850134`, `b653473d` Earlier Step 1 UI, `ARCHITECTURE-LOG.md`, `FOLDER-AND-TEST-STRUCTURE-PLAN.md`, and AI-tester work.

---

## 5. Current Verified State & Remaining Issues

### What Is Passing Right Now:
- `tools/step1_validate_snapshot.py` on `polity`, `economy`, and `modern-history`: **`state=PASS, ok=True, checks=14`** for all 3.
- `pytest "paper new nov/step1/tests"`: **`455 passed, 2 skipped, 0 failed`**.
- `tools/nodash.py "paper new nov"`: **`exit 0`** (zero U+2013/U+2014 dashes).
- `npm --prefix "paper new nov/frontend" run build`: **`exit 0`** (596.16 kB bundle warning only).
- `npm --prefix webapp run build` & `npx tsc --noEmit`: **`exit 0`**, `0` vulnerabilities.

### Known Remaining Bugs & Gaps:
1. **`test_tc01_book_md_index_positive` (`paper new nov/testing/e2e/test_api_contract.py:49`) FAILS with `KeyError: 'total_books'`:**
   - `tools/rebuild_book_md_index.py` rebuilt `book_md_index.json` (`450` books, `447` `md_ready`) with updated `learning-studio` paths, but it does not emit the top-level `total_books` key expected by `test_api_contract.py:49`.
2. **`test_tc08_10_11_modern_history_e2e_flow` (`paper new nov/testing/integration/test_pipeline_e2e_modern.py:183`) FAILS:**
   - `rev["checker_results"]["ok"]` returns `False` on the test fixture.
3. **Economy `G-COV-1` Syllabus Coverage at `77.2%` (98/127 units) vs `90%` floor:**
   - Remaining 10 gap units are Madhya Pradesh state agriculture/industry topics with no MP economy book in the current corpus. Modern History coverage is `72.7%`.
4. **10 Other Subjects Not Built Yet:**
   - Per `work/reports/STEP1-SUBJECT-READINESS-2026-12-10.md`: 5 `NO_EVIDENCE` (`ancient-history`, `medieval-history`, `language`, `exam`, `other`), 2 `NOT_RUN` (`geography`, `science`).
5. **Port Drift:**
   - `step0/server.py` defaults to `8090`, whereas `webapp/next.config.js`, `frontend/vite.config.ts`, and tests expect `8089` (and `backend/step0_backend` defaults to `8765`). Needs one canonical port configuration.
6. **Two Overlapping Webapps (`webapp/` Next.js vs `paper new nov/frontend/` Vite):**
   - Currently `server.py` serves `paper new nov/frontend/dist/`, while `webapp/` is a separate Next.js dashboard with rewrites to `127.0.0.1:8089`. Decide whether to unify on one UI or keep a clear boundary.
7. **Uncommitted Local Stray Files:**
   - `analyze_skel.py`, `freebuff-account-switch.ps1`, `freebuff-account-switch.ps1.md`, `webapp/AGENTS.md`, `work/polity_validation_before.json`, `webapp/tsconfig.tsbuildinfo`.

---

## 6. Target Architecture: Google Drive + Neon (Postgres) + Unified `secrets.env`

We want to complete the system cleanly with:
1. **Neon (Serverless Postgres) Integration:**
   - Replace/back fragile local JSON state (`pipeline-state.json`, `book_md_index.json`, job leases, validation/Allure run history, Step 1-5 gate records, and per-book deliverables) with a **Neon Postgres** schema (keeping static `book.html` + `book_proof.pdf` self-contained and offline-readable).
   - Store `DATABASE_URL` in gitignored `secrets.env` (never committed).
2. **Google Drive Integration:**
   - Keep Git strictly for code, schemas, and text deliverables; store large binary **source PDFs** (`subjects/<slug>/sources/`) and **generated exports** (`book.html`, `book_proof.pdf`, images) in Google Drive.
   - Note: On this Windows host, the Antigravity `gdrive` CLI bootstrap hit `curl: (60) schannel: SEC_E_UNTRUSTED_ROOT` against `storage.googleapis.com`. So the reliable options are either **Google Drive for Desktop** (`G:\My Drive\learning-studio\`) or a Python `google-api-python-client` adapter in `paper new nov/step0/.venv` using OAuth credentials in `secrets.env`.
3. **Unified `secrets.env` for Agents & Webapp:**
   - Single gitignored `secrets.env` (with a committed `secrets.env.example` template) supplying `NEON_DATABASE_URL`, free AI provider keys (`OPENROUTER_API_KEY`, `GEMINI_API_KEY`, etc.), and Google Drive OAuth config to both `server.py` / `free_model_router.py` and `webapp/`.

---

## 7. Questions for Google Gemini to Review & Answer

1. **Plan & Architecture Review:** Look at the current 2-UI split (`webapp/` Next.js + `paper new nov/frontend/` Vite), port drift (`8089` vs `8090` vs `8765`), and the Neon + Google Drive + `secrets.env` goal. What is broken or redundant, and what is the cleanest unified architecture?
2. **Immediate Bug Fixes:** Review the exact fixes needed for `test_tc01_book_md_index_positive` (`total_books`), `test_tc08_10_11_modern_history_e2e_flow`, and port unification (`8089`).
3. **Neon Schema & Sync Design:** Propose a minimal, clean Postgres table design for Neon (subjects, books, pipeline_runs, step_gates, validation_reports, drive_assets) that keeps static HTML book reading 100% independent of the database.
4. **Google Drive & `secrets.env` Design:** Recommend the safest Drive sync pattern that respects `AGENTS.md` Section 1 (no auto-sharing copyrighted source PDFs) and works cleanly on Windows without Schannel `curl` failures.
5. **Step-by-Step Execution Order:** Give a prioritized checklist to take `polity`, `modern-history`, and `economy` (then the remaining 10 subjects) cleanly from Step 1 through Step 5 without violating any Owner gate.
