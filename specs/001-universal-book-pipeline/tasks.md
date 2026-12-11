# GSD Task Checklist: Universal Book Pipeline

- **Feature ID:** `001-universal-book-pipeline`
- **Date:** 2026-12-11
- **Verification Basis:** Verified directly against source files on disk under `/working_dir/c_e7d198e167768622/staged`.

## Wave 0: Incremental Step 0 Amend & Step 1 Rebuild

- [x] Implement `_atomic_write_json` and `_ensure_pages_json` in `paper new nov/step0/book_index_loader.py`
- [x] Implement SHA-256 diff-based `amend_subject_books` in `paper new nov/step0/book_index_loader.py`
- [x] Implement incremental Step 0 + Step 1 orchestrator `amend_step0_and_step1` and `_merge_toc` in `tools/amend_step0_and_step1.py`
- [x] Enforce Owner gate preservation (`is_accepted_toc: false`, `acceptance_status: "PENDING_M4_REVIEW"`, `holds: ["HELD_STEP2", "HELD_STEP3"]`) in `tools/amend_step0_and_step1.py`
- [x] Wire `POST /api/step0/amend-subject` in `paper new nov/step0/server.py`

## Wave 1: Universal Non-Blocking Gap Notifications

- [x] Implement domain detection (`exam_psc`, `technical`, `general`) and `build_gap_notification` in `paper new nov/step1/gap_notifications.py`
- [x] Generate non-blocking (`blocking: false`) user messages and copy-paste `assisted_research_prompt` with zero forbidden dashes and manual Owner TOC review reminder
- [x] Persist `gap_notification.json` atomically in `paper new nov/step1/story_coverage.py`
- [x] Wire `GET /api/step1/gap-notification` (with on-the-fly fallback from `coverage.json`) in `paper new nov/step0/server.py`

## Wave 2: Step 3 Creative Representation Planner, 4-Tier Visual Showcase & 8-Dimension Depth

- [x] Implement `VISUAL_SHOWCASE_TIERS` (`data_bound_map`, `interactive_spec`, `bespoke_svg`, `raster_6part_brief`) and `_sanitize_svg` in `paper new nov/step3/writer.py`
- [x] Implement `_render_visual_showcase` with `@media print`-safe static SVG, `.sr-only` text twin, and `<figcaption class="svg-story">` in `paper new nov/step3/writer.py`
- [x] Implement 2-pass `plan_visual_showcases` with deterministic spatial/chronological fallback in `paper new nov/step3/writer.py`
- [x] Implement `COMPREHENSIVE_DEPTH_DIMENSIONS` (8 dimensions) and `assess_comprehensive_depth` in `paper new nov/step3/writer.py`

## Wave 3: Step 4 Advisory Critic & Multi-Mode Visual Curation

- [x] Implement advisory `criticize` with deterministic + spatial/chronological/depth rubrics in `paper new nov/step4/step_critic.py`
- [x] Implement `select_visual_options` supporting `pick`, `keep`, `revise`, `approve_ai_proposal`, `edit_spec`, and `reideate` with atomic persistence in `paper new nov/step4/visual_options.py`

## Wave 4: Track A Spec-Kit Governance & Local Integration Test Suite

- [x] Author `specs/001-universal-book-pipeline/spec.md`, `plan.md`, and `tasks.md`
- [x] Create stdlib-only local E2E integration test suite `paper new nov/testing/integration/test_e2e_step0_to_step4_local.py`
- [x] Verify all Track A tests pass locally with `python3 "paper new nov/testing/integration/test_e2e_step0_to_step4_local.py"`
- [x] Verify zero `U+2013` / `U+2014` dashes across all Track A files with `python3 tools/nodash.py`

## Wave 5: Remaining Manual & Downstream Items

- [ ] Owner manual review and explicit acceptance of Step 1 TOC gates (`is_accepted_toc` remains `false` / `PENDING_M4_REVIEW` until Owner acts)
- [ ] Owner manual Step 5 final sign-off (`PENDING` until Owner acts)
- [ ] Frontend browser UI verification of `/api/step0/amend-subject` and `/api/step1/gap-notification` copy-prompt controls
- [ ] Optional live `$0.00` free-model AI synthesis (`include_ai=True`) smoke test when outbound inference is enabled
- [ ] Optional archival / sync after explicit Owner approval
