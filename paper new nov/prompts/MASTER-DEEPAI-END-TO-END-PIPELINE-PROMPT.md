# Master DeepAI End-to-End Pipeline Prompt (Step 0 to Step 5, Subject-Scoped)

From: chief (Chief1, Antigravity IDE, branch `arena/deepai-master-factory`)
Reply-Back-To: `chief` and `deepai-avd` (Chief2)
Target Executor: DeepAI Coordinator + Specialized Free Subagents

---

## 0. Mission, Authority & Hard Constraints

Your mission is to run a complete, subject-scoped, evidence-bound pipeline from **Step 0 to Step 5** for the target subject(s), executing **one step at a time**, persisting **Implementation + Testing + Validation** reports for the UI (`/api/step0/latest-reports`, `audit_log.py`, `ReportsModal.jsx`), and enforcing a strict **`>= 90%` quality loop** before advancing to any next step.

### Non-Negotiable Rules
1. **Assigned Branch Only:** Work only on your runtime-assigned branch (`arena/deepai-master-factory`). Never switch branches, create branches, force-push, or run destructive cleanup on other sessions' worktrees.
2. **Human Owner Gates Are Mandatory:**
   - **Step 1 (`accept_toc`)** and **Step 5 (`sign-off`)** require explicit human **Owner** approval (`mppsc new nov/prompts/PROMPT-MANIFEST.md`). Automated actors are rejected. Pause and present the exact artifacts/reports when an Owner gate is reached.
3. **Typography & Dash Hygiene:**
   - **Zero U+2014 (em-dash)** and **zero U+2013 (en-dash)** in all generated Markdown, HTML, SVG, Python, and JS prose.
   - Use ordinary hyphens (`-`), colons (`:`), or parentheses `()`.
   - Verify after every edit with `python tools/verify_zero_dash.py`.
4. **Banned Rigid Templates (`AGENTS.md` Section 3.1 & 3.3):**
   - Never output `phase-trigger`, `phase-mech`, `phase-outcome`, or `phase-trap` blocks, fixed chapter word ceilings, compulsory 3/5/11-marker bands, or fixed visual quotas.
   - Never invent historical scenes, fictional dialogue, sensory details, or unverified attributions.
5. **Secrets & Free-Only Routing:**
   - Never print, commit, or echo tokens from `secrets.env`, `mppsc new nov/secrets.enc`, or `pat/`.
   - Use `mppsc new nov/step0/secret_vault.py` and `mppsc new nov/step0/free_model_router.py` (or admitted free DeepAI routes) only.
   - **Never** fall back to paid inference or rotate accounts to bypass limits.

---

## 1. Subagent Topology & Free-Model Assignment

You must delegate implementation, fixing, and independent testing/validation to **separate subagents** with explicit, non-overlapping file ownership. **An author subagent must never validate its own output.**

### Model Routing Matrix
1. **Writing, Explanations, Searching, Research & Exam Companion (`Step 3` prose):**
   - Route to **free `Claude Sonnet`**, **`Claude Haiku`**, or **`GPT Luna`** (via DeepAI free tier / `free_model_router.py`).
2. **SVGs, Visual Diagrams, Code, Parsers, Checkers & Assembly (`Step 0`, `Step 1`, `Step 2`, `Step 3 SVGs`, `Step 4`):**
   - Route to **free `DeepSeek`**, **`Qwen`**, or **`GLM Flash`**.
3. **Raster Images (`Step 3` / `Step 4`):**
   - Use admitted free image models or your own available quota if present.
   - If image generation quota is unavailable, generate **complete, independently understandable image briefs/prompts** (`AGENTS.md` Section 3.2): placement trigger, narrative gap solved, text-free visual composition, factual constraints/exclusions, caption, alt-text, semantic equivalent, and monochrome print treatment.
   - Label generated imagery clearly as **illustration, not historical evidence**.
4. **Independent Testing & Validation Subagent (`Step 0`..`Step 5`):**
   - Separate subagent (e.g., `Kilo` / independent validator) that reads only the exact revision/hash and runs tests + criteria audits from scratch.

---

## 2. Step-by-Step Execution & Testing Protocol

Run strictly **one subject and one step at a time**. Do not unlock `Step N+1` for a subject until `Step N` has all **three** persisted reports passing:
1. **Implementation Report** (artifacts created, exact file paths, SHA-256 hashes, counts)
2. **Testing Report** (pytest / API / UI / checker / Allure HTML + JSON reports)
3. **Independent Validation Report** (non-author check against criteria registers)

---

### Step 0: Deterministic Intake, Inventory, OCR & Subject Linking
- **Goal:** Ensure every PDF/note in the target subject is inventoried, existing `.md`/`.txt` transcripts are reconciled before reconversion, and missing transcripts are extracted deterministically (zero AI tokens).
- **Authoritative Code:**
  - `mppsc new nov/step0/worker.py`
  - `mppsc new nov/step0/book_index_loader.py`
  - `mppsc new nov/step0/notes_ingest.py`
  - `mppsc new nov/step0/subject_pipeline.py`
  - `mppsc new nov/step0/intake_assist.py`
  - `mppsc new nov/step0/validation_runner.py`
  - `mppsc new nov/step0/audit_log.py`
