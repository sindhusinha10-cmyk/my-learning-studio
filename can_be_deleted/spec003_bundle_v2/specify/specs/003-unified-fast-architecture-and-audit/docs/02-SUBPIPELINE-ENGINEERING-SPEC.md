# 02. Sub-Pipeline Engineering Specification (Steps 0 to 5)

**Date:** 2026-12-11
**Scope:** Detailed internal sub-steps, inputs, outputs, linking rules, and failure handling for every step of the Universal Book Factory (`exam_psc`, `technical`, `general`).

## 1. Cross-Pipeline Invariants

1. **Per-Subject Disk Isolation:** Every generated artifact lives strictly under `work/subjects/<slug>/{books,step1,step2,step3,step4,step5,reports}/`. Zero global shared output folders (`runtime/step2/subject/our_data.json`, `runtime/step3/chapters/`, `runtime/step4/book.html`).
2. **`linked_subjects` Fan-Out & Stale Cascade:** Whenever a book with `linked_subjects` (for example `ca_04` linked to `[polity, economy, geography]`) is added, edited, or deleted:
   - Update `books` and `material_links` in `db_store.py`.
   - Call `db_store.mark_downstream_stale(linked_subjects, from_step='step2', reason=...)` so affected subjects show a clear `STALE` badge on Steps 2 to 5 and only regenerate dirty chapters (`compute_dirty_units`).
3. **Domain-Agnostic Profiles (`domain_type`):** Remove hardcoded `mppsc`/`upsc` strings from `server.py`, `service.py`, `writer.py`, `quality_evaluator.py`, and JSX views. Load prompt rules, exam companion boxes, and coverage thresholds from `domain_type`:
   - `exam_psc`: Exam companion boxes, PYQ links, `>= 90%` syllabus coverage bar.
   - `technical`: Code/architecture verification boxes, concept dependency checks, API/version accuracy.
   - `general`: Narrative coherence, fact citations, balanced coverage without exam boxes.

## 2. Step 0 Sub-Pipeline: Unified Source Intake & Linking

Sub-steps: `0A_scan` -> `0B_extract_or_verify` -> `0C_index_and_hash` -> `0D_material_link` -> `0E_quarantine_check` -> `0F_record_reports`

- **`0A_scan`:** Discover both raw `.pdf` files (`pending_pdfs`) and sourced `.md` books under `work/subjects/<slug>/books/` and linked `current_affairs/current/`.
- **`0B_extract_or_verify`:** Run `worker.py` on unconverted PDFs when requested; for `.md` books, verify non-empty `pages.json`, `step0_meta.json`, and `tools/nodash.py` (`0` bad dashes).
- **`0C_index_and_hash`:** Compute SHA-256, store repo-relative POSIX `md_path` in `db_store.books`, diff `(sha256, pages_count, md_path, title, linked_subjects)`, and prune deleted `work_subjects` ghost entries without touching off-host PDF records.
- **`0D_material_link`:** Auto-run `material_linker` to sync `material_links` across subjects.
- **`0E_quarantine_check`:** Classify unreadable, password-protected (`Vision_2021_Modern_History.pdf`), or misclassified books (Java book in `geography`) into explicit `SKIPPED_ENCRYPTED` or `QUARANTINED` status with a UI Retry/Replace/Exclude queue.
- **`0F_record_reports`:** Call `record_step_bundle(slug, 'step0', implementation, testing, validation)` while keeping `step0_accept = PENDING_M4_REVIEW`.

## 3. Step 1 Sub-Pipeline: TOC, Coverage & Closed-Loop Gap Research

Sub-steps: `1A_parse_toc` -> `1B_legibility_filter` -> `1C_skeleton_normalize` -> `1D_coverage_map` -> `1E_gap_research_loop` -> `1F_record_reports` -> `1G_owner_accept`

- **`1A_parse_toc` & `1B_legibility_filter`:** Extract headings from printed contents and `#`/`##` Markdown headers; drop body-prose noise (`promoted_body_headings == 0`).
- **`1C_skeleton_normalize`:** Build `skeleton.json` with verified `kind` on every node (`C1-06` = 100%) and repo-relative POSIX paths only.
- **`1D_coverage_map`:** Auto-hook `material_linker` books (including `ca_01..06`), compute syllabus coverage % (`>= 90%` bar for `exam_psc`), and generate non-blocking `gap_notification` prompt.
- **`1E_gap_research_loop` (Closed-Loop Sub-Pipeline):** When Owner triggers `/api/step1/independent-research`, save new sourced `.md` + `pages.json` + `step0_meta.json`, auto-register into Step 0 (`0C`), and trigger incremental delta rebuild of `1A..1D`.
- **`1F_record_reports` & `1G_owner_accept`:** Persist all 3 Step 1 reports; render **Pre-Accept TOC Diff Preview** (added/removed/moved nodes vs prior TOC); Owner explicitly approves via canonical `POST /api/step1/accept` to freeze `toc_sha256`.

