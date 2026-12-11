# GSD Phase 03 Plan: Commercial PDF Publishing, Release Preflight, Errata & One-Go Drive Sync

**Goal:** Transform approved books into bookstore-grade commercial PDFs (`book_digital.pdf` + `book_print.pdf`), enforce commercial licensing and preflight gates, add post-release Errata patching, and expose the read-only Story Seed export for the future Cartoon Studio Webapp.
**Estimated Scope:** Tasks `T3.18`, `T3.19` (Workspace 6), plus Multi-Subject Scale & Drive Release

---

## Step-by-Step Build Sequence

### Step 3.1 - Commercial Book Pagination & Dual-Edition Export (`Aniket`)
1. Upgrade Step `4E` / `5D` to **CSS Paged Media (`Paged.js` in headless Chromium)** (with optional `Typst` batch compiler hook in Phase 3B):
   - Alternating `@page :left` / `@page :right` running chapter headers & page numbers, mirror binding gutters, widow/orphan line control, `break-inside: avoid` on tables/SVGs/comic strips, and live `target-counter()` TOC + PDF bookmarks.
2. Auto-assemble **Commercial Front-Matter & Back-Matter** from `book_profile.yaml` and `db_store`:
   - Cover (+ physical spine-width calculator), Half-Title, Title Page, Copyright & Imprint (`v1.0`, ISBN slot, explicit AI-Generated Illustration Disclosure, Open-Archive Image Credits), "How to Use This Book", auto-paginated TOC + List of Maps & Infographics, Master Glossary (`continuity_ledger`), Verified Source Bibliography, and Exam Revision SVG Appendix (plus standalone A4/A3 `.exam_companion.pdf` wall-chart export).
3. Export **Dual Commercial Editions**:
   - `book_digital.pdf`: RGB documentary palette, clickable TOC & story <-> SVG jump links, compressed `< 15-25 MB`, optional Buyer Watermark helper (`"Licensed copy for ..."` at download time).
   - `book_print.pdf`: `100%` embedded fonts, `>= 300 DPI` rasters, mirror binding gutters, `3mm` bleed/trim boxes, high-contrast print-safe/CMYK-safe palette, flattened transparencies.

### Step 3.2 - Commercial Rights, Logo Hygiene & `5B-Preflight` (`Aniket` + `Kilo`)
1. **`CRIT-COMM-LIC` Gate:** Hard-reject `CC-BY-NC` and unknown-license archival images; allow ONLY `Public Domain`, `CC0`, `CC-BY`, compliant `CC-BY-SA`, `DATA_SVG`, and disclosed `AI_GENERATED_IMAGINATION`.
2. **`4A-Image-Clean` Logo/Watermark Policy:** Hard-reject third-party stock/publisher watermarked images (never crop to hide copyrighted logos); run safe aspect-ratio margin trim ONLY on owned/open-licensed assets where permitted, re-verifying `>= 800px` digital / `>= 300 DPI` print post-crop.
3. **`5B-Preflight` (PyMuPDF / `pdffonts`):** Verify `100%` embedded fonts, `0` print rasters `< 300 DPI`, `0` blank/overflowed pages, `100%` clickable TOC/outline parity, `0` missing AI disclosure badges, `0` `STALE`/`PENDING_RE_SIGNOFF`/`phase-*` chapters, and SHA-256 manifest integrity.

### Step 3.3 - Workspace 6 (Release Room), Errata Patcher & Story Seed Export (`Kilo` + `Aniket`)
1. Build **Workspace 6 (Commercial Release & Export Room)** + **Live Split-Proof View** (editable `.twin.html` left + paginated PDF page right with red overflow/sub-9pt badges):
   - Side-by-side `book_digital.pdf` vs `book_print.pdf` preview, `5B-Preflight` Scorecard, SHA-256 manifest, and locked manual **Owner Sign-Off (`5C`)** writing immutable `owner_signed = true` (`v1.0`).
2. Implement **`P15` Post-Release Errata Patch Flow (`v1.0 -> v1.1`):** Scoped to `chapter_id + block_id` (respecting `human_locked`), re-runs local validation + `P11` consistency, increments edition version, and emits a structured changelog.
3. Expose **`GET /api/v2/books/{slug}/export-story-seed` ("Export Story Seed JSON"):** Clean read-only bundle of approved documentary beats, verified Step 2 claims, timelines, and 2-Layer SVG map specs for the future separate Cartoon/Video Studio Webapp.

### Step 3.4 - Multi-Subject Scale & Approved One-Go Drive Sync
1. Scale verified pipeline across `economy`, `polity`, `modern-history` (cleanly regenerating the `27/28` quarantined `phase-*` legacy chapters), `current_affairs`, `geography`, and `science` with `P11` cross-subject consistency and Researcher 2 post-build spot audits.
2. Execute the Owner-approved **One-Go Drive Sync** (pre-flight `0` bad dashes + `0` secrets + `MANIFEST_SHA256.json` -> browsable `mppsc/specs/003-unified-fast-architecture-and-audit/` folder + single `spec003_bundle_YYYY-MM-DD.zip` snapshot in `mppsc/releases/`, keeping live Git worktrees and SQLite strictly outside Drive sync).

---

## Phase 3 Exit Gate (Commercial Release Sign-Off)
- Playwright E2E full Step 0 -> Step 5 click-through + Security/XSS/Tamper + Print Integrity suites = `100%` PASS.
- `5B-Preflight` passes cleanly on both `book_digital.pdf` and `book_print.pdf`.
- Owner manually reviews and clicks **Sign-Off (`5C`)** (`owner_signed = true` recorded in `signoff_ledger`).