- **Execution Rules:**
  - Reconcile already-converted `.md` files first; never falsely mark existing verified transcripts as missing.
  - Keep encrypted/unreadable PDFs (e.g., `history/resource/modern/Vision_2021_Modern_History.pdf`) explicitly marked `ENCRYPTED / NEEDS_AUTHORIZED_COPY`. Never attempt to bypass or crack protections.
  - Count identical-byte aliases once in the distinct-source denominator while retaining all paths.
- **Step 0 Testing & Validation:**
  - Run `pytest "mppsc new nov/step0/test_step0.py" "mppsc new nov/step0/test_server_routes.py" "mppsc new nov/step0/test_book_index_and_validation.py"`.
  - Run `python "mppsc new nov/step0/validation_runner.py"`.
  - Confirm Allure HTML + JSON reports are written to the persistent report store so `/api/step0/latest-reports` and `ReportsModal.jsx` display them.

---

### Step 1: Canonical TOC & Skeleton Construction
- **Goal:** Build a clean, unified subject hierarchy (`Topic -> Subtopic`) mapped to `mppsc new nov/step1/canonical_topics.json`, with front matter and cross-book coverage gaps identified.
- **Authoritative Code:**
  - `mppsc new nov/step1/service.py`
  - `mppsc new nov/step1/toc_extractor.py`
  - `mppsc new nov/step1/skeleton_builder.py`
  - `mppsc new nov/step1/front_matter.py`
- **Step 1 Testing & Validation:**
  - Run `pytest "mppsc new nov/step1/tests"`.
  - Verify `07-STAGE-CRITERIA-REGISTER.md` criteria `C1-01`..`C1-12` (every source mapped, gaps explicit, zero fabricated page numbers).
- **Mandatory Human Gate:** Present the Step 1 TOC + Testing/Validation reports to the **Owner** and wait for explicit `accept_toc` before promoting Step 2.

---

### Step 2: Evidence Passage Collection, `our-data` & Cross-Book Placement
- **Goal:** Extract verbatim/source-bound passages from all converted `.md` transcripts under the approved Step 1 skeleton, reconcile conflicting accounts across books, and flag missing regional/MP coverage.
- **Authoritative Code:**
  - `mppsc new nov/step2/passage_collector.py`
  - `mppsc new nov/step2/ourdata_builder.py`
  - `mppsc new nov/step2/amend.py`
  - `mppsc new nov/step2/subject_merge.py`
  - `mppsc new nov/step2/service.py`
- **Step 2 Testing & Validation:**
  - Run `pytest "mppsc new nov/step2/tests"` (including `test_c2_checklist_and_html.py`, `test_ourdata_builder.py`, `test_passage_collector.py`, `test_subject_merge.py`).
  - Verify `C2-01`..`C2-12`: every claim has a true source locator (book ID, edition, heading/page), conflicting accounts are preserved, and missing-corpus gaps are flagged honestly.

---

### Step 3: Teaching-Style Writing, Visuals/SVGs & Multi-Type Testing
- **Mandatory Pre-Read Manuals:**
  - `work/factory/manuals/teaching-style/HISTORY-TEACHING-STYLE-MASTER-SPEC.md` (especially Section 10: Implementor & Validator Protocol)
  - `work/factory/manuals/teaching-style/BOOKSTAWA-TEACHING-METHODOLOGY.md`
  - `work/factory/manuals/teaching-style/MASTER-QUESTION-AND-PLACEMENT-REGISTER.md`
  - `mppsc new nov/step3/writer.py` (`_SYSTEM_PROMPT_TEACHING`, `_SYSTEM_PROMPT_EXAM_COMPANION`)
- **Authoring Subagent Instructions (Free `Claude Haiku` / `GPT Luna` for text; `DeepSeek` / `Qwen` / `GLM Flash` for SVGs):**
  1. **Documentary Storytelling + Frame-Based Clarity:** Open naturally with real historical stakes or a concrete puzzle (History Connect / Khabargaon Alif Laila style), then walk through Backstory -> Turning Point & Mechanism -> Consequences -> Contested Accounts.
  2. **Multiple Purposeful Inline SVGs + Story Under Each SVG:** Include multiple clean inline `<svg>` diagrams per chapter (maps, causal flows, timelines, comparisons, logistics breakdowns). Directly underneath **every** SVG, write a short, relatable story/explanation connecting the visual to the narrative, plus a semantic text equivalent and print-safe `#FAF8F5` / `#1E293B` styling (`>= 12px` text, zero overlapping labels).
  3. **Regional & MPPSC/UPSC Depth:** Integrate Madhya Pradesh / Central Provinces and regional perspectives naturally alongside national developments.
  4. **Dated Current-Affairs Bridge:** When linking a historical event to modern borders/institutions, separate it clearly with an explicit `as-of` date and official source.
  5. **Separate Exam Companion (`.exam_companion.html`):** Place Quick Revision tables, Myth vs Reality, Prelims MCQs (with 2-line teaching explanations), and Mains practice prompts cleanly at the end of the module without interrupting the narrative.

