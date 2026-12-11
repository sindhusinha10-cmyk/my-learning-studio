---
name: step2-to-step5-quality-and-storytelling
description: "Operational runbook for Steps 2 through 5 applying Freedom in Form, Rigor in Outcomes: subject-scoped Step 2 registers, Step 3 narrative chapters, Mak Neon Step 4 visual curation, 5-layer quality evaluation via POST /api/step4/quality-evaluate, and manual Step 5 Owner Scorecard sign-off."
---

# Steps 2-5: Evidence Registers, Storytelling, Visual Curation & Owner Scorecard

Use this skill to execute and audit Steps 2 through 5 on Port `8089` under the **Freedom in Form, Rigor in Outcomes** principle (Constitution Law 3).

## Non-Negotiable Invariants

- **Freedom in Form, Rigor in Outcomes:** Never restrict Step 3 storytelling or Step 4 visuals to rigid templates, fixed visual-type allowlists, or artificial word-count caps. Never inject mechanical template labels (`phase-trigger`, `phase-mech`, `phase-mechanism`, `phase-outcome`, `phase-trap`) or literal `(placeholder)` text into reader-facing HTML.
- **Manual Step 5 Owner Gate:** `owner_signoff.<subject>.json` and every Step 5 Owner Scorecard MUST enforce `auto_signed: False` and remain `PENDING` (or `PENDING_RE_SIGNOFF` after an explicit chapter refresh) until manual Owner sign-off.
- **Monotonic Chapter Preservation:** Refreshing one dirty unit or current affairs overlay must NEVER revert untouched `SIGNED` chapters to `PENDING` or put Step 3 globally into `HELD`. Changed chapters surface an `Update Available` badge based on `evidence_sha256` / `current_sha256`.
- **Mak Neon Step 4 Curation Contract:** Strictly preserve `approve_ai_proposal`, `edit_spec`, and `reideate` (alongside `pick`, `keep`, `revise`) and parameters `proposal_id`, `edited_spec`, `reideate_prompt`, and `tier` on `POST /api/step4/select-visuals`.
- **Zero Forbidden Dashes & Print Safety:** Zero `U+2013` / `U+2014` dashes anywhere; monochrome-safe print palette (`--print-palette-bg: #FAF8F5`, `--print-palette-text: #1E293B`); no `<script>`, `on*`, or `javascript:` inside chapter SVGs.

## Canonical Subject-Scoped Paths

- **Step 2 Register:** `paper new nov/runtime/step2/<subject>/our_data.json` (read fallback to legacy unscoped path only if scoped directory does not yet exist; all writes strictly scoped)
- **Step 3 Chapters:** `paper new nov/runtime/step3/<subject>/chapters/<chapter_id>.html` and separate `<chapter_id>.exam_companion.html` (never embed `.exam-companion-boundary` inline inside teaching chapter HTML)
- **Step 4 Book & Quality Reports:** `paper new nov/runtime/step4/<subject>/book.html` and `paper new nov/runtime/step4/<subject>/quality_scorecard.<chapter_id>.json`
- **Verified Geo Assets:** `paper new nov/runtime/assets/geo/catalog.json` (bind ONLY entries with `status == "verified"`, such as `mp_55_districts`; treat `planned` entries as unavailable without crashing)
- **Step 5 Sign-Off Ledger:** `paper new nov/runtime/step5/owner_signoff.<subject>.json`
- **Quality Evaluator Module:** `paper new nov/step4/quality_evaluator.py`

## Operational Checklist

### Step 2: Subject-Scoped Evidence Registers
1. Verify `Step 1 accept_toc` is accepted for `<subject>` (or run read-only dry checks if still `PENDING`).
2. Build or incrementally refresh Step 2 for `<subject>` via `POST /api/step2/build` / `POST /api/step2/merge-subject` passing `{ "subject": "<subject>" }`.
3. Confirm outputs land in `paper new nov/runtime/step2/<subject>/our_data.json` without touching any other subject's directory.
4. Inspect `GET /api/step2/proposals?subject=<subject>` and `GET /api/step2/conflicts?subject=<subject>` to surface cross-source discrepancies with explicit effective dates (never silently blend static book numbers with newer Current Affairs figures).

### Step 3: Storytelling Chapters & Exam Companion Boundary
1. Generate or refresh chapters via `POST /api/step3/generate` / `POST /api/step3/teach` with `{ "subject": "<subject>", ... }`.
2. Verify each chapter writes to `paper new nov/runtime/step3/<subject>/chapters/` with:
   - Active teaching voice, causal narrative flow, and MPPSC/MP context linkages.
   - Separate `.exam_companion.html` file containing revision summary, Myth vs Reality, Prelims MCQs, and Mains prompts.
   - Accessible static SVGs carrying root `<title>`, `<desc>`, `.sr-only` text twin, and `<figcaption class="svg-story">`.
   - All 6 required checkers passing, including `storytelling_teaching_style`.

