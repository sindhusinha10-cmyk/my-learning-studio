# Architecture & Implementation Plan: Universal Book Pipeline

- **Feature ID:** `001-universal-book-pipeline`
- **Date:** 2026-12-11
- **Methodology:** Spec-Kit + GSD (Get Stuff Done) Wave Execution

## 1. End-to-End Architecture

The pipeline executes locally across five stages (Step 0 through Step 4, holding at Step 1 and Step 5 Owner gates) with strict separation between automated preparation and human Owner approval:

```mermaid
flowchart LR
    S0["Step 0: Incremental Amend (book_index_loader)"] --> S1["Step 1: TOC, Skeleton, Coverage & Gap Notice"]
    S1 --> G1["Owner Gate 1: PENDING_M4_REVIEW (is_accepted_toc: false)"]
    S1 --> GN["gap_notification.json + Copy-Paste AI Prompt"]
    G1 -.-> S2["Step 2: Evidence & Claims (HELD until Owner Accept)"]
    S2 -.-> S3["Step 3: 2-Pass Writer, 4-Tier Visuals & 8-Dim Depth"]
    S3 --> S4["Step 4: Advisory Critic & Visual Curation"]
    S4 --> G5["Owner Gate 5: Final Sign-Off (PENDING)"]
```

### Module Responsibilities

| Stage | Module Path | Primary Entry Points | Runtime Artifacts |
| :--- | :--- | :--- | :--- |
| Step 0 | `paper new nov/step0/book_index_loader.py` | `amend_subject_books`, `_ensure_pages_json`, `load_book_md_index` | `runtime/step0/book_md_index.json`, `work/subjects/<subj>/books/<id>/pages.json` |
| Step 0/1 CLI | `tools/amend_step0_and_step1.py` | `amend_step0_and_step1`, `main` | `runtime/step1/<subj>/{toc,skeleton,story,coverage,gap_notification,latest_step1_validation}.json` |
| Step 1 Gaps | `paper new nov/step1/gap_notifications.py` | `build_gap_notification`, `_detect_domain_context` | `runtime/step1/<subj>/gap_notification.json` |
| Step 1 API | `paper new nov/step0/server.py` | `POST /api/step0/amend-subject`, `GET /api/step1/gap-notification` | JSON HTTP responses + event log |
| Step 3 | `paper new nov/step3/writer.py` | `plan_visual_showcases`, `_render_visual_showcase`, `assess_comprehensive_depth`, `_chapter_html` | `runtime/step3/chapters/*.html`, `checker_results.json` |
| Step 4 Critic | `paper new nov/step4/step_critic.py` | `criticize` | Advisory critique dict (`step4.step_critic.v1`) |
| Step 4 Visuals | `paper new nov/step4/visual_options.py` | `select_visual_options`, `get_visual_candidates`, `load_decisions` | `runtime/step4/visual_candidates.json`, `runtime/step4/visual_decisions.json`, `runtime/step4/visuals/*.svg` |

## 2. Data Contracts

### 2.1 Step 0 Book Index (`step0.book_md_index.v1`)

- Key fields per book entry: `book_id`, `title`, `subject`, `relative_path`, `status`, `md_ready`, `md_path`, `md_sha256`, `pages_done`, `total_pages`.
- Change detection key: `(md_sha256, pages_done, md_path)`.
- Return contract of `amend_subject_books`: `{ok, subject, discovered, added, updated, unchanged, changed_book_ids, pages_repaired, total_index_books, entries}`.

### 2.2 Step 1 Gap Notification (`step1.gap_notification.v1`)

- Fields: `schema`, `subject`, `subject_label`, `domain_type` (`exam_psc` | `technical` | `general`), `generated_at`, `has_gaps`, `blocking` (always `false`), `summary_counts`, `missing_topics` (`[{topic, gap_units, partial_units}]`), `headline`, `user_message`, `assisted_research_prompt`.

### 2.3 Step 1 Skeleton & Owner Gate Contract (`skeleton.json`)

Every automated rebuild enforces:
- `is_accepted_toc`: `false`
- `acceptance_status`: `"PENDING_M4_REVIEW"`
- `step2_status`: `"HELD"`
- `step3_status`: `"HELD_STEP3"`
- `holds`: `["HELD_STEP2", "HELD_STEP3"]`

### 2.4 Step 3 `visual_showcase` Block Contract