## 4. Step 2 Sub-Pipeline: Front-Matter Filter & Resumable Claim Placement

Sub-steps: `2A_frozen_toc_gate` -> `2B_extract_claims` -> `2C_front_matter_filter` -> `2D_place_claims` -> `2E_orphan_triage` -> `2F_ca_node_binding` -> `2G_record_reports`

- **`2A_frozen_toc_gate`:** Enforce `owner_gates(step1_accept_toc) == ACCEPTED`; otherwise return HTTP `400 STEP1_NOT_ACCEPTED`.
- **`2C_front_matter_filter` (Fixes `economy` `83.0% -> >= 90%`):** Exclude title pages, copyright notices, prefaces, acknowledgments, printed TOC pages, and back-of-book indexes before denominator scoring so non-content boilerplate never drags placement below 90%.
- **`2D_place_claims`:** Unify `ai-place`, `apply-ai`, `conflicts`, and `merge` into one resumable state machine writing exclusively to `work/subjects/<slug>/step2/our_data.json`, skipping unchanged chapters via `compute_dirty_units()`.
- **`2E_orphan_triage`:** Persist unplaced claims to `orphans.json` so the UI lets the Owner inspect, manually assign to a TOC node, or dismiss as boilerplate.
- **`2F_ca_node_binding`:** Attach linked Current Affairs sections (`ca_01..06`) directly to matching target TOC node IDs so Step 3 receives them automatically.

## 5. Step 3 Sub-Pipeline: Checkpointed Teaching Writer & Critique-Revise Loop

Sub-steps: `3A_context_packet` -> `3B_pass1_write` -> `3C_ca_absorption` -> `3D_grounding_nodash` -> `3E_pass2_visual_plan` -> `3F_critique_revise_loop` -> `3G_record_reports`

- **Remove Hardcoded `include_ai=False`:** Unify `/api/step3/teach` and `/api/step3/generate` per `<slug>`, storing outputs strictly in `work/subjects/<slug>/step3/chapters/`.
- **Per-Chapter Checkpoint & Resume:** Track each chapter's status (`PENDING`, `WRITTEN`, `CHECKED`, `FAILED`) in DB/manifest so a rate-limit failure at chapter 47 resumes cleanly at chapter 48 without rewriting chapters 1 to 47.
- **`3C_ca_absorption`:** Inject bound `linked_subjects` Current Affairs facts as dated update callout blocks with verified source citations.
- **`3F_critique_revise_loop`:** Run automated 12-checker + 8-dimension depth critic; if any chapter fails, trigger targeted revision with a strict cap (`max_iterations = 2`) before flagging for Owner review via `POST /api/step3/ai-action`.

## 6. Step 4 Sub-Pipeline: Asset Completeness Gate & Targeted Repair

Sub-steps: `4A_visual_curation` -> `4B_asset_completeness_gate` -> `4C_quality_evaluator` -> `4D_targeted_repair` -> `4E_print_preflight_pdf` -> `4F_record_reports`

- **`4B_asset_completeness_gate`:** Before rendering `book.html` or `book_proof.pdf`, verify every selected visual (`data_bound_map`, `interactive_spec`, `bespoke_svg`, `raster_6part_brief`) exists on disk, passes XML/SVG sanitization (zero `<script>`, zero `on*`, zero `javascript:`), has `.sr-only` twin and `<figcaption class="svg-story">`, and has zero broken `<img>` paths.
- **`4D_targeted_repair`:** Provide a 1-click "Repair Failed Chapters Only" sub-pipeline instead of regenerating the entire book.
- **`4E_print_preflight_pdf`:** Write exclusively to `work/subjects/<slug>/step4/book.html` and `book_proof.pdf` after checking `@media print` overflow rules.

## 7. Step 5 Sub-Pipeline: Full Provenance Hash Chain & Versioned Releases

Sub-steps: `5A_freshness_gate` -> `5B_provenance_manifest` -> `5C_owner_signoff` -> `5D_versioned_release_bundle` -> `5E_record_reports`

- **`5A_freshness_gate`:** Block release if any Step 0 to Step 4 verdict is `FAIL` or `STALE`, or if any chapter is in `PENDING_RE_SIGNOFF`.
- **`5B_provenance_manifest`:** Scoped per `<slug>`, recording the full SHA-256 chain: Step 0 book hashes -> Step 1 frozen `toc_sha256` -> Step 2 `our_data.json` hash -> Step 3 chapter hashes -> Step 4 `book.html` and `book_proof.pdf` hashes.
- **`5C_owner_signoff` & `5D_versioned_release_bundle`:** Strictly manual Owner sign-off (`PENDING` -> `SIGNED`), writing immutable versioned bundles (`work/subjects/<slug>/releases/v1.0/`, `v1.1/`) for future Current Affairs updates.
