# Master Webapp Quality & Scaling Plan

**Date:** 2026-12-11
**Owner / Author:** Aniket (Architecture & Engineering Spec)
**Scope:** MPPSC Hybrid Pipeline (`paper new nov/`), Port `8089` Webapp, Multi-Subject Scaling, and Drive-to-GitHub Sync Safety
**Core Invariants:**
- Monotonic forward-only pipeline state (`work/subjects/<subject>/pipeline-state.json`).
- Manual Owner Gates (`Step 1 accept_toc` and `Step 5 sign-off`) are never auto-approved.
- Zero `U+2013` (en-dash) and zero `U+2014` (em-dash) across all code, docs, prompts, and rendered chapters.

---

## 1. Freedom in Form, Rigor in Outcomes (Step 0 to Step 5 Quality Matrix)

In alignment with the Unbounded AI Visual & Storytelling Autonomy Principle, the pipeline does **not** lock Step 3 or Step 4 into a closed list of rigid templates. Authors and agents retain full creative freedom in narrative framing, analogies, visual metaphors, and pedagogical pacing. In exchange, every stage enforces strict, objective **Technical** (deterministic, automated) and **Non-Technical** (pedagogical, factual, learner-transfer) outcome gates.

| Step | Stage Purpose | Technical Quality Checks (Deterministic / Automated) | Non-Technical Quality Checks (Pedagogical & Editorial Rigor) | Gate / Owner Control |
| :--- | :--- | :--- | :--- | :--- |
| **Step 0** | Ingestion, PDF/MD Indexing, Current Affairs Overlay | Valid `book_md_index.json` + `current_index.json`; exact `source_sha256` per book; non-empty `pages.json`; `<!-- page: N -->` marker integrity; zero `U+2013`/`U+2014` dashes. | Source authority check (official gov/RBI/MP Economic Survey/NCERT/standard texts); coverage balance across static vs. MP-specific units. | Automated pre-flight; alerts on missing/corrupt sources. |
| **Step 1** | Canonical TOC Matching, Gap Research, Delta Detection | `--mode delta` hash comparison emitting `dirty_units.json`; 100% syllabus unit mapping or explicit `GAP` tagging; `POST /api/step1/independent-research` provenance URLs verified. | Syllabus completeness review; elimination of redundant sub-topics; pedagogical sequencing of foundational vs. MP-specific chapters. | **Manual Owner Gate:** `accept_toc` (freezes TOC; never auto-accepted). |
| **Step 2** | Incremental Evidence Synthesis & Conflict Resolution | Subject-scoped `runtime/step2/<subject>/`; deterministic merge of static book chunks + `current_index.json` overlay; schema-valid citations with page/source anchors. | **Cross-Source Contradiction Guard:** Explicitly surfaces conflicting stats/dates across older static books vs. newer Current Affairs / Economic Surveys, requiring a resolved canonical figure with effective date rather than silent blending. | Advisory conflict ledger; unresolved high-severity conflicts flag chapter for review. |
| **Step 3** | Storytelling Chapter Generation & Visual Opportunity Discovery | Subject-scoped `runtime/step3/<subject>/chapters/`; per-chapter `evidence_sha256` and `current_sha256` tracking; `8/8` Comprehensive Depth coverage check; verified geo-asset binding via `runtime/assets/geo/catalog.json` (`status == "verified"` only); zero forbidden dashes. | **Storytelling/Voice Judge:** Rubric-scored audit of narrative flow, active teaching voice, conceptual clarity, and exam-ready synthesis (zero robotic boilerplate).<br>**Blind Learner-Transfer Test:** Independent evaluator attempts MPPSC Prelims + Mains prompts using *only* the generated chapter to verify concepts transfer without outside lookup. | Non-destructive refresh: UI displays `Update Available` badge without overwriting approved chapters. |
| **Step 4** | Visual Curation, SVG/HTML Rendering & Print Assembly | Subject-scoped `runtime/step4/<subject>/book.html`; valid XML/SVG parse; `.twin.html` accessibility companion (`.sr-only` + `<figcaption class="svg-story">`); `POST /api/step4/select-visuals` state persistence (`pick`, `keep`, `revise`, `approve_ai_proposal`, `edit_spec`, `reideate`). | **Visual-to-Fact & Print Audit:** Verifies every label, boundary, year, and metric inside an SVG/chart matches the chapter prose 1-to-1 (e.g., all 9 MP district milestones 1956->2023), plus print/PDF pagination, margin, and grayscale legibility checks. | Advisory critic (`CRIT-VISUAL-SPATIAL`, `CRIT-VISUAL-CHRONO`); human visual curation. |
| **Step 5** | Final Release Certification & Per-Chapter Sign-Off | Subject-scoped `owner_signoff.<subject>.json`; monotonic forward-only transitions (untouched chapters remain `SIGNED`; regenerated chapters enter `PENDING_RE_SIGNOFF`). | **Independent Step 5 Owner Scorecard:** Separate from Step 3/4 generation prompts; scores Factual Accuracy, MPPSC Exam Relevance, Narrative Engagement, Visual Clarity, and Current Affairs Freshness before final approval. | **Manual Owner Gate:** Per-chapter `sign-off` (`PENDING` until explicit Owner action). |

