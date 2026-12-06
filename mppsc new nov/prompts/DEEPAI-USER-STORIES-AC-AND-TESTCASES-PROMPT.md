# DeepAI Prompt: Complete User Stories, Acceptance Criteria & Test Cases (Step 0 to Step 5) + >=90% Validation Gate

From: chief (Chief1, Antigravity IDE, branch `arena/deepai-master-factory`)
Reply-Back-To: `chief` and `deepai-avd` (Chief2)

---

## 0. Objective

In a fresh DeepAI session, build and verify a **complete, uniform User Story + Acceptance Criteria + Implementation Questions + Executable Test Case suite** across **all 6 steps (`Step 0` to `Step 5`)**, and immediately run it to validate **Step 1** with a strict **`>= 90%` redo loop**.

### Guardrails
- Work only on your assigned branch (`arena/deepai-master-factory`). Never switch branches or force-push.
- **Zero U+2014 (em-dash) and zero U+2013 (en-dash)** in all authored files. Verify with `python tools/verify_zero_dash.py`.
- Respect human **Owner Gates** at Step 1 (`accept_toc`) and Step 5 (`sign-off`).
- Use free models only (`Claude Sonnet` / `Claude Haiku` / `GPT Luna` for searching, writing, research & rubrics; `DeepSeek` / `Qwen` / `GLM Flash` for code/tests/SVGs). Never print or expose secrets.
- An author/fixer subagent must **never** validate its own output; always use a separate independent validation/testing subagent.

## 0.5 Current Project Context (Do Not Redo Completed Work)

1. **Architecture & What Is Already Built on `arena/deepai-master-factory`:**
   - **Frontend (`mppsc new nov/frontend/`):** React/Vite/Tailwind studio (`HomeView.jsx` Smart Intake + Subject Hub, `StepGateBar.jsx` Implementation/Testing/Validation badges, `App.jsx` `selectedSubject` scoping, `Step0View..Step5View.jsx`, `ReportsModal.jsx`).
   - **Backend (`mppsc new nov/step0/`, `step1/`, `step2/`, `step3/`, `step4/`, `step5/`, `backend/step0_backend/`):** FastAPI + `server.py` (`subject_pipeline.py`, `intake_assist.py`, `audit_log.py`, `validation_runner.py`), `step1/service.py` + `canonical_topics.json`, `step2/passage_collector.py` + `ourdata_builder.py`, `step3/writer.py` + `explanation_scorer.py` + `checkers/run_all.py`, `step4/assemble.py` + `pdf_proof.py` + `print.css`, `step5/acceptance_gate.py`.
   - **Reference Architecture Docs:** `STARTER-GUIDE.txt`, `work/design/book-pipeline-077/CHIEF1-ARCHITECTURE-AND-HANDOVER-3-DEC.md`, `mppsc new nov/protocol for ai/README.md`, `mppsc new nov/prompts/PROMPT-MANIFEST.md`.
2. **Known Modern History Step 0 State:**
   - Modern History has **25 PDFs** on disk. `Vision_2021_Modern_History.pdf` (catalog ID `c38db46907ebdd9b78be7d9d`) is **ENCRYPTED / BLOCKED** (never bypass).
   - The **24 non-encrypted Modern History PDFs** are being registered/converted in the parallel Step 0 run. Do **not** touch `mppsc new nov/frontend/` or `step0/server.py` if another session owns them, unless fixing a specific test/import path.
3. **Known Test Runner Bug to Fix:**
   - Running `python "mppsc new nov/testing/run_all_tests.py" --full` from the repo root returned `pytest_rc: 4` (`total: 0` tests collected). Fix `run_all_tests.py` so `pytest` collects and executes real tests from `mppsc new nov/` and writes accurate counts to `runtime/testing/latest_summary.json` and `allure-summary.html`.

## 0.6 Required Domain Skills (Storytelling, Answer Writing, SVG & Image Skills)

All User Stories, Acceptance Criteria, Step 3 authoring, and Step 3-5 validation test cases must explicitly enforce these four skill specifications:

