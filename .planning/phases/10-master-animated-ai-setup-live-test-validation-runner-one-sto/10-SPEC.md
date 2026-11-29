# Phase 10: Master Animated AI Setup, Live Test/Validation Runner, One-Stop Step 0-5 IDE Prompts, and Explanation+SVG+Image Quality Scorer -- Specification

**Created:** 2026-11-29
**Ambiguity score:** 0.10 (gate: <= 0.20)
**Requirements:** 6 locked

## Goal

Provide one unified, animated app-wide AI setup, live validation & test runner with downloadable reports, a one-stop Step 0-to-5 resume-aware IDE prompt generator, and a length-independent pedagogical Explanation + SVG + Image Quality Scorer inside `mppsc new nov/`.

## Requirements

1. **R10-1: One-Time App-Wide Q&A AI Setup with Live Animation**:
   - Current: Vault/AI setup is per-tab and static.
   - Target: Global top-bar `AI Setup` pill + modal (`POST /api/vault/init`, `POST /api/vault/unlock`, `GET /api/ai/status`) with step-by-step animated progress: `1. Unlocking Q&A Vault` -> `2. Discovering Free Models (OpenRouter / Groq / Gemini)` -> `3. Selecting Verified $0 Model` -> `4. Ready Across Steps 0-5`.
   - Acceptance: Answering any configured Q&A slot animates through all 4 stages and shows the chosen `:free` model in the top bar across all tabs.

2. **R10-2: Live Validation Runner & Report Generator**:
   - Current: Validation results are shown inline without a dedicated live runner + downloadable report.
   - Target: Animated validation progress (`Binding` -> `Page Accounting` -> `Script/Tables` -> `Backups` -> `AI Deep Check`) generating a timestamped JSON + Markdown validation report (`GET /api/reports/validation/<id>`).
   - Acceptance: Clicking Validate runs all checks, animates stage-by-stage, and produces a downloadable report.

3. **R10-3: Live Multi-Suite Test Runner & Report Generator**:
   - Current: `pytest`, `py_compile`, `node --check`, and `nodash.py` must be run manually in CLI.
   - Target: A `Tests & Health` panel (`POST /api/tests/run`, `GET /api/tests/report`) running `pytest` (Step 0/1/2/Vault), `py_compile`, `node --check`, and `nodash.py` with live per-suite progress animation and downloadable pass/fail report.
   - Acceptance: Clicking `Run All Tests` executes the suites, shows live pass/fail counts, and saves a report.

4. **R10-4: One-Stop Step 0-to-5 Resume-Aware IDE Prompt Generator**:
   - Current: Separate prompts exist per step.
   - Target: `mppsc new nov/prompts/master-ide-step0-to-step5-prompt.md` + `POST /api/ide/master-prompt` inspects current repo/book state (which steps are `COMPLETED` vs `PENDING`), skips already-completed steps, and generates ONE comprehensive, resume-aware prompt instructing any IDE (DeepAI / Kilo / Antigravity / Copilot) to continue from the exact pending step through Step 5 (including SVGs, 16:9 images, and A4 print proof).
   - Acceptance: Generating the master prompt for a book with Step 0+1 done starts at Step 2 and includes all Step 2-5 gates.

5. **R10-5: Length-Independent Explanation + SVG + Image Quality Scorer**:
   - Current: No automated scorer evaluates pedagogical quality + visual/SVG completeness.
   - Target: `POST /api/score/explanation` (using `prompts/explanation-quality-scorer-prompt.md` via unlocked free model or IDE Bridge) scores a chapter on **conceptual clarity, causal depth, learner-question coverage, SVG diagram accuracy/legibility, 16:9 image relevance/captioning, and print-safe equivalents** — explicitly **ignoring word count / length**.
   - Acceptance: Scorer returns per-dimension rubric (`/100`), explicit SVG/image gap list, and zero length-based penalty/bonus.

6. **R10-6: Security, No-Dash, and Portability**:
   - Zero `U+2013`/`U+2014` dashes, zero plaintext keys/answers in code or Git, `127.0.0.1` only, `auth()` + `X-Step0-Token` + `Origin` on all POSTs, no `innerHTML` with untrusted content.

## Boundaries
- **In scope:** `mppsc new nov/step0/` (`index.html`, `server.py`, `free_model_router.py`, `secret_vault.py`), `mppsc new nov/prompts/`, `mppsc new nov/step3/` (scorer + tests).
- **Out of scope:** Paid models, credential rotation, OS persistence, committing `secrets.enc` or PDFs.
