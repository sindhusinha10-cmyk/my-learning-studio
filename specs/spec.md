# Feature Specification: Universal Book Pipeline (Step 0 to Step 4)

- **Feature ID:** `001-universal-book-pipeline`
- **Date:** 2026-12-11
- **Status:** Implemented (Local Verification Active; Owner Gates Preserved)
- **Scope:** Universal book ingestion, incremental subject amendment, non-blocking gap notifications with copy-paste AI research prompts, 2-pass creative visual representation planning, 8-dimension comprehensive depth auditing, and Step 4 advisory critique + visual curation.

## 1. Problem Statement & Universal Domain Support

The pipeline must produce structured, grounded, print-safe learning chapters from raw books and syllabi across **any** subject domain without hardcoding domain-specific assumptions:

1. **Technical subjects** (e.g., Python, distributed systems, networking, databases, cloud, DevOps, algorithms, AI/ML)
2. **Non-technical / general subjects** (e.g., world history, literature, philosophy, economics, social sciences)
3. **Competitive exam / PSC subjects** (e.g., MPPSC, UPSC, UPPSC, MPSC, state civil services with regional or statutory syllabi)

Adding or revising a single book in one subject must never force a full-corpus re-index or wipe existing TOC records for unchanged or off-host books. Missing books or partial syllabus coverage must never block progress.

## 2. Functional Requirements

### FR-1: Incremental Step 0 Subject Amend & Step 1 Rebuild

- **Modules & Endpoints:**
  - `paper new nov/step0/book_index_loader.py`: `amend_subject_books(subject, repo_root=None, nov_root=None, index_path=None)`
  - `tools/amend_step0_and_step1.py`: `amend_step0_and_step1(subject, repo_root=None, nov_root=None, index_path=None, run_step1=True, validate=True)`
  - `paper new nov/step0/server.py`: `POST /api/step0/amend-subject`
- **Behavior:**
  - Discover books exclusively under `work/subjects/<subject>/{books,current}/*/` where a non-empty `book.md` exists.
  - Automatically repair missing or empty `pages.json` via `_ensure_pages_json` by splitting `book.md` on `<!-- page: N -->` markers (falling back to a single page when markers are absent).
  - Diff each discovered book against `runtime/step0/book_md_index.json` using `(md_sha256, pages_done, md_path)`:
    - Unchanged books are skipped (`unchanged`), ensuring strict idempotency.
    - New books are appended (`added`).
    - Modified books replace only their own index entry (`updated`).
    - Books belonging to other subjects are preserved untouched.
  - During Step 1 rebuild (`run_step1=True`), extract TOC rows only for `added` and `updated` (or missing-from-TOC) books, merge them into `runtime/step1/<subject>/toc.json` while preserving unchanged/off-host books, deduplicate rows, rebuild `skeleton.json`, `story.json`, `coverage.json`, `coverage.md`, `gap_notification.json`, and optionally write `latest_step1_validation.json`.

### FR-2: Non-Blocking Missing-Content Notifications & Copy-Paste AI Research Prompts

- **Modules & Endpoints:**
  - `paper new nov/step1/gap_notifications.py`: `build_gap_notification(subject, coverage=None, generated_at=None)`
  - `paper new nov/step1/story_coverage.py`: persists `runtime/step1/<subject>/gap_notification.json` on every Step 1 coverage run
  - `paper new nov/step0/server.py`: `GET /api/step1/gap-notification?subject=<slug>` (serves persisted file or builds on the fly from `coverage.json`)
- **Behavior:**
  - Schema version: `step1.gap_notification.v1`.
  - Always non-blocking (`"blocking": false`).
  - Automatically classifies subject domain into `exam_psc`, `technical`, or `general` via `_detect_domain_context`.
  - Groups `GAP` and `PARTIAL` coverage rows by topic into `missing_topics` (`gap_units`, `partial_units`).
  - When `has_gaps` is `true`, generates:
    - A plain-language `headline` and `user_message` explaining what is missing and confirming the user may continue as-is or amend later.
    - A ready-to-copy `assisted_research_prompt` instructing an AI assistant to research authoritative sources, save structured Markdown under `work/subjects/<subject>/books/<book_id>/` with `book.md`, `pages.json`, and `step0_meta.json`, use plain ASCII hyphens (zero en/em dashes), run incremental Step 0/1 amend (`POST /api/step0/amend-subject` or `tools/amend_step0_and_step1.py --subject <subject>`), and leave final TOC acceptance for manual Owner review.
  - When `has_gaps` is `false`, returns an empty `assisted_research_prompt` and a confirmation message.

### FR-3: 2-Pass Creative Representation Planner & 4-Tier `visual_showcase`