---

## 2. Subject Isolation & Cross-Subject Current Affairs Architecture

To scale cleanly across 5+ subjects without cross-contamination, file overwrites, or accidental regressions, all runtime artifacts and sign-off ledgers must be strictly namespaced by `<subject>`.

### 2.1 Subject-Scoped Runtime Directory Contract
- **Step 2 Evidence:** `paper new nov/runtime/step2/<subject>/` (evidence packs, contradiction logs, merged overlays)
- **Step 3 Chapters:** `paper new nov/runtime/step3/<subject>/chapters/` (chapter drafts, `evidence_sha256` / `current_sha256` manifests, quality scores)
- **Step 4 Book & Visuals:** `paper new nov/runtime/step4/<subject>/` (`book.html`, curated visual selections, print audit logs)
- **Step 5 Sign-Off Ledger:** `paper new nov/runtime/step5/owner_signoff.<subject>.json` (per-chapter status: `PENDING`, `SIGNED`, `PENDING_RE_SIGNOFF`, with `chapter_sha256` and timestamp)
- **Shared Verified Assets:** `paper new nov/runtime/assets/geo/catalog.json` (read-only registry shared across subjects; filtered by each asset's `subjects` array)

### 2.2 Bridging Subject-Specific and Global Current Affairs (`linked_subjects`)
Current affairs originate in two places:
1. **Subject-Native Current Affairs:** `work/subjects/<subject>/current/` (e.g., `work/subjects/economy/current/ca_01..ca_25`, indexed in `work/subjects/<subject>/current_index.json`).
2. **Global Cross-Subject Current Affairs:** `work/subjects/current_affairs/current/*` (e.g., `ca_04_mp_governance_districts_river_interlinking_science`), where each item declares a `linked_subjects` array in its metadata/frontmatter (e.g., `["polity", "geography", "economy", "science"]`).

**Resolution Rule (Step 0 & Step 2):**
- When building the Step 2 evidence overlay for `<subject>`, the indexer computes a deterministic union of:
  1. All entries in `work/subjects/<subject>/current_index.json`, plus
  2. All entries in `work/subjects/current_affairs/current_index.json` where `<subject>` is in `entry.linked_subjects`.
- Deduplication keys on canonical topic/slug ID, with subject-native entries taking precedence on overlapping slugs while preserving `source_origin` (`subject_local` vs. `global_ca_bridge`) for citation transparency and `current_sha256` invalidation.

---

## 3. Modularizing `server.py` (5,579 Lines -> Thin Port `8089` Dispatcher)

`paper new nov/step0/server.py` has grown to `5,579` lines (`~5,578` LOC), creating high merge-collision risk whenever parallel agents touch different pipeline stages (e.g., Step 1 research vs. Step 4 visual curation).

### 3.1 Target Module Split
Keep `paper new nov/step0/server.py` as a **thin HTTP dispatcher (`< 350` lines)** bound to Port `8089`, delegating route families to dedicated modules under `paper new nov/step0/routes/`:

| Module | Owned Route Prefixes & Responsibilities |
| :--- | :--- |
| `step0/server.py` | HTTPServer / ThreadingHTTPServer lifecycle on Port `8089`, CORS/JSON response helpers, static `frontend/dist` serving, route table mounting, and `GET /api/system/frontend-freshness`. |
| `step0/routes/routes_common.py` | Shared request parsing, subject validation, `pipeline_state.py` facade, `/api/subjects`, `/api/pipeline/state`, `/api/pipeline/gates`, `/api/pipeline/reports`, `/api/state`, `POST /api/subjects/onboard`. |
| `step0/routes/routes_step0.py` | `/api/step0/*`, `/api/catalog`, `/api/tools`, `/api/converter/status`, `/api/book-pdf`, `/api/artifact`, `/api/existing-md`, `/api/step0/current-index`. |
| `step0/routes/routes_step1.py` | `/api/step1/*` (TOC state, consolidated TOC, `dirty-units`, `acceptance-status`, `prepared-toc`, `independent-research` / `research`, manual `accept_toc` gate). |
| `step0/routes/routes_step2.py` | `/api/step2/*` (evidence state, proposals, conflicts, omissions, incremental dirty-unit refresh, global CA bridge inspection). |
| `step0/routes/routes_step3.py` | `/api/step3/*` (chapter generation, quality/rubric reports, `Update Available` diff inspection, geo catalog lookup). |
| `step0/routes/routes_step4.py` | `/api/step4/*` (visual options, `POST /api/step4/select-visuals` with `proposal_id` / `edited_spec` / `reideate_prompt` / `tier`, SVG/HTML preview, print audit). |
| `step0/routes/routes_step5.py` | `/api/step5/*` (`owner_signoff.<subject>.json` reads, Owner Scorecard submission, manual per-chapter sign-off transitions). |

### 3.2 Zero-Regression Migration Protocol
1. Extract shared helpers (`send_json`, `read_json_body`, path resolvers) into `routes_common.py` first without changing any endpoint URL, HTTP method, or JSON response shape.
2. Migrate one step module per PR (`routes_step5` -> `routes_step4` -> ... -> `routes_step0`), running `py_compile` and an automated route-parity smoke test against Port `8089` after each extraction.
3. Enforce single-file ownership during parallel agent sprints: an agent working on Step 4 touches only `routes_step4.py`, eliminating `server.py` merge conflicts.

---

## 4. Drive-to-GitHub Sync Safety & Stale Frontend Guard

### 4.1 Duplicate-Filename Pre-Sync Check (`scan_duplicate_filenames`)
Google Drive permits multiple files with identical names in the same folder (or browser-renamed copies like `server (1).py`, `ARCHITECTURE-LOG (1).md`), which silently overwrite or corrupt local git trees during sync.

- **Pre-Sync Gate (`tools/sync_safety.py` -> `scan_duplicate_filenames(drive_tree)`):**
  1. Scans every Drive folder in scope before downloading or committing to GitHub.
  2. Flags two classes of collisions:
     - **Exact-Name Duplicates:** Two or more active Drive file IDs sharing the same `(parent_id, name)`.
     - **Suffix Collisions:** Active files matching `r"^(?P<base>.+?)\s+\(\d+\)(?P<ext>\.[^.]+)?$"` alongside a canonical `<base><ext>` sibling.
  3. **Action:** Hard-blocks automated sync (exit code `2`) and emits a machine-readable collision report listing file IDs, `modifiedTime`, and MD5 checksums. Superseded duplicates must be moved to `mppsc/_gemini_backup/can be delete/` before sync resumes.

### 4.2 Stale Frontend Guard (`GET /api/system/frontend-freshness`)
When backend routes evolve or `frontend/src/` is edited without running `npm run build`, Port `8089` serves a stale `frontend/dist/` bundle, causing silent UI/API mismatches.

- **Endpoint Contract:** `GET /api/system/frontend-freshness`
  - Computes `src_latest_mtime` (newest mtime across `frontend/src/**` and `frontend/package.json`) and `dist_latest_mtime` (mtime of `frontend/dist/index.html` and manifest).
  - Returns:
    ```json
    {
      "status": "fresh",
      "is_stale": false,
      "src_latest_mtime": "2026-12-11T14:20:00Z",
      "dist_latest_mtime": "2026-12-11T14:22:10Z",
      "stale_files": [],
      "rebuild_command": "cd 'paper new nov/frontend' && npm run build"
    }
    ```
  - When `is_stale: true`, the webapp top bar displays a non-blocking amber warning banner with the stale file count and rebuild command so testers never debug against outdated UI bundles.

---

## 5. One-Click Subject Onboarding (`POST /api/subjects/onboard`)

Scaling from `economy` and `polity` to **Geography (36 books)**, **Science (3 books)**, and future MPPSC subjects must be a single idempotent API call rather than manual folder scaffolding.

### 5.1 Endpoint Contract
- **Route:** `POST /api/subjects/onboard`
- **Request Payload:**
  ```json
  {
    "subject_id": "geography",
    "display_name": "Geography (India, World & MP)",
    "expected_book_count": 36,
    "geo_asset_ids": ["mp_55_districts", "india_river_basins", "mp_physiographic_divisions"],
    "link_global_current_affairs": true
  }
  ```
- **Idempotent Scaffolding Actions:**
  1. Validates `subject_id` (lowercase slug `^[a-z0-9_-]+$`).
  2. Creates workspace directories if absent:
     - `work/subjects/<subject_id>/books/`
     - `work/subjects/<subject_id>/current/`
     - `paper new nov/runtime/step2/<subject_id>/`
     - `paper new nov/runtime/step3/<subject_id>/chapters/`
     - `paper new nov/runtime/step4/<subject_id>/`
  3. Initializes `work/subjects/<subject_id>/pipeline-state.json` (monotonic forward-only, `step1_accept_toc: PENDING`, `step5_signoff: PENDING`), empty `current_index.json`, and `paper new nov/runtime/step5/owner_signoff.<subject_id>.json`.
  4. Creates stub `paper new nov/step1/canonical_topics.<subject_id>.json` if not already present (never overwrites an existing canonical syllabus file).
  5. Registers `<subject_id>` in the subject registry so `GET /api/subjects` immediately exposes it in the Step 0-5 UI selector.

### 5.2 Target Scaling Wave
| Subject | Initial Book Corpus | Key Geo Assets (`catalog.json`) | Onboarding Readiness |
| :--- | :--- | :--- | :--- |
| **Geography** | 36 books | `mp_55_districts` (verified), `india_river_basins` (planned), `mp_physiographic_divisions` (planned), `world_trade_chokepoints` (planned) | Ready for `POST /api/subjects/onboard` + batched Step 0 indexing (chunked worker pool for 36-book scale). |
| **Science** | 3 books | `india_river_basins` (planned, env/hydro links) | Ready for immediate single-pass onboarding and global CA science bridge. |
| **Future Subjects** (History, Ethics, MP GK) | Variable | `india_states_1947_2026` (planned), `mp_55_districts` (verified) | Plug-and-play via `POST /api/subjects/onboard` with zero `server.py` edits required. |