- Input section dict: `type: "visual_showcase"`, `tier` in `("data_bound_map", "interactive_spec", "bespoke_svg", "raster_6part_brief")`, `title`, optional `svg_content` / `milestones` / `interactive_spec` / 6-part brief fields, `story`, `text_twin`.
- Output HTML structure:
  - `<figure class="visual-showcase visual-tier-<tier> svg-story-pair" data-visual-tier="<tier>">`
  - `<div class="svg-story-visual"><svg ...><title>...</title><desc>...</desc>...</svg></div>`
  - `<div class="sr-only" role="note" aria-label="Accessible text twin">...</div>`
  - Optional non-executable `<script type="application/json" class="visual-interactive-spec">` (for `interactive_spec` only) or `<dl class="image-blueprint-parts">` (for `raster_6part_brief` only)
  - `<figcaption class="svg-story">...</figcaption>`

### 2.5 Step 4 Critic & Curation Contracts

- `step_critic.criticize` returns `{schema_version: "step4.step_critic.v1", subject, step, score, deterministic_passed, rubric_total, issues, generated_at, note}`.
- `visual_options.select_visual_options` returns `{topic_id, mode, selected_ids, selected_options, comment, candidate_count, decided_at, ...extra_fields}` where `mode` is one of `pick`, `keep`, `revise`, `approve_ai_proposal`, `edit_spec`, `reideate`.

## 3. Atomic File-Write Safety

All persistent JSON mutations follow the write-temp-then-replace pattern so crash or interruption never leaves truncated JSON on disk:

1. `book_index_loader._atomic_write_json` and `amend_step0_and_step1._atomic_write_json`:
   - Create `tempfile.NamedTemporaryFile('w', encoding='utf-8', dir=str(path.parent), prefix=path.name + '.', suffix='.tmp', delete=False)`.
   - Write formatted UTF-8 JSON with trailing newline, close handle, then `os.replace(tmp_name, path)`.
   - On any `BaseException`, unlink the temp file before re-raising.
2. `story_coverage._atomic_json`: writes `story.json`, `coverage.json`, and `gap_notification.json` atomically.
3. `visual_options._save_candidates` and `select_visual_options`: write to `.json.tmp` sibling and atomically swap with `Path.replace()`.

## 4. Owner Gate Preservation Rules

- **Step 1 Gate:** `amend_step0_and_step1.py` explicitly resets `is_accepted_toc = False`, `acceptance_status = 'PENDING_M4_REVIEW'`, `step2_status = 'HELD'`, `step3_status = 'HELD_STEP3'`, and `holds = ['HELD_STEP2', 'HELD_STEP3']` before writing `skeleton.json`.
- **Gap Prompt Gate Reminder:** `gap_notifications.py` embeds an explicit instruction in `assisted_research_prompt` to leave final TOC acceptance for manual Owner review.
- **Step 4 Non-Gating Guarantee:** `step_critic.py` and `visual_options.py` never mutate Step 1 acceptance state or Step 5 sign-off state (`PENDING`).

## 5. GSD Wave Breakdown

- **Wave 0 (Foundation & Incremental Step 0/1):** SHA-256 subject amend, `pages.json` repair, TOC merge preserving unchanged books, Owner gate hold enforcement, and `POST /api/step0/amend-subject`.
- **Wave 1 (Universal Gap Notifications):** Domain-aware (`exam_psc`, `technical`, `general`) non-blocking gap notifications, copy-paste AI research prompts, `story_coverage.py` atomic persistence, and `GET /api/step1/gap-notification`.
- **Wave 2 (Step 3 Visuals & Depth):** 2-pass `plan_visual_showcases`, 4-tier `_render_visual_showcase` with SVG sanitization + `.sr-only` + `<figcaption class="svg-story">` + `@media print`, and 8-dimension `assess_comprehensive_depth`.
- **Wave 3 (Step 4 Critic & Visual Curation):** Advisory `step_critic` with spatial/chronological/depth rubrics and 6-mode `visual_options.select_visual_options`.
- **Wave 4 (Track A Spec-Kit + Local E2E Verification):** Spec-Kit docs (`spec.md`, `plan.md`, `tasks.md`), stdlib-only local E2E integration test suite (`test_e2e_step0_to_step4_local.py`), and `tools/nodash.py` verification.
- **Wave 5 (Owner Review & Sign-Off):** Manual Owner TOC review (`Step 1 accept_toc`) and final Step 5 sign-off (`PENDING`), strictly outside automated execution.
