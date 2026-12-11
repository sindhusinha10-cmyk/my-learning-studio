---
name: step1-toc-coverage-and-validation
description: Operational runbook for Step 1 TOC quality, C1-06 and promoted_body_headings repair via fix_toc_validation.py, zero-gap coverage verification, frozen-TOC delta matching, subject-scoped validation, and Step 1 to Step 2 handoff with strictly manual Owner Accept TOC.
---

# Step 1: TOC Quality, Coverage & Subject-Scoped Validation

Use this skill to build, repair, validate, and prepare a subject's Step 1 TOC and syllabus skeleton for Owner review on Port `8089`.

## Non-Negotiable Invariants

- **Manual Owner Gate (`accept_toc`):** `Step 1 accept_toc` MUST remain strictly manual (`PENDING` or `PENDING_M4_REVIEW`). Never call `POST /api/step1/accept`, `POST /api/step1/toc/accept`, or `POST /api/step1/prepared-toc/accept` automatically from an agent, script, or test against live state.
- **Honest Coverage Only:** Never fabricate syllabus mappings or inflate coverage percentages. Genuine regional or corpus gaps must be closed with sourced books via `POST /api/step1/independent-research` or reported honestly as `GAP` for Owner decision.
- **Zero Forbidden Dashes:** Verify `0` `U+2013` (en-dash) and `0` `U+2014` (em-dash) characters across `toc.json`, `skeleton.json`, `coverage.json`, and all Step 1 reports.
- **Monotonic Frozen TOC:** Once the Owner accepts a TOC, subsequent Step 1 builds must run with `mode="delta"` to emit `dirty_units.json` without mutating locked/frozen TOC nodes.

## Canonical Paths & Key Modules

- **Subject Runtime Artifacts:** `paper new nov/runtime/step1/<subject>/`
  - `toc.json` (extracted per-book and merged TOC nodes)
  - `skeleton.json` (syllabus-mapped canonical skeleton)
  - `coverage.json` (unit coverage statuses: `COVERED`, `PARTIAL`, `GAP`)
  - `dirty_units.json` (delta-matched units changed since last frozen TOC)
- **Canonical Topics Config:** `paper new nov/step1/canonical_topics.<subject>.json`
- **Validation Repair Script:** `paper new nov/step1/fix_toc_validation.py`
- **Independent Research Engine:** `paper new nov/step1/independent_research.py`
- **Pipeline State Ledger:** `work/subjects/<subject>/pipeline-state.json`
- **UI View:** `paper new nov/frontend/src/views/Step1View.jsx`

## Operational Checklist

1. **Check Acceptance State First:**
   - Call `GET /api/step1/acceptance-status?subject=<subject>` and `GET /api/step1/state?subject=<subject>`.
   - If `is_accepted: true` (TOC is frozen):
     - Run `POST /api/step1/build` with `{ "subject": "<subject>", "mode": "delta" }`.
     - Inspect `GET /api/step1/dirty-units?subject=<subject>` to confirm only hash-changed books/units are marked dirty while frozen TOC nodes remain untouched.
   - If `is_accepted: false` (initial build or pre-freeze iteration):
     - Run `POST /api/step1/build` with `{ "subject": "<subject>" }` and `POST /api/step1/toc/merge` with `{ "subject": "<subject>" }`.
2. **Resolve `C1-06` and `promoted_body_headings` via `fix_toc_validation.py`:**
   - Run `paper new nov/step1/fix_toc_validation.py` targeting `<subject>` whenever Step 1 validation reports:
     - **`C1-06` failures:** Every topic node must carry an explicit `kind` attribute separating `"source_derived"` topics (traced to an observed book heading/locator) from `"gap_candidate"` topics (syllabus units without source text).
     - **`promoted_body_headings` failures:** Body paragraphs or long prose sentences mistakenly promoted as headings must be demoted/filtered so only legitimate structural headings remain in `toc.json`.
