# Project Constitution: MPPSC/UPSC Learning Studio & Book Factory

**Repository / Branch:** `arena/deepai-master-factory`
**Runtime Root:** `paper new nov/` (HTTP API & Studio UI on Port `8089`)
**Status:** Active Governance Baseline (Ratified `2026-12-11`)
**Applies To:** All human contributors and AI agents (Aniket, Mak Neon, Claude, Kilo, Antigravity, Freebuff, Trae, and automated subagents)

## Purpose

This Constitution codifies the seven non-negotiable engineering and editorial laws governing the MPPSC/UPSC Learning Studio and Book Factory. Every specification, implementation plan, pull request, runtime artifact, and release batch must comply with these laws. No optimization, deadline, or automated workflow may waive them without an explicit Owner amendment recorded in `architecture/ARCHITECTURE-LOG.md`.

## The Seven Non-Negotiable Laws

### Law 1: Zero Forbidden Dashes (Typography Hygiene)
- **Rule:** ZERO `U+2013` (en-dash) and ZERO `U+2014` (em-dash) characters are permitted anywhere in the repository or release bundle: Python code, JavaScript/TypeScript/JSX, Markdown docs, Spec-Kit/GSD planning files, JSON configs, LLM prompts, SVG markup, or rendered HTML chapters.
- **Replacement:** Use standard ASCII hyphens (`-`), double hyphens only where syntactically required (CLI flags), colons (`:`), or parentheses.
- **Verification:** Every modified or newly created file must pass `tools/nodash.py` (or an equivalent Python codepoint scan checking `\u2013` and `\u2014`) with exit code `0` before commit or release.

### Law 2: Manual Owner Gates at Step 1 and Step 5
- **Rule:** Human Owner approval gates are strictly manual and monotonic forward-only.
  - **Step 1 (`accept_toc`):** Must remain `PENDING` (or `PENDING_M4_REVIEW`) until explicitly triggered by the Owner. No script, test fixture against live state, or AI agent may auto-accept a TOC.
  - **Step 5 (`sign-off`):** Per-chapter sign-off in `paper new nov/runtime/step5/owner_signoff.<subject>.json` must enforce `auto_signed: False` and remain `PENDING` (or `PENDING_RE_SIGNOFF` after a chapter refresh) until explicit Owner action.
- **Monotonicity:** Once a chapter is `SIGNED`, refreshing an unrelated unit or book must never revert untouched chapters to `PENDING` or put Step 3 globally into `HELD`. Only chapters whose `evidence_sha256` or `current_sha256` changed surface an `Update Available` badge and enter `PENDING_RE_SIGNOFF` upon explicit regeneration.

### Law 3: Outcome-Based, Non-Limiting AI Quality Evaluation (Freedom in Form, Rigor in Outcomes)
- **Rule:** The pipeline must NEVER lock Step 3 storytelling or Step 4 visual generation into rigid templates, fixed visual-type allowlists, or arbitrary word-count straitjackets. AI authors retain full creative autonomy in narrative framing, analogies, visual metaphors, and pedagogical pacing.
- **Outcome Enforcement:** Quality is enforced through objective, multi-layered outcome evaluation (`step4/quality_evaluator.py` and `POST /api/step4/quality-evaluate`) measuring:
  1. **Storytelling & Narrative Arc:** Active teaching voice, conceptual clarity, causal flow, and zero robotic boilerplate.
  2. **Blind Learner-Transfer:** Whether an independent evaluator can answer MPPSC Prelims and Mains questions using only the generated chapter without external lookup.
  3. **Groundedness & Cross-Source Contradiction Guard:** Every factual claim and statistic anchored to verified static books or Current Affairs with effective dates; conflicting figures surfaced explicitly rather than silently blended.
  4. **Visual-to-Fact & Monochrome Print Legibility Audit:** 1-to-1 alignment between visual labels/milestones and chapter prose, verified geo-asset lineage (`status == "verified"` in `runtime/assets/geo/catalog.json`), `@media print` safety, accessibility companions (`.sr-only` + `<figcaption class="svg-story">`), and grayscale legibility.
  5. **Step 5 Independent Owner Scorecard:** Separate evaluation rubric presented to the Owner before manual sign-off.
- **Advisory vs. Hard Gates:** Quality critics (`CRIT-VISUAL-SPATIAL`, `CRIT-VISUAL-CHRONO`, `CRIT-DEPTH-*`, and evaluator scorecards) surface transparent scores and actionable findings without auto-approving Owner gates or truncating creative output.

