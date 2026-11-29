# Phase 6: Step 0 UI - Enhanced Book Production Console -- Specification

**Created:** 2026-11-29
**Ambiguity score:** 0.08 (gate: <= 0.20)
**Requirements:** 8 locked
**Mode:** auto (full codebase knowledge; spec derived from live code + explicit owner decisions)

## Goal

The Step 0 FastAPI webapp at `mppsc new nov/step0/` is upgraded so that: selecting a book auto-displays the original PDF and any available MD side-by-side without modal friction; multiple books can be queued and converted in parallel with a live batch queue tab; metric cards show book-conversion progress (not raw process counts); each subject group shows a progress bar; and a compact page-tile strip visualises conversion status during active jobs.

## Background

**What exists today (confirmed from live code at `b2f63e9c`):**

- `mppsc new nov/step0/index.html` (19 lines, all minified) -- single-page HTML+CSS+JS, 34 KB
- `mppsc new nov/step0/server.py` (451 lines) -- stdlib `http.server`, endpoints: `GET /api/state`, `GET /api/tools`, `GET /api/book-pdf`, `GET /api/artifact`, `POST /api/scan`, `POST /api/check-images`, `POST /api/start`
- `mppsc new nov/step0/worker.py` -- background PDF extraction worker
- Server live at `http://127.0.0.1:8089`, 228 PDFs across 6 subject roots (Economy 138, Polity 40, Modern History 25, etc.)
- Book detail uses **modal dialogs** for PDF and MD preview -- separate open/close clicks required
- No multi-book selection or batch queue; must click books one at a time
- Metric cards show: PDFs inventoried / MD files generated (unreviewed) / Book processes running / OCR page processes running -- no conversion progress visible
- Subject group headers have no progress bar
- No page-tile strip during active conversion

**Key constraints from prior sessions:**
- No VBScript, no OS persistence, no schtasks
- Zero U+2013/U+2014 dashes in all authored content
- No paid AI or generative AI calls in Step 0
- Branch `arena/deepai-master-factory` only; no force push
- FastAPI + plain HTML/JS (no Next.js rebuild for this tool)
- Private PDFs/transcripts must remain gitignored

## Requirements

1. **Split-screen detail view**: When a book is selected, the original PDF and the MD result are shown side-by-side in the detail panel without opening modals.
   - Current: PDF and MD both require a modal popup (separate click to open, separate click to close); the detail panel shows controls and tabs only
   - Target: Detail panel renders a 2-column split (left ~45% iframe for original PDF, right ~55% for MD result or action area); PDF iframe loads automatically on book select via `GET /api/book-pdf`; MD text renders in the right pane when available; "No MD yet" empty state renders with Convert button when unavailable; existing modals for PDF/MD are replaced by this inline view
   - Acceptance: Select any book with an existing MD -- left iframe shows the PDF without clicking any button; right pane shows MD text; no modal appears; select a book without MD -- right pane shows Convert action with pipeline steps

2. **Improved metric cards**: The 4 metric cards surface book-conversion progress, not raw process counts.
   - Current: Cards show "PDFs inventoried", "MD files generated, unreviewed", "Book processes running", "OCR page processes running" -- none show subject-level or conversion-fraction progress
   - Target: Cards show (a) Total PDFs, (b) MD Ready (count + thin green progress bar fraction e.g. 12/228), (c) Active conversions (book processes), (d) Books with images detected (from imageCheckCache). Card (b) has a visual progress bar. Labels use plain English without jargon.
   - Acceptance: `GET /api/state` returns `books_with_md_count` and `total_books`; cards (a) and (b) render those values and card (b) shows a CSS progress bar; card (d) updates when `imageCheckCache` grows

3. **Per-subject progress bars**: Each subject group header in the left book list shows a progress bar and fraction (n converted / total).
   - Current: Subject group headers show subject name and book count badge only
   - Target: Subject header shows "History: Modern [3/25]" and a narrow 4px progress bar coloured by subject (History=indigo `#4f46e5`, Polity=green `#137d70`, Economy=amber `#8b6018`, Language=teal `#0d9488`, default=slate `#627485`)
   - Acceptance: Subject header for Modern History shows the correct fraction when 3 of 25 books have `md_ready=true`; the bar width is proportional to the fraction; no U+2013 or U+2014 in any authored text