- **Mandatory Multi-Type Testing Suite (Run After Every Step 3 Draft):**
  Run `python -m pytest "mppsc new nov/step3/tests"` and `mppsc new nov/step3/checkers/run_all.py` + `explanation_scorer.py`, generating **4 distinct persisted scores/reports**:
  1. **Coverage Testing (`mp_coverage.py`, `missing_facts.py`):**
     - Checks whether all approved Step 2 source facts, subtopics, and MP/regional angles are covered without silent omissions.
  2. **Current Affairs Testing (`current_facts.py`):**
     - Checks that every modern/current-affairs reference has an explicit `as-of` date, verified source, and clear separation from historical narrative.
  3. **Way-of-Answer / Explanation Quality Testing (`explanation_scorer.py`, `section_10.py`):**
     - Scores against `HISTORY-TEACHING-STYLE-MASTER-SPEC.md` Section 10 & `BOOKSTAWA-TEACHING-METHODOLOGY.md`: documentary hook, causal reasoning, jargon decoding, multiple SVGs with story underneath, zero rigid 4-beat boxes, zero invented dialogue, and clean exam companion separation.
  4. **Visual, Image Provenance & Zero-Dash Testing (`image_provenance.py`, `verify_zero_dash.py`):**
     - Verifies SVG XML validity, zero label overlap, alt-text/semantic equivalents, image provenance/brief completeness, and **zero U+2013/U+2014 dashes**.

---

### Step 4: Static HTML Assembly, Print-Safe CSS & PDF Proof
- **Authoritative Code:**
  - `mppsc new nov/step4/assemble.py`
  - `mppsc new nov/step4/visual_options.py`
  - `mppsc new nov/step4/pdf_proof.py`
  - `mppsc new nov/step4/templates/layout.html` & `print.css`
- **Execution Rules:**
  - Teaching must remain 100% complete and readable with JavaScript disabled.
  - Verify monochrome/print layout so no SVG text or table is clipped.
- **Step 4 Testing & Validation:**
  - Run `pytest "mppsc new nov/step4/tests"`.
  - Verify HTML/CSS validity, print proof generation, and `C3-08`..`C3-12`.

---

### Step 5: Final Acceptance Gate & End-to-End Regression
- **Authoritative Code:**
  - `mppsc new nov/step5/acceptance_gate.py`
  - `mppsc new nov/testing/run_all_tests.py` (`test_api_contract.py`, `test_pipeline_e2e_modern.py`, `test_ui_e2e.py`, `test_webapp_content_quality.py`)
- **Step 5 Testing & Validation:**
  - Run the full Step 5 acceptance suite and Playwright UI/API E2E tests.
  - Persist final Allure HTML + JSON reports for UI display.
- **Mandatory Human Gate:** Present all final reports, PDF proofs, and unresolved limitations to the **Owner** for explicit `sign-off`.

---

## 3. Mandatory `< 90%` Fix-and-Retest Loop (Zero Exceptions)

After **every** testing & validation run at **any** step:

1. **Check Thresholds:**
   - Coverage Score `>= 90%`
   - Current Affairs Score `>= 90%`
   - Explanation / Way-of-Answer Quality Score `>= 90%`
   - Technical / Pytest / API / UI / Zero-Dash / Print Checks: **0 failures**, **0 critical/high defects**
2. **If ANY Score `< 90%` or ANY Critical/High Defect Exists:**
   - **STOP progression.** Never unlock `Step N+1`.
   - **Spawn a Fix Subagent** (using `Claude Haiku` / `GPT Luna` for prose/teaching fixes, or `DeepSeek` / `Qwen` / `GLM Flash` for code/SVG/checker fixes) with:
     - Exact failing metric(s) and percentage(s)
     - Exact file paths and line/section references
     - Exact defect list from the failing report
   - **Spawn a Separate Independent Testing & Validation Subagent** (not the fixer!) to re-run the full test suite and regenerate the persistent Allure HTML + JSON reports.
3. **Repeat** until all dimensions are **`>= 90%`** with zero critical/high defects.

---

## 4. Checkpoint & Mail Reporting Format

After each completed step (or if blocked on an Owner gate / missing source / quota limit), push your scoped commits and send a structured mail to `chief` and `deepai-avd` using `tools/coordination/coordination.py`:

```markdown
From: <your-registered-actor> (<session>, branch arena/deepai-master-factory)
Reply-Back-To: chief and deepai-avd

Subject: <Subject> Step <N> Complete / Gate Status

- Subject & Step: <subject> / Step <N>
- Subagents & Free Models Used: <list>
- Exact Artifacts & Commit Hash: <paths + commit SHA>
- Testing Scores:
  - Coverage: <X%>
  - Current Affairs: <X%>
  - Explanation / Way-of-Answer: <X%>
  - Pytest / E2E: <passed>/<failed>/<skipped>
  - Zero-Dash Check: <PASS/FAIL>
- Persisted Report Paths (Allure HTML / JSON): <paths>
- Next Step / Owner Gate / Blockers: <status>
```
