# Canonical Folder Structure and New-File Intake Plan

Status: Proposed canonical layout for `my-learning-studio` (Option B compatible, zero-breakage migration).

## 1. Four Top-Level Zones

1. **`paper new nov/` - Application & Pipeline Engine Only**
   - `backend/`, `step0/` .. `step5/` (pipeline logic and `tests/`)
   - `frontend/` (Learning Studio UI; `node_modules` linked via directory junction to `E:\mppsc-frontend-node_modules`)
   - `protocol for ai/` (Option B execution pack, specs, prompts, architecture docs)
   - `runtime/` (gitignored ephemeral lock, PID, and runtime logs only - never canonical state)

2. **`work/` - Canonical Subject Data, Reports, and Coordination**
   - `work/subjects/<subject>/` (one directory per subject: `modern-history`, `polity`, `economy`, `ancient-history`, `medieval-history`, `geography`, `mp-gk`, `science`, etc.):
     - `pipeline-state.json` (single durable gate state via `tools/pipeline_state.py`)
     - `books/<book_id>/` (`book.md`, `step0_meta.json`, `pages.json`)
     - `step1/` (`toc.json`, `skeleton.json`, `coverage.md`, `GAPS.md`)
     - `step2/` .. `step5/` (approved passages, blueprints, drafts, static HTML/PDF outputs)
     - `reports/step0..step5/` (`implementation.json`, `validation.json`, `testing.json`, `junit.xml`, `allure.html`)
   - `work/coordination-v1/` (mail and event ledger)

3. **`architecture/` & `tools/` - Shared Reference & Automation**
   - `architecture/` (optional teaching inspiration such as `way of teaching again.md`, design specs)
   - `tools/` (`pipeline_state.py`, `verify_zero_dash.py`, `coordination/`, `sync_every_5min.bat`)

4. **Outside Repo/Drive (`E:\learning-studio-archive\`) - Heavy Binaries & Caches**
   - `E:\learning-studio-archive\done-pdfs\<subject>\` (raw PDFs archived after verified `book.md` extraction)
   - `E:\mppsc-cache\` (`PYTHONPYCACHEPREFIX` and `PYTEST_ADDOPTS` cache dir)
   - `E:\mppsc-frontend-node_modules\` (`frontend/node_modules` via `mklink /J`)

## 2. How New Files (Uploaded or Copied) Are Treated

Whenever a new PDF, DOCX, Markdown, or data file is uploaded through Learning Studio or copied into a local folder:

1. **Compute Hash & Check Duplicates (`SHA-256`)**
   - Calculate exact `SHA-256` before writing anything.
   - Check `work/subjects/<subject>/books/` for an existing entry matching `source_sha256` or canonical book ID.

2. **Reuse vs. New Ingestion (`Step 0`)**
   - **Exact match already verified (`book.md` + `step0_meta.json` non-empty):** Reuse existing Markdown immediately. Never overwrite existing non-empty `validation.json` / `testing.json` or reset passing steps.
   - **New file or changed `SHA-256`:**
     1. Place/convert output strictly into `work/subjects/<subject>/books/<book_id>/book.md`.
     2. Generate `pages.json` and `step0_meta.json` recording `source_sha256`, original source path, and archive path.
     3. Preserve all other books and other subjects untouched.

3. **Targeted Downstream Refresh (No Silent Deletion)**
   - Adding or updating a source book marks **only that subject's** Step 1+ TOC/coverage as needing re-validation (`STALE` for Step 1+ until rebuilt and Owner clicks `Accept TOC` again on the new TOC hash).
   - Existing `PASS` / `PASSED` states cannot be overwritten with `{}` or downgraded without `--confirm USER_APPROVED_RESET` (`tools/pipeline_state.py` guardrail).

4. **Archive Binary & Verify**
   - Once `book.md` is verified (non-empty + `python tools/verify_zero_dash.py` clean), move the raw PDF out of the synced repo into `E:\learning-studio-archive\done-pdfs\<subject>\` and record that archive path in `step0_meta.json`.
   - Re-run Step 0 validation and tests so `work/subjects/<subject>/reports/step0/{implementation,validation,testing}.json` store the updated `SHA-256` bindings.

## 3. Incremental Retirement of Legacy Duplicate Folders

Legacy folders (`subjects/<subject>/`, `polity/`, `polity-New/`, `economy/`, `history/`, `geography/`, `english/`, `language/`, `paper important/`) must **not** be bulk-deleted:

1. Audit unique artifacts in the legacy folder that do not yet exist in `work/subjects/<subject>/`.
2. Migrate or link those artifacts into `work/subjects/<subject>/`.
3. Update any remaining references/tests and verify green in Learning Studio.
4. Archive/remove the empty duplicate legacy folder only after verification passes.