4. **Multi-book checkboxes + Queue Selected button**: Each book card in the library has a checkbox; selecting multiple books and clicking "Queue Selected" starts all of them.
   - Current: No checkbox on book cards; no batch selection; `POST /api/start` takes a single `book_id`
   - Target: Each book card has a checkbox (left of title); a "Select all in [subject]" toggle appears in the subject header; a floating "Queue N books" button appears in the library header when N > 0 books are checked; clicking it calls a new `POST /api/batch-start` endpoint with `{book_ids: [...], action, language, engine, workers}` which enqueues each book as a separate job
   - Acceptance: Check 3 books from different subjects -- "Queue 3 books" button appears; clicking it fires `POST /api/batch-start` and all 3 jobs appear in `/api/state` as QUEUED; unchecking all books removes the floating button

5. **Batch Queue tab**: A top-level "Batch Queue" tab (alongside the main library view) shows all queued/running/done books with individual progress bars.
   - Current: No batch queue view exists; running books are only visible inside each book's own detail panel
   - Target: A "Batch Queue" tab (accessible from a nav pill or header tab) renders all jobs (QUEUED, RUNNING, COMPLETED, ERROR) as a list; each row shows book title, subject badge, status badge, a progress bar (pages_done/page_count), and a cancel button (for QUEUED/RUNNING); completed rows show MD ready link
   - Acceptance: After queuing 3 books, the Batch Queue tab shows 3 rows; each row's progress bar updates every 1.5 s from the existing state poll; clicking cancel on a QUEUED job removes it (via a new `POST /api/cancel` endpoint returning 200 or 404)

6. **Live page-tile strip during conversion**: While a book is converting, a compact color-coded grid of all pages is shown in the detail panel (or Batch Queue row).
   - Current: Active job shows a text progress bar (pages_done / page_count) only; individual page states are in `page_workers` array but not visualised
   - Target: A grid of 18x18 px tiles renders for active jobs; colour coding: green=NATIVE (extracted text), teal=MIXED (text+image), blue=OCR (image-only page), grey=BLANK, red=ERROR; tiles update every 1.5 s from the existing `/api/state` poll (no new endpoint needed); hovering a tile shows "Page N: [status] ([chars] chars)" tooltip
   - Acceptance: Start a conversion on any book -- page tiles appear and update during conversion; after completion tiles remain showing the final per-page states; no additional API endpoint is required (uses existing `page_workers` in state)

7. **Typography and visual polish**: Font sizes, spacing, and colour accents are improved for readability.
   - Current: Book list items use 13px font and 10px 14px padding; subject headers have no colour accent; button groups mix primary and secondary actions without visual hierarchy; empty state is minimal
   - Target: Book list items use 14px font and 13px 18px padding; subject headers have a 3px left coloured border matching subject colour palette (see R3); primary action button (Convert / Queue) is separated from secondary (Inspect, Check images) by a gap or divider; metric cards have a 2px top-border accent in `--green`; empty state shows "0/228 books converted -- select a book on the left to begin" with a subtle icon
   - Acceptance: Measured in browser DevTools: `.book strong` computed font-size = 14px; `.subjhead` has `border-left: 3px solid <subject-colour>`; no U+2013 or U+2014 in any authored HTML; `GET /` returns HTTP 200 with new content

8. **No-dash compliance**: All authored HTML, CSS, JS, and Python in `mppsc new nov/step0/` contain zero U+2013 (en-dash) and zero U+2014 (em-dash) characters.
   - Current: Existing code passes (confirmed by prior lint); new additions must also pass
   - Target: All new authored content in index.html and server.py passes `tools/nodash.py`
   - Acceptance: `python tools/nodash.py mppsc\ new\ nov/step0/index.html mppsc\ new\ nov/step0/server.py` exits with code 0 and reports 0 violations

## Boundaries

**In scope:**
- `mppsc new nov/step0/index.html` -- full rewrite to split-screen layout, batch queue tab, improved metric cards, subject progress bars, page-tile strip, typography polish
- `mppsc new nov/step0/server.py` -- add `POST /api/batch-start`, `POST /api/cancel`; add `books_with_md_count` to `/api/state` response; no other structural changes
- Branch `arena/deepai-master-factory` only; atomic commit after files verified

**Out of scope:**
- `mppsc new nov/step0/worker.py` -- no changes required (page_workers already emitted)
- `mppsc new nov/backend/` -- SQLite/alembic backend phase is a separate milestone
- OCR engine installation (tesseract, rapidocr) -- separate owner decision required
- Vision-AI image explanation pass -- not authorized; separate phase
- Next.js webapp changes -- Step 0 console is a standalone local tool
- Deployment or public hosting -- private local tool only
- Any changes to files outside `mppsc new nov/step0/`

## Constraints