- **Module:** `paper new nov/step3/writer.py`
- **Functions:** `plan_visual_showcases(chapter, include_ai=True, preferred_model=None)`, `_render_visual_showcase(item)`, `_chapter_html(chapter)`
- **Behavior:**
  - **Pass 1:** Synthesizes grounded teaching prose from `our_data.json` evidence.
  - **Pass 2:** Plans `visual_showcase` sections via `$0.00` free model router (`route_free_completion`) when `include_ai=True`, with deterministic fallback (`_deterministic_plan_visual_showcases`) for dense spatial or chronological content. Skips planning if a `visual_showcase` already exists in the chapter.
  - **4 Supported Tiers (`VISUAL_SHOWCASE_TIERS`):**
    1. `data_bound_map`: print-safe static SVG built from verified geo/lineage data or sanitized inline SVG.
    2. `interactive_spec`: static print-safe SVG paired with a non-executable `<script type="application/json" class="visual-interactive-spec">` data payload hidden in `@media print`.
    3. `bespoke_svg`: custom or fallback structured SVG diagram.
    4. `raster_6part_brief`: static SVG preview paired with a 6-part `<dl class="image-blueprint-parts">` brief (Placement Trigger, Narrative Gap Solved, Visual Composition, Declarative Caption, Companion SVG Pairing, Historical Accuracy Note).
  - **Mandatory Rendering Guarantees:**
    - Every `<svg>` is passed through `_sanitize_svg` (strips `<script>`, inline `on*` event handlers, `javascript:` URIs, and forbidden dashes) and `_ensure_svg_accessibility` (`<title>` and `<desc>`).
    - Every rendered showcase emits an accessible `.sr-only` text twin (`<div class="sr-only" role="note" aria-label="Accessible text twin">`).
    - Every rendered showcase emits a `<figcaption class="svg-story">` with a concise 2-3 sentence visual story.
    - Full chapter HTML includes `@media print` CSS (`break-inside: avoid`, hiding `.visual-interactive-spec`).

### FR-4: 8-Dimension Comprehensive Depth Framework

- **Module:** `paper new nov/step3/writer.py`
- **Constants & Function:** `COMPREHENSIVE_DEPTH_DIMENSIONS`, `assess_comprehensive_depth(chapter)`
- **8 Required Dimensions:**
  1. `facts_and_values`
  2. `context_and_backstory`
  3. `happening_and_mechanism`
  4. `decision_making_and_tradeoffs`
  5. `often_overlooked_and_undescribed_factors`
  6. `research_and_committee_conclusions`
  7. `multi_dimensional_impacts`
  8. `relation_with_core_concepts`
- **Behavior:** Deterministically audits chapter prose and sections against cue sets for all 8 dimensions, returning `total_dimensions` (8), `covered`, `missing`, and `coverage_pct`.

### FR-5: Step 4 Per-Step Advisory Critic

- **Module:** `paper new nov/step4/step_critic.py`
- **Function:** `criticize(subject, step_no, results)`
- **Behavior:**
  - Evaluates deterministic checks (`CRIT-TEMPLATE` for banned phase tokens, `CRIT-NOFAKE` for placeholder markers, `CRIT-SVG` for visual + accessible text twin pairing).
  - Evaluates advisory visual checks (`CRIT-VISUAL-SPATIAL`, `CRIT-VISUAL-CHRONO`) and advisory depth checks (`CRIT-DEPTH-DECISION`, `CRIT-DEPTH-IMPACTS`, `CRIT-DEPTH-CONCEPTS`).
  - Appends storytelling rubric advisories (`CRIT-STAKES`, `CRIT-FLOW`, `CRIT-FRAME`, `CRIT-DATE`, `CRIT-MP`).
  - Returns `schema_version: "step4.step_critic.v1"` with `score`, `deterministic_passed`, `rubric_total`, and `issues`.
  - Strictly advisory: never alters pipeline pass/fail verdicts and never approves Owner gates.

### FR-6: Step 4 Multi-Mode Visual Curation

- **Module:** `paper new nov/step4/visual_options.py`
- **Function:** `select_visual_options(topic_id, selected_ids, comment, mode="pick", proposal_id=None, edited_spec=None, reideate_prompt=None, tier=None)`
- **Supported Modes:**
  - `pick`: select a non-empty subset of existing candidate IDs.
  - `keep`: keep all candidate visuals for the topic.
  - `revise`: require a non-empty revision comment and send candidates back for revision.
  - `approve_ai_proposal`: approve an AI-proposed `visual_showcase` by `proposal_id` or `selected_ids` (staging `edited_spec` if newly attached).
  - `edit_spec`: validate tier against `VALID_VISUAL_TIERS`, strip forbidden dashes, merge or append custom spec, and record `status: "spec_edited"`.
  - `reideate`: require `reideate_prompt` or `comment`, materialize a fresh SVG candidate on disk, stage it in `visual_candidates.json`, and record `status: "reideation_staged"`.

## 3. Non-Functional Requirements

- **NFR-1 (Owner Gate Preservation):** Step 1 `skeleton.json` MUST always be written with `is_accepted_toc: false`, `acceptance_status: "PENDING_M4_REVIEW"`, `step2_status: "HELD"`, `step3_status: "HELD_STEP3"`, and `holds: ["HELD_STEP2", "HELD_STEP3"]`. Step 5 sign-off MUST remain `PENDING`. No script, endpoint, critic, or curation mode may auto-accept an Owner gate.
- **NFR-2 (Zero Forbidden Dashes):** Zero `U+2013` (en-dash) and zero `U+2014` (em-dash) characters in any source file, spec, prompt, JSON artifact, or rendered HTML/SVG. Verified via `python3 tools/nodash.py`.
- **NFR-3 (Atomic File-Write Safety):** All JSON state writes use a temporary file in the same directory followed by atomic `os.replace()` / `Path.replace()`, preventing partial or corrupted writes on interruption.
- **NFR-4 (Local-First Stdlib Determinism):** All Step 0, Step 1, Step 3 deterministic rendering/auditing, Step 4 critic/curation, and integration test routines run 100% locally using Python stdlib only, with zero paid API dependencies and no requirement for `pytest`.
- **NFR-5 (Accessibility & Print Readiness):** Every visual output pairs sanitized static SVG with `<title>`, `<desc>`, `.sr-only` text twin, `<figcaption class="svg-story">`, and `@media print` CSS.
