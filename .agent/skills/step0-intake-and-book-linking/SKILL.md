---
name: step0-intake-and-book-linking
description: Operational runbook for Step 0 material intake, link_existing vs. new_book routing, canonical book/current folder hygiene, current_index.json rebuilds, duplicate-filename checks, and frozen-TOC protection on Port 8089.
---

# Step 0: Material Intake, Book Linking & Index Hygiene

Use this skill whenever onboarding new PDFs, Markdown books, research notes, or Current Affairs updates into the MPPSC/UPSC Learning Studio (`paper new nov/`, Port `8089`).

## Non-Negotiable Invariants

- **Zero Forbidden Dashes:** Never emit `U+2013` (en-dash) or `U+2014` (em-dash) in any Markdown book, metadata JSON, filename, or log. Use ASCII hyphens (`-`) or colons (`:`).
- **Manual Owner Gates:** Never auto-accept `Step 1 accept_toc` or `Step 5 sign-off` (`PENDING`, `auto_signed: False`).
- **Frozen TOC Protection:** Never overwrite, delete, or unlock accepted/frozen Step 1 TOC nodes during Step 0 intake. New or updated material must flow downstream via hash-based `dirty_units.json` and `mode="delta"`.
- **Port & Contract Preservation:** Keep the Studio API bound to Port `8089` and preserve Mak Neon's Step 4 visual curation parameters.

## Canonical Folder Layout

Validate `subject` against `^[a-z0-9_-]+$` before creating or modifying any path:

1. **Static Books:**
   - `work/subjects/<subject>/books/<book_slug>/book.md` (must contain real extracted text with clean `#`/`##` headings and `<!-- page: N -->` or `[Page N]` markers; never a pointer stub)
   - `work/subjects/<subject>/books/<book_slug>/pages.json` (must be non-empty JSON array; `[]` or `<= 2` bytes is rejected as `STUB_OR_EMPTY_PAGES`)
   - `work/subjects/<subject>/books/<book_slug>/step0_meta.json` (source path, edition/version, byte size, `source_sha256`, intake mode)
2. **Subject-Native Current Affairs:**
   - `work/subjects/<subject>/current/<slug>.md`
3. **Global Cross-Subject Current Affairs (Bridged via `linked_subjects`):**
   - `work/subjects/current_affairs/current/<slug>.md` (declares `linked_subjects: ["economy", "polity", ...]`)
4. **Indexes & State Ledgers:**
   - `work/state/book_md_index.json`
   - `work/subjects/<subject>/current_index.json`
   - `work/subjects/<subject>/pipeline-state.json`

## Decision Rule: `link_existing` vs. `new_book`

Before writing files or calling `POST /api/step0/link-material`, inspect `GET /api/step0/book-index` and `work/subjects/<subject>/books/`:

- **Choose `link_existing`** when:
  - A canonical `<book_slug>` already exists for the same title/edition or same `source_sha256`, OR
  - You are attaching a pre-converted `book.md` / `pages.json` or supplementary pages to an already registered catalog entry without creating a duplicate book ID.
- **Choose `new_book`** when:
  - The source is a genuinely distinct book, report, or independent-research volume with no matching slug or `source_sha256` in `work/subjects/<subject>/books/`, AND
  - The source belongs to `<subject>` (misclassified files must be quarantined with `status: "NOT_USABLE"`, never admitted as a subject book).

## Operational Checklist

1. **Pre-Intake Duplicate & Freshness Check:**
   - Verify no duplicate filenames or browser-suffixed siblings (e.g., `book (1).md`, `server (1).py`) exist in the target folder using `scan_duplicate_filenames` (`paper new nov/step0/routers/system_health.py`).
   - If syncing with Google Drive, move any superseded or duplicate files to `mppsc/_gemini_backup/can be delete/` before replacing.
   - If frontend UI files were modified, check `GET /api/system/frontend-freshness` and rebuild `paper new nov/frontend/dist/` when `is_stale: true`.
