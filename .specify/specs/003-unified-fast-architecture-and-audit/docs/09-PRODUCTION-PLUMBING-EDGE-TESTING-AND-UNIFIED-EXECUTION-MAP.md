# Spec-Kit 003 - Doc 09: In-Between Production Plumbing, Edge-Case Testing & Unified 5-Module Execution Map

**Spec ID:** `003-unified-fast-architecture-and-audit`
**Status:** LOCAL SPECIFICATION (Zero Drive Writes Until Owner Approval)
**Zero-Dash Rule:** 0 `U+2013` (en-dash), 0 `U+2014` (em-dash). Plain ASCII `-` only.

---

## 1. Researcher 2 Baseline Logged (`arena/457a4487-mp`)

Researcher 2 completed `work/researcher-2/INDEPENDENT-LEARNING-QUALITY-BASELINE-AND-CALIBRATION-01.md` (local, read-only, `0` bad dashes), delivering:
1. Formal precedence ruling anchored to `TEACHING-STANDARD-02.md` (preserving Bookstawa techniques strictly as optional, goal-led teaching tools).
2. Compact 2-chapter Pilot Calibration Card for locking a subject's `style_fingerprint.json` (Step `2.5`).
3. Six blind `S-Transfer` questions + scoring guide with anti-extrapolation safeguards.
4. Three-artifact baseline audit (Polity, Modern History, Economy) separating `Planned`, `Implemented Mechanism`, `Verified Technical Evidence`, and `Demonstrated Learning Quality`.
5. **Critical Drive Hygiene Warning Recorded:** Modern History HTML exists in **three same-named Drive copies**, and `H16` still carries `18` unresolved source claims with Transfer and independent review `NOT_RUN`. (Step `0C` deduplication and `migrate_legacy_to_db.py` must flag/resolve duplicate filenames explicitly.)

---

## 2. Six Missing In-Between Production Plumbing Modules

| # | Plumbing Module | Exact Responsibility | Failure Prevented |
| --- | --- | --- | --- |
| **1** | **Legacy-to-DB Cutover & Rollback (`tools/migrate_legacy_to_db.py`)** | Idempotent migration of flat JSON states, 27 `.md` books, and 28 legacy chapters with `--dry-run` diffing, automatic backup snapshots, duplicate-copy flagging, and dual-read parity check. | Prevents wiping or corrupting existing subjects when cutting `server.py` over to `db_store.py`. |
| **2** | **Idempotency Keys & Content-Addressed Caching** | Every substep hashes its canonical inputs (`input_hash`); unchanged PDFs, TOC nodes, and chapters skip in milliseconds, while a dependency graph marks only affected downstream chapters `STALE`. | Prevents duplicate DB rows or wasted LLM quota on double-clicks or agent retries after a crash. |
| **3** | **Pre-Index PDF Layout Reconstruction (End of Step `0B`)** | Reading-order repair for 2-column PDFs, cross-line hyphen rejoin, running header/footer/watermark stripping, Unicode NFC normalization (English/Hindi/legal symbols), and Markdown/JSON table preservation (Census, Budget, Economic Survey). | Prevents scrambled multi-column text and destroyed statistical tables from poisoning Step 1 TOC and Step 2 claims. |
| **4** | **LLM Runtime Glue (`llm_runtime.py`)** | **(a) Context Budget Packer** (deterministic priority trimming/summarizing when claims + CA + PYQs + Style Fingerprint exceed context window); **(b) Broken JSON / Truncated HTML Auto-Healer** (schema repair + max-token continuation check); **(c) Prompt/Model/Rubric Stamping** (`prompt_version`, `rubric_version`, `model_id`, `style_fingerprint_hash`); **(d) Provider Quota & Cooldown Scheduler** (per-provider RPM/TPM tracking, dead-model cooldown, jitter backoff, live UI quota badge). | Eliminates silent claim drops, malformed JSON crashes, untraceable prompt drift, and 429 rate-limit death spirals on free models. |
| **5** | **Job Control Plane (Cancel, Reaper, Retention)** | **(a) Cooperative Stop/Pause/Resume** (`cancel_requested` checked between substeps/chapters via UI Stop button); **(b) Startup & Heartbeat TTL Zombie-Lock Reaper** (releases expired `active_locks` and flips stuck `RUNNING` jobs to `INTERRUPTED`); **(c) Artifact Retention & Diff Storage** (retain latest `N` builds + signed releases; store compact text diffs between Chapter Attempt 1 and Attempt 2). | Stops subject deadlocks after crashes, lets Owner halt bad runs cleanly at Ch 4, and prevents 30 MB proof PDFs from filling disk. |
| **6** | **Visual Fallback & Broken-Asset Scanner (`4A`/`4E`)** | Deterministic fallback (clean structured HTML/CSS diagram or quarantined visual slot) when an SVG/image fails validation or times out, plus pre-assembly scan catching broken image paths and dead internal `#chapter` anchors. | Prevents one broken SVG from blocking assembly or shipping broken links in the final PDF/HTML. |