3. **Close Genuine Corpus Gaps (0 Unaddressed Gaps):**
   - Inspect `coverage.json` for `GAP` and `PARTIAL` units.
   - Trigger `POST /api/step1/independent-research` with `{ "subject": "<subject>" }` (preserves `$0.00` free routes, writes sourced `book.md` + `pages.json` + `step0_meta.json` with official URLs and SHA-256, updates `book_md_index.json`, and refreshes Step 1 artifacts without touching Owner gates).
   - If any gap cannot be sourced cleanly, leave it marked `GAP` with explicit `kind: "gap_candidate"` and escalate to the Owner.
4. **Verify Quality Floors (Zero-Defect Gate Before Review):**
   - Confirm `0` unreadable/unlegible headings.
   - Confirm `0` `promoted_body_headings`.
   - Confirm `0` `C1-06` missing-`kind` violations.
   - Confirm `0` `U+2013` / `U+2014` dashes across all Step 1 JSON and report outputs.
   - Confirm `0` unaddressed gaps (every gap is either covered by sourced research or explicitly documented for Owner sign-off).
5. **Run Subject-Scoped Validation & Tests:**
   - Call `POST /api/step1/validate?subject=<subject>` and confirm `ok: true` / `state: "PASS"` across all deterministic checks and C1 criteria (`C1-01`..`C1-12`).
   - Call `POST /api/step1/test?subject=<subject>` to refresh subject-scoped Step 1 test reports.
6. **Prepare Step 1 -> Step 2 Handoff (Keep Owner Gate Manual):**
   - Confirm `paper new nov/runtime/step1/<subject>/{toc.json, skeleton.json, coverage.json}` share matching `generated_at` timestamps and clean SHA-256 hashes.
   - Confirm `work/subjects/<subject>/pipeline-state.json` still shows `Step 1 accept_toc` as `PENDING` (or `PENDING_M4_REVIEW`).
   - Present the validation summary, coverage percentage, and any remaining `gap_candidate` items to the Owner so they can manually click **Owner Freeze TOC** in `Step1View.jsx`.

## Key Endpoints (Port `8089`)

| Method | Endpoint | Purpose |
| :--- | :--- | :--- |
| `GET` | `/api/step1/state?subject=<subject>` | Read subject-scoped Step 1 books, nodes, and acceptance flag |
| `GET` | `/api/step1/acceptance-status?subject=<subject>` | Check whether TOC is frozen (`is_accepted`) |
| `GET` | `/api/step1/dirty-units?subject=<subject>` | List units impacted by delta book/CA hash changes |
| `POST` | `/api/step1/build` | Build TOC & skeleton (pass `mode: "delta"` when TOC is frozen) |
| `POST` | `/api/step1/toc/merge` | Consolidate per-book TOCs into unified subject skeleton |
| `POST` | `/api/step1/independent-research` | Research and author sourced `.md` books for `GAP`/`PARTIAL` units |
| `POST` | `/api/step1/validate?subject=<subject>` | Run deterministic subject-scoped Step 1 validation (C1-01..C1-12) |
| `POST` | `/api/step1/test?subject=<subject>` | Run subject-scoped Step 1 verification suite |

## Failure & Escalation Rules

- **Validation Fails on `C1-06` or `promoted_body_headings`:** Run `paper new nov/step1/fix_toc_validation.py --subject <subject>`, then re-run `POST /api/step1/validate?subject=<subject>`. Do not proceed to Owner review until both counts are `0`.
- **Coverage Below 90% (`G-COV-1`):** Run `POST /api/step1/independent-research` first. If gaps still remain because authoritative sources are missing, report the exact `GAP` unit IDs honestly and request an Owner decision (add source book, accept gap, or re-scope syllabus).
- **Timestamp Skew Across `toc.json` / `skeleton.json` / `coverage.json`:** Re-run Step 1 build + merge so all three artifacts carry synchronized `generated_at` stamps.
- **UI Guard Triggered in `Step1View.jsx`:** If the UI blocks freeze/accept due to failing validation or missing subject scope, resolve the underlying validation defect and verify `GET /api/system/frontend-freshness` before asking the Owner to review.
- **Attempted Auto-Accept:** Hard stop. Escalate immediately to the Owner; automated agents may never finalize `accept_toc`.