1. **Storytelling Skill (`HISTORY-TEACHING-STYLE-MASTER-SPEC.md` + `BOOKSTAWA-TEACHING-METHODOLOGY.md`):**
   - Documentary narrative flow (History Connect + Khabargaon Alif Laila style) paired with Bookstawa frame-based clarity: open with real historical stakes/contradictions, move through Backstory -> Turning Point & Mechanism -> Consequences -> Contested Accounts/Qualifications.
   - Zero invented scenes, fictional dialogue, or banned `phase-trigger`/`phase-mech`/`phase-outcome`/`phase-trap` templates.
   - Regional/MPPSC depth (e.g., Central Provinces / MP perspectives) woven naturally into national history, plus explicitly dated (`as-of`) current-affairs bridges separated from historical narrative.
2. **Answer Writing & Exam Companion Skill (`step3/writer.py`, `AGENTS.md` Section 3.3):**
   - Keep the main narrative uninterrupted; place revision summaries, Myth vs Reality tables, Prelims MCQs (with 2-line teaching explanations), and Mains prompts in the separate `.exam_companion.html` output.
   - Verify against current official MPPSC/UPSC patterns without imposing banned rigid 3/5/11-marker bands or fabricated PYQ attributions.
3. **SVG Skill (`HISTORY-TEACHING-STYLE-MASTER-SPEC.md`, `step3/templates/svg/`, `AGENTS.md` Section 3.2):**
   - Use free `DeepSeek` / `Qwen` / `GLM Flash` models for SVG generation.
   - Multiple purposeful inline SVGs per chapter (maps, causal flows, timelines, comparisons, logistics breakdowns) with **a short, relatable story directly underneath each SVG**, `>= 12px` text, zero overlapping labels, semantic text equivalent, and monochrome print-safe `#FAF8F5` / `#1E293B` styling.
4. **Image Skill (`06-IMAGE-IMPLEMENTOR.md`, `AGENTS.md` Section 3.2):**
   - Use admitted free image models / own quota where available; otherwise produce complete, independently understandable image briefs/prompts (placement trigger, narrative gap solved, text-free composition, factual constraints/exclusions, caption, alt-text, semantic equivalent, print treatment).
   - Label generated imagery as **illustration, not historical evidence**, and verify provenance/rights before use.

---

## 1. Read Existing Specifications & Test Suites First

Inspect what already exists before authoring anything new:
1. `work/factory/manuals/teaching-style/MASTER-QUESTION-AND-PLACEMENT-REGISTER.md`
2. `work/factory/manuals/teaching-style/HISTORY-TEACHING-STYLE-MASTER-SPEC.md` (especially Section 10: Implementor & Validator Protocol)
3. `work/factory/manuals/teaching-style/BOOKSTAWA-TEACHING-METHODOLOGY.md`
4. `work/factory/manuals/07-STAGE-CRITERIA-REGISTER.md` (`C1-01..C3-12`, `X-01..X-06`)
5. `mppsc new nov/protocol for ai/STEP0-VALIDATION-PROTOCOL.md`
6. `mppsc new nov/testing/USE-CASES-AND-TEST-CASES.md`
7. `mppsc new nov/testing/run_all_tests.py` and existing tests in `step0/`, `step1/tests/`, `step2/tests/`, `step3/tests/`, `step4/tests/`, `step5/tests/`

---

## 2. Create Missing User Stories, Acceptance Criteria, Questions & Test Cases (`Step 0` to `Step 5`)

For **every** step (`Step 0`, `Step 1`, `Step 2`, `Step 3`, `Step 4`, `Step 5`), ensure all 4 layers exist and are linked together:

1. **User Story (`US-S<N>-<ID>`):**
   - *As a [Owner / Learner / Validator], I want [capability] so that [measurable outcome].*