### Law 4: Full Per-Subject Namespace Isolation
- **Rule:** All pipeline runtime outputs and state ledgers must be strictly namespaced by `<subject_id>` (lowercase slug matching `^[a-z0-9_-]+$`) so scaling to Geography (36 books), Science (3 books), History, Polity, Economy, and future subjects never causes cross-subject overwrites or regressions.
- **Canonical Runtime Paths:**
  - Step 1: `paper new nov/runtime/step1/<subject_id>/`
  - Step 2: `paper new nov/runtime/step2/<subject_id>/`
  - Step 3: `paper new nov/runtime/step3/<subject_id>/chapters/`
  - Step 4: `paper new nov/runtime/step4/<subject_id>/` (including `book.html` and curated visual selections)
  - Step 5: `paper new nov/runtime/step5/owner_signoff.<subject_id>.json`
  - Pipeline State: `work/subjects/<subject_id>/pipeline-state.json`
- **Backward Compatibility:** Readers may fall back to legacy unscoped paths only when a subject-scoped path does not yet exist, and all new writes must target the subject-scoped path exclusively.

### Law 5: Modular Router Boundaries for `server.py` Growth
- **Rule:** `paper new nov/step0/server.py` (previously 5,579 lines) must evolve toward a thin Port `8089` HTTP dispatcher (`< 350` lines) delegating route families to isolated router modules under `paper new nov/step0/routes/` (`routes_common.py`, `routes_system.py`, `routes_step0.py` through `routes_step5.py`).
- **Protected Contracts:** Every refactor or route addition must preserve:
  - Default server binding on Port `8089`.
  - `POST /api/step1/independent-research` (and `/api/step1/research` alias).
  - Mak Neon's Step 4 visual curation contract on `POST /api/step4/select-visuals` (`proposal_id`, `edited_spec`, `reideate_prompt`, `tier` alongside `pick`, `keep`, `revise`, `approve_ai_proposal`, `edit_spec`, `reideate`).
  - Specific GET routes registered ahead of generic `/api/stepN/` prefix handlers.
- **Zero-Collision Lane Ownership:** Parallel agents work within assigned router/service modules rather than editing a monolithic `server.py` simultaneously.

### Law 6: Cross-Subject Current Affairs `linked_subjects` Bridging
- **Rule:** Current affairs indexing (`build_current_index()`) must deterministically bridge subject-native current affairs (`work/subjects/<subject_id>/current/`) with global cross-subject current affairs (`work/subjects/current_affairs/current/*`) whenever `<subject_id>` appears in an entry's `linked_subjects` array.
- **Precedence & Provenance:** Deduplication keys on canonical topic/slug ID. Subject-native entries take precedence on slug collisions while every entry retains `source_origin` (`subject_local` vs. `global_ca_bridge`) for citation transparency and deterministic `current_sha256` invalidation.

### Law 7: Backup-Before-Replace Release Discipline
- **Rule:** No production file in Google Drive or the repository may be blindly overwritten or duplicated during sync.
- **Pre-Sync Safety:** Before any Drive-to-GitHub sync or batch upload:
  1. Run duplicate-filename detection (`scan_duplicate_filenames`) to block exact-name duplicates and browser-suffixed copies (e.g., `server (1).py`).
  2. Move any superseded or duplicate Drive files to `mppsc/_gemini_backup/can be delete/` before uploading replacements.
  3. Stage all release artifacts locally inside the release bundle, execute full local verification (`py_compile`, unit/integration/E2E tests, frontend freshness check, zero-dash scan), and hold Google Drive upload until the Owner approves a single-batch release.

## Governance & Amendment Protocol

1. **Startup Read:** Every AI session must read the latest entries in `architecture/ARCHITECTURE-LOG.md` and `.planning/STATE.md` before modifying files.
2. **Append-Only Audit Trail:** Every substantive change must be appended to `architecture/ARCHITECTURE-LOG.md` with a UTC timestamp, author/lane tag, exact changed files, verification commands and results, and explicit confirmation that Owner gates remain untouched.
3. **Constitutional Amendments:** Only the project Owner may modify or waive any of the Seven Laws. Amendments require a dated entry in both this Constitution and `architecture/ARCHITECTURE-LOG.md`.