---

## 3. Seven Missing In-Between Testing & Validation Suites

| # | Test Suite | What It Tests | Why It Matters |
| --- | --- | --- | --- |
| **1** | **Judge Calibration Suite (Testing the Tester)** | Runs `ai_judge.py` and `step_critic.py` against `5` known-great chapters and `5` deliberately flawed chapters (invented date, rigid template, textbook dump, broken logic, wrong tone). | Proves `>= 90%` judge accuracy before trusting free models to gate real books. |
| **2** | **Golden Canary Benchmark** | Runs any prompt, rubric, or model-router change on a fixed 3-chapter canary set (History, Polity/Economy, Technical/Geo) before full-book rollout. | Catches silent quality regressions from prompt tweaks or fallback model swaps. |
| **3** | **Chaos & Fault-Injection Tests** | Simulates HTTP `429` mid-chapter, truncated HTML, broken JSON, corrupted PDF upload, SSE disconnect, concurrent agent lock collision, and mid-job server restart. | Proves checkpoint/resume, circuit breakers, and zombie-lock reaper work under real failures. |
| **4** | **PDF/OCR Extraction Spot-Check** | Tests multi-column PDFs, scanned/rotated pages, Economic Survey tables, and Hindi/English mixed text against ground-truth snippets. | Stops layout/OCR bugs from silently poisoning Step 1 and Step 2. |
| **5** | **Migration & Cutover Parity Tests** | Runs `migrate_legacy_to_db.py` on a sandbox copy of real workspace data and diffs book counts, TOC nodes, and report statuses before vs. after. | Guarantees zero data loss when retiring flat JSON state files. |
| **6** | **Determinism & Stability Tests** | Runs Step 1 TOC and Step 2 Claim Placement twice on identical inputs; asserts stable node IDs and `< 2%` placement drift. | Prevents shifting node IDs from breaking bookmarks, locks, or CA bindings. |
| **7** | **Readability, Link & Print Integrity** | Checks `#FAF8F5`/`#1E293B` contrast, mobile/tablet `.twin.html` layout, zero dead internal links, TOC-to-PDF page match, and clean table page breaks. | Catches reader-facing polish bugs missed by unit and text tests. |

---

## 4. How All of This Fits Into ONE Clean System (Zero Bloat)

Instead of juggling 16 docs or 50 scattered scripts, the entire factory compiles down to **5 Clean Runtime Modules** plus **1 `.studio/` Control Plane**, built in **3 focused waves**:

### 4.1 The 5-Module Runtime Architecture
1. **Data & Migration Core (`db_store.py` + `tools/migrate_legacy_to_db.py`):** Single active DB (SQLite WAL locally OR Neon Postgres), 6 coordination tables (`active_locks`, `job_events`, `quarantine_tickets`, `chapter_checkpoints`, `continuity_ledger`, `agent_handoffs`), `input_hash` caching, and artifact retention/diffs.
2. **Coding-Agent Control Plane (`.studio/` + `tools/mcp/learning_studio_mcp.py` + `studio_cli.py` + `.studio/hooks/`):** One shared registry for **Kilo, Aniket, Qoder, Researcher 2**, and any CLI/IDE agent. Each agent loads ONLY `NORTH-STAR.md` + 1 active skill + 1 contract via `get_mission_brief(mode)` - never all 16 specs at once.
3. **LLM Runtime Glue (`llm_runtime.py`):** Context Budget Packer, JSON/HTML Auto-Healer, `prompt_version`/`rubric_version` stamper, and provider RPM/TPM cooldown scheduler.
4. **Pipeline & Job Engine (`pipeline_runner.py` + `routers/factory_v2.py`):** Steps `0A..5E` + Step `2.5` Pilot Calibration, Pre-Index PDF Normalization, cooperative Stop/Pause/Resume, Zombie-Lock Reaper, Visual Fallback Scanner, and live ASGI SSE streaming to `<LiveAgentDock />`.
5. **Unified Quality Gate (`quality_gate.py`):** Single `run_gate_check()` orchestrating `step_critic`, `ai_question_registry`, `story_readiness`, `ai_judge`, `S-Transfer`, `P11`, and atomic 3-report bundles (`implementation`, `testing`, `validation`).

