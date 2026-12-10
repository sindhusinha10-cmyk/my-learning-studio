# Owner End-to-End Vision & Validation Brief (Steps 0 to 5, UI, & Testing)

This document is the shared reference for **Mak**, **Aniket**, **Kilo**, **DeepAI-Legion**, and **Google Gemini** tasks on `arena/deepai-master-factory`.
Read this alongside:
- `AGENTS.md`
- `architecture/ARCHITECTURE-LOG.md`
- `architecture/FOLDER-AND-TEST-STRUCTURE-PLAN.md`
- `architecture/GEMINI-MASTER-REVIEW-PROMPT.md`
- `paper new nov/protocol for ai/CANONICAL-FOLDER-AND-INTAKE-PLAN.md`
- `paper new nov/testing/stories/STORYTELLING-STYLE-AC-SPEC.md`
- `paper new nov/testing/stories/STEP0-STORIES-AC-TESTS.md` through `STEP5-STORIES-AC-TESTS.md`

**Antigravity Session Context IDs:**
- Current `learning-studio` session: `b147d151-146d-414e-b40b-f373cd071c8a`
- Prior session: `c316a51c-dcb1-4f6b-b669-bc75f81b0abf`

---

## 1. End-to-End Pipeline Vision (Steps 0 to 5)

### Step 0: Intake, OCR & SHA-256 Deduplication
- **Goal:** Ingest raw PDFs, DOCX, Markdown, or notes per subject without duplicating work.
- **How it works:** Compute `SHA-256` before writing. If an identical verified `book.md` + `step0_meta.json` already exists, reuse it. Otherwise convert to `book.md` + `pages.json`, archive raw PDFs outside Drive (`E:\learning-studio-archive\done-pdfs\<subject>\`), and record `source_sha256` + `archive_path`.
- **Per-book deliverables (`subjects/<slug>/books/<book-id>/`):** `implementation.json`, `user-stories.md`, `acceptance-criteria.md`.

### Step 1: TOC Extraction, Coverage & Deterministic Book-to-TOC Mapping
- **Goal:** Build a clean, sensible, domain-accurate TOC for each subject (not final forever, but structurally sound) AND a **deterministic book-to-TOC mapping** so Step 2 can run fast and in parallel.
- **What must be validated:**
  - Does the TOC make sense? (Zero PUA bullets, zero `ffi` ligatures, zero truncated body-text sentence fragments, zero numbered/unnumbered duplicates.)
  - Is syllabus coverage (`G-COV-1`) honestly measured? (Separate **matcher/alias misses** like `State Executive` in Polity or `Treaty of Bassein` / `Economic Drain` in Modern History from **true missing-corpus gaps** like MP-specific economy books.)
  - Is every book passage/sheet mapped cleanly to its target TOC node?
- **Manual Owner Gate:** `Step 1 accept_toc` (never auto-accepted by any agent).

### Step 2: Evidence & Source-Faithful Placement (Parallel Sub-Pipelines)
- **Goal:** Deterministically and rapidly place book passages onto the approved Step 1 TOC nodes in parallel, producing `our_data.json`, conflict logs, and omission logs across Step 2 sub-pipelines.

### Step 3: Teacher Writing, Storytelling & 6-Pillar Checkers
- **Goal:** Teach as a skilled, accurate teacher (`STORYTELLING-STYLE-AC-SPEC.md` and `AGENTS.md` Section 3.1) — clear causal reasoning where supported, no hardcoded `phase-trigger`/`phase-mech` templates, zero U+2013/U+2014 dashes, and all 6 checkers passing.

### Step 4: Book Assembly, Static Visuals & Print-Safe PDF
- **Goal:** Assemble self-contained static `book.html` (complete with JavaScript disabled), inline SVGs with `sr-only` text twins, and print-safe `book_proof.pdf`.

### Step 5: Release Gate & Exports
- **Goal:** Independent verification, Allure test reports, Neon Postgres state sync, and Google Drive export (`GDRIVE_OUTPUTS_FOLDER_ID` for generated outputs only; raw source PDFs stay private).
- **Manual Owner Gate:** `Step 5 sign-off` (never auto-accepted by any agent).

---

## 2. UI & Testing Vision

- **UI (`paper new nov/frontend/` - Learning Studio on Port `8089`):**
  - Strictly **per-subject** (no unscoped global view).
  - Shows per-step sub-pipelines (`StepSubPipeline.jsx`), `LineageView.jsx` (tracing one source block from Step 0 through Step 5), per-book `implementation.json` / `user-stories.md` / `acceptance-criteria.md`, and Allure test reports.
- **Testing (`paper new nov/testing/`):**
  - Kind-separated suites: `unit/`, `integration/`, `e2e/`, `ui/` via `run_all_suites.py` with Allure reports and `reports/BUGS-AND-FIXES.md`.
  - Every step must have explicit test cases verifying: (1) TOC sanity & coverage, (2) book-to-TOC mapping determinism, (3) Step 2-4 sub-pipelines, and (4) zero forbidden dashes (`tools/nodash.py`).

---

## 3. Non-Overlapping Assignment (Mak vs. Aniket)

- **Mak:** Port `8089` unification (`step0/config.py`, `server.py`, `vite.config.ts`), Step 1 normalizer/PUA/NFKC/truncated-heading/alias fixes (`polity`, `modern-history`), 3 new `validator_guard.py` checks, Neon `db/migrations/001_init.sql`, and `tools/drive_sync.py`.
- **Aniket:** `economy` deep audit & `canonical_topics.economy.json` alias/gap fixes, `work/subjects/<slug>/` migration per `CANONICAL-FOLDER-AND-INTAKE-PLAN.md`, and fixing `test_tc08_10_11_modern_history_e2e_flow` so `run_all_suites.py` exits `0`.

Both must validate what is **not proper** in each step and report findings honestly before advancing any gate.