- Server is stdlib `http.server` (not FastAPI/uvicorn); all endpoints are synchronous Python; no new third-party packages may be introduced
- Port 8089, existing `--source-root` flags, existing CSRF token and auth scheme must be preserved
- Zero U+2013/U+2014 in all authored content (AGENTS.md rule)
- All new JS must work without any build step (plain ES2020 in a `<script>` tag)
- No VBScript, no OS persistence, no schtasks, no Registry writes (AGENTS.md rule)
- Private PDFs stay gitignored; `mppsc new nov/runtime/` must not be committed

## Acceptance Criteria

- [ ] Selecting a book with an existing MD shows PDF in left iframe and MD text in right pane without any modal click
- [ ] Selecting a book without MD shows the right pane with Convert action and step pipeline cards
- [ ] Metric card (b) shows "X/228 MD Ready" and a CSS progress bar whose width = X/228 * 100%
- [ ] Each subject header shows "Subject [X/N]" fraction and a coloured 4px progress bar
- [ ] Checking 3 books makes a "Queue 3 books" button appear; clicking it fires `POST /api/batch-start` and all 3 jobs are QUEUED in `/api/state`
- [ ] Batch Queue tab renders all jobs with per-row progress bars updating every 1.5 s
- [ ] Active conversion shows page tiles (18x18 px) colour-coded by page state; tiles update without page reload
- [ ] `python tools/nodash.py "mppsc new nov/step0/index.html" "mppsc new nov/step0/server.py"` exits 0
- [ ] `GET /` returns HTTP 200 after server restart with no errors in log
- [ ] `POST /api/batch-start` with 2 valid book_ids returns 202 and both jobs appear in next `/api/state` poll

## Edge Coverage

**Coverage:** 7/7 applicable edges resolved * 0 unresolved

| Category | Requirement | Status | Resolution |
|---|---|---|---|
| empty-state | R1 | covered | Right pane shows Convert action with step cards when no MD exists |
| concurrent-mutation | R4 | covered | batch-start enqueues atomically via store.lock; duplicate book_id in batch is deduplicated server-side |
| large-input | R6 | covered | Page tile grid capped at 500 tiles max; overflow shows "+N more" badge |
| boundary-value | R2 | covered | Card (b) shows "0/228" when no books converted; bar width = 0px |
| cancellation | R5 | covered | Cancel on a QUEUED job removes it; Cancel on RUNNING job sends SIGTERM and marks INTERRUPTED |
| invalid-input | R4 | covered | batch-start ignores book_ids not in catalog; returns 400 if all ids invalid |
| encoding | R8 | backstop | nodash.py run as acceptance test on both files |

## Prohibitions (must-NOT)

**Coverage:** 3/3 resolved * 0 unresolved

| Prohibition | Requirement | Status | Verification |
|---|---|---|---|
| MUST NOT introduce U+2013 or U+2014 dashes in any authored HTML/CSS/JS/Python | R8 | resolved | test -- nodash.py exit-0 check on both files |
| MUST NOT commit PDF source files or runtime/ output paths | R1,R6 | resolved | judgment -- .gitignore already covers runtime/; verify no new git-add of PDFs |
| MUST NOT introduce new third-party Python package imports in server.py or worker.py | all | resolved | judgment -- grep for new `import` statements in diff; only stdlib + already-installed packages allowed |

## Ambiguity Report

| Dimension | Score | Min | Status | Notes |
|---|---|---|---|---|
| Goal Clarity | 0.95 | 0.75 | ok | 8 specific requirements, each with current/target/acceptance |
| Boundary Clarity | 0.98 | 0.70 | ok | Explicit in/out-of-scope lists; named files; named exclusions |
| Constraint Clarity | 0.90 | 0.65 | ok | Port, auth, no-new-packages, no-dash all stated |
| Acceptance Criteria | 0.92 | 0.70 | ok | 10 pass/fail checkboxes, all mechanically verifiable |
| **Ambiguity** | **0.08** | <=0.20 | **ok** | |

## Interview Log

| Round | Perspective | Question summary | Decision locked |
|---|---|---|---|
| 1 | Researcher (auto) | What exists in index.html and server.py today? | 19-line minified HTML; 7 endpoints; modal-based PDF+MD preview |
| 2 | Simplifier (auto) | What is the irreducible core if 50% cut? | Split-screen viewer (R1) + batch queue (R4); everything else is enhancement |
| 3 | Boundary Keeper (auto) | What is NOT this phase? | backend/alembic, OCR install, vision-AI, Next.js, public deployment |
| 4 | Failure Analyst (auto) | What breaks the phase? | Missing no-dash check; modal regression; batch-start atomicity failure |

---

*Phase: 06-step-0-ui-enhanced-book-production-console-upgrade-the-step*
*Spec created: 2026-11-29*
*Next step: /gsd-plan-phase 6 -- implementation plan (how to build what is specified above)*