### Step 4: Mak Neon Visual Curation & 5-Layer Quality Evaluation
1. Inspect visual proposals via `GET /api/step4/visual-options?subject=<subject>` covering the 4 tiers (`data_bound_map`, `interactive_spec`, `bespoke_svg`, `raster_6part_brief`).
2. Record curation decisions via `POST /api/step4/select-visuals` using Mak Neon's preserved contract:
   - Actions: `approve_ai_proposal`, `edit_spec`, `reideate`, `pick`, `keep`, `revise`.
   - Parameters: `subject`, `chapter_id`, `proposal_id`, `edited_spec`, `reideate_prompt`, `tier`.
3. Assemble the subject book via `POST /api/step4/assemble` (`paper new nov/runtime/step4/<subject>/book.html`).
4. Run `POST /api/step4/quality-evaluate` with `{ "subject": "<subject>", "chapter_id": "<chapter_id>" }` (backed by `paper new nov/step4/quality_evaluator.py`) and verify all 5 layers execute cleanly:
   - **Layer 1 - Storytelling & Narrative Arc Judge (`evaluate_storytelling`):** Scores stakes, causal flow, mental-model framing, MP linkage, and absence of banned template labels.
   - **Layer 2 - 3-Probe Blind Learner-Transfer Test (`run_blind_transfer_test`):** Tests whether Prelims/Mains exam prompts can be answered from the chapter text alone, flagging concept gaps.
   - **Layer 3 - Visual-to-Fact & Monochrome Print Audit (`audit_visual_fact_consistency`):** Validates SVG XML, 1-to-1 alignment between visual labels/years/metrics and chapter prose, `.sr-only` + `<figcaption class="svg-story">` twins, `@media print` safety, and grayscale contrast legibility.
   - **Layer 4 - Cross-Source Contradiction Guard (`detect_cross_source_contradictions`):** Flags conflicting numbers/dates between static books and Current Affairs entries requiring explicit effective-date attribution.
   - **Layer 5 - Step 5 Owner Scorecard Synthesis (`generate_owner_scorecard`):** Produces the structured 1-page Owner Review Scorecard (`advisory_only: true`, `auto_signed: False`).

### Step 5: 1-Page Owner Review Scorecard & Manual Sign-Off
1. Inspect `GET /api/step5/signoff-manifest?subject=<subject>` and `GET /api/step5/state?subject=<subject>`.
2. Present the 1-page Step 5 Owner Review Scorecard summarizing:
   - Factual Accuracy
   - MPPSC Exam Relevance
   - Narrative Engagement
   - Visual Clarity & Monochrome Print Readiness
   - Current Affairs Freshness (`current_sha256` alignment)
   - Explicit list of any remaining advisory defects or contradictions
3. Verify `owner_signoff.<subject>.json` records `auto_signed: False` and status `PENDING` (or `PENDING_RE_SIGNOFF` for refreshed chapters while untouched chapters stay `SIGNED`).
4. Wait for explicit manual Owner action on `POST /api/step5/sign-off`.

## Key Endpoints (Port `8089`)

| Method | Endpoint | Purpose |
| :--- | :--- | :--- |
| `GET` | `/api/step2/proposals?subject=<subject>` | Inspect subject-scoped Step 2 evidence proposals |
| `GET` | `/api/step2/conflicts?subject=<subject>` | Inspect Step 2 cross-source conflicts |
| `POST` | `/api/step2/build` | Build/refresh `runtime/step2/<subject>/our_data.json` |
| `POST` | `/api/step3/generate` | Generate subject-scoped storytelling chapter HTML |
| `GET` | `/api/step4/visual-options?subject=<subject>` | List 4-tier visual showcase options |
| `POST` | `/api/step4/select-visuals` | Apply `approve_ai_proposal` / `edit_spec` / `reideate` (`proposal_id`, `edited_spec`, `reideate_prompt`, `tier`) |
| `POST` | `/api/step4/quality-evaluate` | Run 5-layer quality evaluation and generate Step 5 Owner Scorecard |
| `GET` | `/api/step5/signoff-manifest?subject=<subject>` | Inspect per-chapter monotonic sign-off manifest |
| `POST` | `/api/step5/sign-off` | Manual Owner sign-off only (never called automatically by agents) |

## Failure & Escalation Rules

- **Forbidden Dash or Banned Template Label Detected:** Fix the chapter HTML or generator output and re-run `POST /api/step4/quality-evaluate` until `0` `U+2013`/`U+2014` dashes and `0` banned template tokens remain.
- **Visual-to-Fact Mismatch or Broken SVG XML:** Use `edit_spec` or `reideate` via `POST /api/step4/select-visuals` to align visual milestones/figures with cited chapter prose; never ship an SVG whose labels contradict the text.
- **Unverified Geo Asset Requested:** Do not render `status: "planned"` geo assets from `runtime/assets/geo/catalog.json`. Fall back to a verified asset or bespoke static SVG and log the gap.
- **Unresolved Cross-Source Contradiction:** Do not silently average or drop conflicting figures. Surface both figures with source names and effective dates in the chapter and Step 5 Scorecard for Owner judgment.
- **Cross-Subject Write Leak or `auto_signed: True`:** Hard stop. Reject the run, verify subject slug scoping, restore `auto_signed: False` / `PENDING`, and escalate to the Owner.