2. **Acceptance Criteria (`AC-S<N>-<ID>`):**
   - Concrete, pass/fail measurable criteria mapped to `C0`..`C3` / `X-01..X-06`.
   - Must explicitly cover:
     - **Step 0 (`C0`):** Per-subject PDF/MD reconciliation, encrypted PDFs (`c38db46907ebdd9b78be7d9d`) marked `BLOCKED`, `>=90%` test pass, Allure HTML + JSON persisted.
     - **Step 1 (`C1`):** Clean `Topic -> Subtopic` hierarchy mapped to `canonical_topics.json`, cross-book coverage & gaps explicit, zero fabricated page numbers, `>=90%` test pass, Owner `accept_toc` gate preserved.
     - **Step 2 (`C2`):** Verbatim source-bound passages with true locators, conflicting accounts preserved, MP/regional gaps flagged, `>=90%` test pass.
     - **Step 3 (`C3` + Teaching Style):** History Connect / Alif Laila documentary flow + Bookstawa visual frames, multiple inline SVGs with a short story directly underneath each SVG, MP/regional depth, dated current-affairs separation, zero banned `phase-*` templates, zero invented dialogue, separate `.exam_companion.html`, and **4-part test scores `>=90%`** (Coverage, Current Affairs, Way-of-Answer/Explanation Quality, Visual/Image/Zero-Dash).
     - **Step 4:** Static HTML complete with JS disabled, monochrome print-safe CSS, PDF proof generated, `>=90%` test pass.
     - **Step 5:** End-to-end API/UI/content-quality regression (`run_all_tests.py`), `>=90%` pass, Owner `sign-off` gate preserved.
3. **Implementation Questions (for the Author/Implementor Subagent):**
   - Exact checklist questions the implementor must answer in its checkpoint before handing off to validation.
4. **Executable Test Cases (`pytest` + Playwright + Checkers):**
   - Update `mppsc new nov/testing/USE-CASES-AND-TEST-CASES.md` and add any missing automated `pytest` tests in `mppsc new nov/step1/tests/` through `step5/tests/` (and fix `mppsc new nov/testing/run_all_tests.py` if `pytest_rc: 4` occurs so real pass/fail counts are recorded).

---

## 3. Validate & Test Step 1 with Strict `>= 90%` Redo Loop

Once the User Stories, AC, and Test Cases are in place:

1. **Run Step 1 Tests & Validation (Independent Subagent):**
   - Run `python -m pytest "mppsc new nov/step1/tests" -v`
   - Run `python "mppsc new nov/testing/run_all_tests.py" --full`
   - Run `python tools/verify_zero_dash.py`
   - Validate the actual Modern History Step 1 TOC output against every `Step 1` User Story, Acceptance Criterion (`C1-01..C1-12`), and Test Case.
2. **Score & Check `>= 90%` Threshold:**
   - Compute exact pass percentage across Step 1 test cases and AC checks.
   - If the score is **`< 90%`** OR **any** `CRITICAL` / `HIGH` defect is open:
     - **Do NOT unlock Step 2.**
     - Spawn a **Fix Subagent** with the exact failing test cases, AC IDs, and file paths.
     - After fixes, spawn a **separate Independent Retest Subagent** to re-run all Step 1 tests and regenerate Allure HTML + JSON reports (`/api/step0/latest-reports`, `audit_log.py`).
     - Repeat until Step 1 scores **`>= 90%`** with **0 critical/high defects**.
3. **Pause at Owner Gate (`accept_toc`):**
   - Once Step 1 passes `>= 90%`, persist the Allure HTML + JSON reports and send the complete checkpoint to `chief` and `deepai-avd` for explicit Owner `accept_toc` approval.

---

## 4. Exact Deliverable Paths & Checkpoint Mail

- **Updated User Stories, AC, Questions & Test Cases:**
  - `mppsc new nov/testing/USE-CASES-AND-TEST-CASES.md`
  - `mppsc new nov/step1/tests/` through `mppsc new nov/step5/tests/`
  - `mppsc new nov/testing/run_all_tests.py` (fixed so `pytest_rc == 0` and real counts populate)
- **Persisted UI Reports:**
  - `mppsc new nov/runtime/testing/latest_summary.json` & `allure-summary.html`
  - `mppsc new nov/runtime/reports/subjects/<subject>/<step>/<kind>/` (via `audit_log.save_report(..., subject_id=...)`)
- **Mail & Push:**
  - Commit your scoped changes to `arena/deepai-master-factory`, push to `origin`, and send mail to `chief` and `deepai-avd` via `python tools/coordination/coordination.py` with exact test counts, percentages, commit SHA, and blockers.