### 4.2 Three-Wave Build Plan (Fast Proof, Zero Stall)
- **Wave 1 (Core Backbone + 1-Subject Vertical Slice):** Build Modules 1-5 core (`migrate_legacy_to_db.py`, `.studio/` + MCP/CLI + hooks, `llm_runtime.py` packer/healer/cooldown, cooperative Cancel + Zombie Reaper, Step `2.5` Pilot Calibration, `story_builder.py` & `step_critic.py` fixes, `AC-STORY-06`, `NEEDS_CLEAN_REGEN`) and run **1 Golden Subject (`economy`) end-to-end from Step 0 to Step 5 PDF**.
- **Wave 2 (Trust Calibration & Owner Speed):** Run **Judge Calibration Suite (`5 great / 5 flawed`)**, **3-chapter Golden Canary**, **Chaos/Determinism/PDF spot-checks**, Claim-Lineage yellow highlighter, blind `S-Transfer` pack (from Researcher 2), and Exception-First Owner Diff UI (`Approve / Switch Mode / Regenerate Section`).
- **Wave 3 (Full Multi-Subject Scale & Optional Publishing Formats):** Scale across all 6+ subjects with `P11` cross-book consistency, cleanly regenerate the `27/28` legacy `phase-*` History chapters, and optionally add Semantic Book IR (interactive web reader, EPUB, flashcards).

---

## 5. Final Six Red-Team Production Safeguards (Closing the Last Blind Spots)

1. **Human-Edit Protection (`human_locked: true` + 3-Way Merge):** Any paragraph, SVG caption, or TOC heading manually edited by the Owner is stamped `human_locked: true`. Auto-repair (`4D`) or Step 3 re-runs can attach side-by-side suggestions but can **never** overwrite a `human_locked` block without explicit Owner approval.
2. **Declarative `book_profile.yaml` Gate Profiles (Step 0):** Expands `domain_profile` into declarative per-book rule toggles:
   - `exam_psc` (`competitive_exam`): syllabus gap check, Current Affairs binding (`2F`), PYQ `S-Transfer` test, `.exam_companion.html`.
   - `technical`: disables PYQ/CA gates; enables **Code-Snippet Execution Runner** (executes every code block in a sandbox so zero broken code ships) + library version pinning.
   - `general` (`general_nonfiction`): bibliography/citation formatting, narrative arc pacing, target-reader readability diagnostics.
   - `current_affairs`: dated diff banners + `linked_subjects` delta fan-out.
3. **Copyright, Plagiarism & Verbatim-Copy Guard (`3C` / `4C`):** Lightweight N-gram overlap scanner against Step 0 source chunks flagging long verbatim echoes (while exempting explicit blockquotes, constitutional articles, and statutory definitions) + automatic source attribution ledger.
4. **Strict Local Git/DB Separation from Live Drive Sync:** Active Git worktrees and `runtime/factory.db` stay strictly outside any live-synced Google Drive folder; only immutable source PDFs, explicit DB snapshots (`tools/db_snapshot_push.py`), and signed Step 5 release bundles sync via explicit scripts.
5. **Post-Release Errata & Edition Patching (`P15` / `v1.0 -> v1.1`):** Surgical patch flow targeting a single `chapter_id + block_id` for new Budgets, Supreme Court rulings, or typos: updates the block, re-runs local validation + `P11` consistency, increments edition version, and emits a changelog without rerunning the entire book.
6. **Secrets & API-Key Hygiene in Multi-Agent Hooks:** `pre_tool_use.py` and Git pre-commit scan every staged edit for `NEON_DATABASE_URL`, `.env` files, tokens, and API keys so secrets can never leak into Git or Drive across Kilo, Aniket, Qoder, or any coding agent.
