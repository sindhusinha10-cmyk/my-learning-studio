# Handoff Prompt for Claude & Kilo: Step 0 + Step 1 Windows Hardening & Live Port 8089 Verification

## Context & Source Sync (Google Drive -> Windows Repo)
1. First extract `staged_update_2026-12-11.zip` (from the Google Drive repo root) over your local Windows checkout (`arena/deepai-master-factory`).
2. Read `MANIFEST-STAGED-CHANGES.md`, `specs/001-universal-book-pipeline/spec.md`, `work/status/mak.md`, and `architecture/ARCHITECTURE-LOG.md`.
3. Non-negotiable rules (`AGENTS.md`):
   - Zero `U+2013` (en-dash) and zero `U+2014` (em-dash) in any file (`python tools/nodash.py` exit `0`).
   - NEVER auto-accept Owner gates (`Step 1 accept_toc` must remain `is_accepted_toc: false` / `PENDING_M4_REVIEW`; `Step 5 sign-off` remains `PENDING`).

---

## 5 Specific Step 0 / Step 1 Issues to Fix & Verify on Windows

### Issue 1 (Critical): Eliminate Container / Host Absolute Paths in Runtime JSONs
- **Problem:** `paper new nov/runtime/step0/book_md_index.json` (`27` entries), `runtime/step1/{polity,modern-history,economy}/skeleton.json` (`67` entries), and `latest_step1_validation.json` (`evidence_root`) currently serialize absolute paths from the build host (`/working_dir/...`), which breaks cross-machine portability on Windows.
- **Fix:**
  - In `paper new nov/step0/book_index_loader.py` (`_discover_work_subjects_books` and `amend_subject_books`), store repo-relative POSIX paths (e.g. `work/subjects/economy/books/eco_res_01_.../book.md`) in `md_path`, and resolve relative paths against `REPO_ROOT` whenever reading files on disk.
  - In `tools/amend_step0_and_step1.py` and `tools/step1_validate_snapshot.py`, store repo-relative POSIX `evidence_root` (e.g. `paper new nov/runtime/step1/economy`) and normalize any absolute `md_path` in `skeleton.json` / `toc.json` to repo-relative POSIX paths.
  - Re-run `amend_step0_and_step1.py` on `economy`, `polity`, `modern-history`, and `current_affairs` and assert `0` occurrences of `/working_dir/` or hardcoded drive letters (`C:\`) in `book_md_index.json` and `runtime/step1/*/*.json`.

### Issue 2 (High): Diff `linked_subjects` and `title` in `amend_subject_books`
- **Problem:** `amend_subject_books()` in `paper new nov/step0/book_index_loader.py` currently compares only `(md_sha256, pages_done, md_path)`. When `linked_subjects` or `title` changes in `step0_meta.json` without changing `book.md`, `book_md_index.json` keeps stale `linked_subjects: None`.
- **Fix:** Include `sorted(prev.get('linked_subjects') or []) == sorted(entry.get('linked_subjects') or [])` and `prev.get('title') == entry.get('title')` in the unchanged check so metadata edits always persist to `book_md_index.json`.

### Issue 3 (High): Prune Deleted `work_subjects` Books Without Touching Off-Host Books
- **Problem:** If a user deletes an unwanted `.md` book from `work/subjects/<subject>/books/`, `amend_subject_books()` and `amend_step0_and_step1()` leave its ghost entry in `book_md_index.json` and `toc.json`.
- **Fix:** For the target subject only, detect any existing entry with `discovery == 'work_subjects'` whose `book_id` is no longer present on disk, remove it from `book_md_index.json` (`removed` list in report) and from `toc.json` (`books`, `toc`, `sheets`, `gaps`, `refused`), while strictly preserving all `jobs.json` / `linked_run` off-host books.

### Issue 4 (Medium): Detect & Surface Unconverted Raw `.pdf` Files in `POST /api/step0/amend-subject`
- **Problem:** `amend_subject_books()` handles new/edited `book.md` files and repairs `pages.json`, but ignores raw `.pdf` files dropped into a subject folder that have not yet been extracted by `worker.py`.
- **Fix:** Scan `work/subjects/<subject>/` for `.pdf` files without a matching `book.md`, return them under `step0.pending_pdfs`, and (when `worker.py` is available on Windows and `extract_pdfs: true` is passed) trigger single-book Step 0 extraction for just those PDFs before running Step 1. Surface `pending_pdfs` cleanly in the `Step1View.jsx` amend banner.

### Issue 5 (Medium): Strict Subject Slug Validation (Path Traversal Guard)
- **Problem:** `POST /api/step0/amend-subject` and `GET /api/step1/gap-notification` in `paper new nov/step0/server.py` accept arbitrary `subject` strings before constructing paths.
- **Fix:** Validate `subject` against `^[a-z0-9][a-z0-9_-]{0,63}$` and return HTTP `400` (`{"ok": false, "error": "Invalid subject slug"}`) on invalid input.

---

## Verification Checklist on Windows (Port 8089)
1. Add regression tests for Issues #1 through #5 in `paper new nov/step1/tests/test_step0_amend_and_step1.py`.
2. Run `python tools/verify_all_local.py` and `python "paper new nov/testing/run_all_suites.py"` (including `test_pipeline_e2e_modern.py` with `worker.py` present).
3. Run `python tools/amend_step0_and_step1.py --subject geography` and `--subject science` against local Windows PDFs/MDs (using the new `canonical_topics` + `syllabus` files).
4. Start the server on Port `8089` and verify in browser:
   - `GET /api/step1/gap-notification?subject=polity` and `GET /api/step1/state?subject=polity` (`gap_notification` attached, `is_accepted_toc: false`).
   - `POST /api/step0/amend-subject` via the **Amend subject (Step 0 + 1)** button in `Step1View.jsx`.
   - **Copy AI research prompt** button on the non-blocking **Subject Note** card.
5. Run `python tools/nodash.py` (exit `0`) and update `work/status/kilo.md` / `architecture/ARCHITECTURE-LOG.md` with exact results.
