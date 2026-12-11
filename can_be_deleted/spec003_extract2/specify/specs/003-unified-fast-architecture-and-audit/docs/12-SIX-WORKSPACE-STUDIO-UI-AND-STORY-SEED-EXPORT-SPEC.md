# Spec-Kit 003 - Doc 12: Six-Workspace Studio UI, Keyboard Ergonomics & Story Seed Export Boundary

**Spec ID:** `003-unified-fast-architecture-and-audit`
**Status:** LOCAL SPECIFICATION - SPEC CREATION COMPLETE & FROZEN (Zero Drive Writes Until Owner Approval)
**Zero-Dash Rule:** 0 `U+2013` (en-dash), 0 `U+2014` (em-dash). Plain ASCII `-` only.

---

## 1. Clean Boundary With Future Cartoon / Video Studio Webapp

Keep the Book Studio Webapp strictly focused on commercial book publishing with **zero video-editing complexity**. Expose only two lightweight, read-only forward hooks:
1. **`GET /api/v2/books/{slug}/export-story-seed` (Step 5 "Export Story Seed JSON" Button):** Exports approved documentary beats (`scene_manifest.json`), verified Step 2 claims, timelines, and 2-Layer SVG map specs as a clean JSON bundle for the future separate Cartoon/Video Studio Webapp.
2. **Semantic Animatable SVG `<g>` Layers:** Deterministic `DATA_SVG` diagrams stamp semantic `data-step="1"`, `data-step="2"`, `data-step="3"` attributes on `<g>` groups (zero extra runtime cost today; makes every SVG animation-ready later).

---

## 2. Six-Workspace Studio Shell Architecture (`< 150 KB` Initial Bundle)

Replace giant 2,000-line views and 5 MB eager JSON loads with one lightweight persistent shell plus 6 lazy-loaded (`React.lazy`) workspaces backed by paginated APIs (`?parent_id=...`) and virtualized lists:

### 2.1 Persistent Top Shell
- **Book Switcher + Profile Badge:** Instant subject switch with `exam_psc` / `technical` / `general` / `current_affairs` badge.
- **Compact 7-Stop Stepper:** `0 Sources -> 1 Story & TOC -> 2 Claims -> 2.5 Pilot -> 3-4 Editorial & Visuals -> 5 Release`, with live status dots (`Done`, `Running`, `Needs Owner`, `Stale`).
- **Free-Model Router Health Pill:** Shows active model, remaining RPM/TPM quota, and provider cooldown state.
- **Global Quick-Jump (`Ctrl+K`):** Search and jump directly to any chapter, claim, map, glossary term, or quarantine ticket.
- **Collapsible `<LiveAgentDock />`:** Streams SSE `GET /api/v2/events/stream` for both `mode="book"` and `mode="webapp"` across **Kilo, Aniket, Qoder, Researcher 2**, and local workers, with live substep progress and a cooperative **Pause / Stop** button.

### 2.2 The Six Focused Workspaces
1. **Workspace 1 - Studio Home & Library:** Card grid of all books showing active step, staleness alerts, active agent locks, quarantine counts, and a **`+ New Book Wizard`** (`book_profile.yaml` setup).
2. **Workspace 2 - Sources & Quarantine Desk (Step 0):** Drag-and-drop PDF/MD ingestion, extraction quality scores (garble/OCR/table integrity), **Quarantine Inbox** (encrypted/misclassified files with 1-click `Replace`, `Skip`, or `Assign Ticket`), cross-subject linker, and single-book delta re-index.
3. **Workspace 3 - Story Arc & TOC Studio (Step 1):** Opens on **Storytelling Arc (`story.json`)** first (moving the raw 4,000-node `skeleton.json` tree to a lazy-loaded secondary tab), paired with the `1E` Gap-Closure Research Drawer, Pre-Accept TOC Diff View, and the locked manual **"Accept & Freeze TOC"** bar.
4. **Workspace 4 - Claims Triage & Pilot Lab (Steps 2 & 2.5):**
   - Step 2: Placement %, front-matter filter stats, **Orphan Cluster Triage** panel (bulk-assign or dismiss unplaced claims), and Current Affairs (`ca_01..06`) chapter bindings.
   - Step 2.5: **2-Chapter Split-Screen Pilot Lab** (rendered documentary chapter on the left; `ai_judge` flags + Style Pack controls on the right -> **"Lock Style Fingerprint"**).
5. **Workspace 5 - Exception-First Editorial & Visual Studio (Steps 3 & 4 Combined):**
   - **Left Rail:** Chapter list filterable by `Flagged for Owner`, `Stale`, `In Progress`, and `Approved`.
   - **Center Canvas:** Live rendered Documentary Story (`.twin.html`) with 1-click toggle to Relational SVG Exam Infographics (`.exam_companion.html`). Ungrounded sentences highlight in yellow (hover to see exact Step 0 source page); clicking any paragraph enables inline edit with automatic `human_locked: true`; hovering any section offers `Switch Style`, `Insert SVG Map`, or `Repair Block`.
   - **Right Inspector:** Visual slots with provenance pills (`REAL ARCHIVAL` / `DATA SVG` / `AI IMAGINATION - DISCLOSED`), inline 2-Layer SVG Map Label Editor, Attempt-vs-Attempt Diff Viewer, and `ai_judge` + `P11` consistency flags.
6. **Workspace 6 - Commercial Release & Export Room (Step 5):** Side-by-side `book_digital.pdf` vs. `book_print.pdf` preview, automated Commercial Preflight Scorecard (`100%` embedded fonts, `>= 300 DPI` print images, `0` NC-licensed photos, `0` stale/legacy `phase-*` chapters), SHA-256 manifest, Manual Owner Sign-Off, Errata Patcher (`v1.0 -> v1.1`), and **`Export Story Seed JSON`**.

---

## 3. Keyboard-First Review Ergonomics & Visual Diffs
- **Shortcuts:** `Ctrl+K` (global jump), `J` / `K` (next/prev flagged chapter), `A` (approve), `E` (inline edit + `human_locked`), `R` (send to 4D repair).
- **Visual Diff Mode Everywhere:** Side-by-side diffs for TOC revisions (`1G`), Step `4D` auto-repair attempts, and Human Edit vs. AI Suggestion.