2. **Confirm Subject Scaffold:**
   - Query `GET /api/subjects`. If `<subject>` is not yet onboarded, call `POST /api/subjects/onboard` (idempotent; initializes `work/subjects/<subject>/{books,current}/` and `pipeline-state.json` with `PENDING` Owner gates).
3. **Link or Register Material (`POST /api/step0/link-material`):**
   - Backed by `paper new nov/step0/material_linker.py`.
   - Pass `{ "subject": "<subject>", "mode": "link_existing" | "new_book", "book_slug": "<book_slug>", "source_path": "<path>", "material_type": "book" | "current" }` (plus `book_id` when linking to an existing catalog record).
   - Confirm the response reports valid `book.md` bytes, non-empty `pages.json`, and computed `source_sha256`.
4. **Rebuild Current Affairs Index (`POST /api/step0/current-index/rebuild`):**
   - Call `POST /api/step0/current-index/rebuild` with `{ "subject": "<subject>" }` after any addition or edit under `work/subjects/<subject>/current/` or `work/subjects/current_affairs/current/`.
   - Verify via `GET /api/step0/current-index?subject=<subject>` that:
     - Subject-local files carry `source_origin: "subject_local"`.
     - Global CA files listing `<subject>` in `linked_subjects` carry `source_origin: "global_ca_bridge"`.
     - Duplicate slugs resolve deterministically in favor of `subject_local`.
     - `current_sha256` updates deterministically.
5. **Validate Step 0 Books & Protect Frozen TOCs:**
   - Run `POST /api/step0/validate-books` for `<subject>` to confirm zero stub books (`md_ready: true`) and zero `U+2013`/`U+2014` dashes.
   - Check `GET /api/step1/acceptance-status?subject=<subject>`. If `is_accepted: true`, do NOT reset or unlock the TOC; hand off to Step 1 in `mode="delta"` so only hash-changed books update `dirty_units.json`.

## Key Endpoints (Port `8089`)

| Method | Endpoint | Purpose |
| :--- | :--- | :--- |
| `GET` | `/api/subjects` | List onboarded subjects |
| `POST` | `/api/subjects/onboard` | Idempotently scaffold a new subject |
| `GET` | `/api/step0/book-index` | Inspect registered books and `md_ready` status |
| `POST` | `/api/step0/link-material` | Link material via `link_existing` or `new_book` (`material_linker.py`) |
| `GET` | `/api/step0/current-index?subject=<subject>` | Inspect merged subject + global bridged CA index |
| `POST` | `/api/step0/current-index/rebuild` | Rebuild `current_index.json` and recompute `current_sha256` |
| `POST` | `/api/step0/validate-books` | Validate extracted `book.md` and `pages.json` integrity |
| `GET` | `/api/system/frontend-freshness` | Check whether `frontend/dist/` is stale vs. `frontend/src/` |

## Failure & Escalation Rules

- **Stub or Empty Extraction (`pages.json` is `[]` or `book.md` is a pointer stub):** Stop immediately. Do not promote to Step 1. Re-run OCR/extraction or mark `md_ready: false` (`STUB_OR_EMPTY_PAGES`).
- **Invalid `subject` Slug (HTTP `400`):** Reject path-traversal or uppercase/space slugs; normalize to `^[a-z0-9_-]+$` before retrying.
- **Misclassified Non-Subject Source:** Quarantine in per-book `implementation.json` (`status: "NOT_USABLE"`) and exclude from Step 1 intake.
- **Duplicate Filename Collision (Exit Code `2`):** Halt sync/intake, archive duplicate or `(1)`-suffixed copies into `mppsc/_gemini_backup/can be delete/`, and re-verify before proceeding.
- **Locked/Frozen TOC Conflict:** Never force-overwrite an accepted TOC. Escalate to Step 1 `mode="delta"` or ask the Owner for an explicit rollback if a structural TOC reset is genuinely required.
