# Spec-Kit 003 - Doc 08: Multi-Agent Control Plane (Local MCP, Modular Skills, Slash Commands, Hooks & Live Event Bridge)

**Spec ID:** `003-unified-fast-architecture-and-audit`
**Status:** LOCAL SPECIFICATION (Zero Drive Writes Until Owner Approval)
**Zero-Dash Rule:** 0 `U+2013` (en-dash), 0 `U+2014` (em-dash). Plain ASCII `-` only.

---

## 1. Purpose: Zero-Drift Multi-Agent Orchestration

To allow external and internal agents (Kilo, Aniket, Qoder, Researcher 2, and other coding agents) to work in parallel on both **Book Production (`mode="book"`)** and **Webapp Engineering (`mode="webapp"`)** without path collisions, schema drift, forbidden dashes, or silent overwrites, the studio uses a 4-layer control plane anchored to one `.studio/` Shared Resource Registry and one local MCP server (`learning-studio-mcp`).

---

## 2. The Four-Layer Architecture

| Layer | Location | Exact Job in Studio | Drift / Bug Prevented |
| --- | --- | --- | --- |
| **1. Local MCP Server** | `tools/mcp/learning_studio_mcp.py` | Sole gateway for state reads/writes, locking, live events, artifact saves, and gate checks against `db_store.py` & Port `8089`. | Blocks random legacy folder writes, enforces single DB schema, blocks auto-accepting Owner gates, streams live progress to webapp. |
| **2. Modular Skills** | `.studio/skills/*.md` | Task-scoped playbooks loaded only for active mode: `book-craft.md`, `webapp-engineering.md`, `qa-and-judging.md`. | Keeps context sharp: book agents never touch React/SQL; webapp agents never invent new schemas or pedagogy rules. |
| **3. Slash Commands** | `.studio/commands/*.md` | Fixed entrypoints: `/work-book`, `/pilot-chapter`, `/work-webapp`, `/verify-all`. | Forces every run through the exact 5-step execution loop (orient -> lock -> execute -> gate-verify -> release). |
| **4. Automatic Hooks** | `.studio/hooks/pre_tool_use.py`, `post_tool_use.py` | Deterministic guardrails around every edit/write tool call. | Rejects `U+2013`/`U+2014` dashes, rejects banned `.phase-*` tokens, blocks edits to frozen TOCs or Owner sign-off flags, emits heartbeats. |

---

## 3. Canonical `.studio/` Shared Resource Registry Layout

```text
.studio/
  NORTH-STAR.md                         # 1-page immutable end-goal anchor (read in BOTH modes)
  skills/
    book-craft.md                       # Bookstawa + History Connect + Alif Laila + 6 goal-led modes + TEACHING-STANDARD-02
    webapp-engineering.md               # FastAPI v2, SQLite/Neon db_store, React SSE, #FAF8F5/#1E293B palette
    qa-and-judging.md                   # ai_question_registry, step_critic, ai_judge, S-Transfer, 3-report bundles
  pedagogy/
    storytelling_modes.json             # 6 goal-led modes + 4 domain_profile routing rules
    topic_goal_charter.schema.json      # Learner puzzle, outcomes, misconceptions, evidence obligations
  contracts/
    api_v2_openapi.json                 # Single API v2 contract (prevents UI calling missing routes)
    state_schema.json                   # Single monotonic pipeline state schema
    ui_and_event_schema.json            # SSE event payload, palette tokens, component contracts
  hooks/
    pre_tool_use.py                     # Blocks bad dashes, phase-* tokens, frozen TOC / Owner-gate mutations
    post_tool_use.py                    # Emits heartbeat event to POST /api/v2/jobs/events after every edit
  specs/
    active_spec.md                      # Pointer to .specify/specs/003-unified-fast-architecture-and-audit/
.kilorules, .studio/commands/
  commands/
    work-book.md                        # /work-book <slug> <substep>
    pilot-chapter.md                    # /pilot-chapter <slug>
    work-webapp.md                      # /work-webapp <spec-id>
    verify-all.md                       # /verify-all <slug>
tools/mcp/
  learning_studio_mcp.py                # Local Python MCP server wrapping db_store.py + Port 8089 API
```

---

## 4. `learning-studio-mcp` Tool Contract (10 Focused Tools)

All external agents read/write studio state exclusively through these 10 MCP tools:

1. `get_mission_brief(mode: "book" | "webapp", subject?: str, spec_id?: str)`
   - Returns `NORTH-STAR.md`, mode-scoped skill + contracts, active DB status, locked `style_fingerprint.json` (in book mode), and current Owner gate state.
2. `claim_lock(resource_id: str, agent_name: str, ttl_seconds: int = 900)`
   - Acquires a row in `job_locks` / `active_locks` (e.g. `book:economy:step3:ch04` or `code:step1/service.py`). Returns `{ acquired: false, owner, expires_at }` on conflict instead of silently overwriting.
3. `release_lock(resource_id: str, agent_name: str)`
   - Releases the lock cleanly on completion or cancellation.
4. `open_live_job(agent_name: str, mode: "book" | "webapp", subject: str, step: str, substep: str, total_items?: int)`
   - Creates a `jobs` row and emits the opening `job_events` record so `<LiveAgentDock />` lights up immediately.
5. `emit_live_event(job_id: str, status: str, progress_pct: int, message: str, substep?: str, current_item?: int, artifact_url?: str)`
   - Writes directly to `job_events` (and/or posts to `POST /api/v2/jobs/events`) for instant SSE streaming to `<SubstepPipelineTrack />` and `<LiveAgentDock />`.
6. `get_style_fingerprint(subject: str)`
   - Returns the Owner-locked Step 2.5 `style_fingerprint.json` and `continuity_ledger.json` for consistent voice/depth across 80-120 chapters.
7. `get_step2_claims(subject: str, toc_node_id: str)`
   - Returns authoritative Step 2 `claim_id` records and as-of dates for claim-level lineage binding.
8. `save_artifact(subject: str, step: str, relative_path: str, content: str, agent_name: str)`
   - Enforces per-`<slug>` path isolation, runs deterministic zero-dash + banned-token + schema hygiene BEFORE writing, and records SHA-256 provenance.
9. `run_gate_check(mode: "book" | "webapp", subject?: str, step?: str)`
   - In `book` mode: runs inline gates + `step_critic` / `run_all` / `quality_evaluator` and atomically writes the 3-report bundle via `db_store.record_step_bundle()`.
   - In `webapp` mode: runs `test_api_ui_contract.py` + `pytest` + frontend build check.
10. `request_owner_gate(subject: str, gate_name: "pilot_calibration" | "step0_accept" | "step1_accept_toc" | "step5_signoff", digest_payload: dict)`
    - Sets gate strictly to `PENDING_M4_REVIEW` (never auto-accepts), persists the Tier 3 Owner Quality Risk Digest, and emits an `AWAITING_OWNER_APPROVAL` SSE alert to the webapp.

---

## 5. Live Webapp Event-Bus Bridge (`localhost:8089`)

External terminal agents (Kilo, Aniket, Qoder, Researcher 2) stream live progress into the webapp with zero browser embedding:
1. FastAPI Port `8089` exposes `POST /api/v2/jobs/events` (writing to `job_events` in the active SQLite/Neon DB).
2. Both `learning-studio-mcp` (`emit_live_event`) and `.studio/hooks/post_tool_use.py` emit compact JSON events:
   ```json
   {
     "job_id": "job_20261211_kilo_eco_3c",
     "agent": "kilo",
     "mode": "book",
     "subject": "economy",
     "step": "step3",
     "substep": "3C",
     "status": "RUNNING",
     "progress_pct": 42,
     "message": "Drafting Chapter 4 with Misconception-First mode",
     "artifact_url": "/api/v2/subjects/economy/artifacts/step3/ch04.html"
   }
   ```
3. `GET /api/v2/events/stream` (global SSE) and `GET /api/v2/jobs/{job_id}/stream` push events immediately to `<LiveAgentDock />` and `<SubstepPipelineTrack />` (throttled to `<= 4 renders/sec`).

---

## 6. Deterministic Pre/PostToolUse Hook Guardrails

- **`pre_tool_use.py` (Hard Block Before Write):**
  - Rejects any file content containing `U+2013` (en-dash) or `U+2014` (em-dash).
  - Rejects banned `.phase-trigger`, `.phase-mech`, `.phase-mechanism`, `.phase-outcome`, `.phase-trap` tokens in book artifacts.
  - Rejects writes to global legacy paths (`runtime/step2/subject/our_data.json`, `runtime/step3/chapters/`, `runtime/step4/book.html`) lacking `<slug>` isolation.
  - Rejects programmatic mutations setting `is_accepted_toc = true` or `owner_gates.status = 'ACCEPTED'` without an explicit Owner UI signature.
- **`post_tool_use.py` (Heartbeat & Telemetry):**
  - Refreshes `jobs.heartbeat_at` (preventing false `INTERRUPTED` zombie detection) and emits a lightweight progress event to `POST /api/v2/jobs/events`.

---

## 7. Standard 5-Step Execution Loop (Enforced by Slash Commands)

Every slash command (`/work-book`, `/pilot-chapter`, `/work-webapp`, `/verify-all`) enforces:
1. **Boot & Orient:** Call `get_mission_brief(mode)` via MCP.
2. **Claim Lock & Open Job:** Call `claim_lock(resource_id, agent)` + `open_live_job(...)`.
3. **Execute with Skill + Hooks:** Load only the active skill; hooks guard every edit.
4. **Automated Gate Check:** Call `run_gate_check(...)` (atomic 3-report bundle or API/test/build check).
5. **Release Lock & Stop at Owner Gates:** Call `release_lock(...)`; if an Owner gate is reached, call `request_owner_gate(...)` and pause with `AWAITING_OWNER_APPROVAL`.

---

## 8. Vendor-Neutral Coding Agents (Kilo, Aniket, Qoder, Researcher 2): CLI Parity, Journey Gaps & Webapp-Dev Mode

Nothing in `.studio/` is locked to a single vendor. Every coding agent (Kilo, Aniket, Qoder, Researcher 2, Cursor, or any CLI/IDE agent) plugs into the exact same backbone via:
- **Thin Vendor Adapters:** `AGENTS.md`, `.kilorules`, `.kilorules, .studio/commands/`, and `.cursor/` all point to `.studio/NORTH-STAR.md` and `.studio/skills/`.
- **1-to-1 MCP + CLI Parity:** Every tool in `tools/mcp/learning_studio_mcp.py` has an identical CLI command in `python -m studio_cli` (`get_mission_brief`, `claim_lock`, `release_lock`, `emit_event`, `create_quarantine_ticket`, `save_checkpoint`, `run_gate_check`, `record_handoff`, `request_owner_gate`).
- **Six Coordination Tables in `db_store`:** `active_locks`, `job_events`, `quarantine_tickets`, `chapter_checkpoints`, `continuity_ledger`, and `agent_handoffs`.

### 8.1 Coding Agent Journey Across Steps 0 to 5 & Handoff Gaps Closed
| Step & Substeps | Intended Coding Agent Journey | Exact Handoff Gaps Closed by `.studio/` + `db_store` |
| --- | --- | --- |
| **Step 0 (`0A..0F`)** | Scan -> extract -> hash/index -> cross-link -> quarantine bad files -> 3 reports | Adds structured `quarantine_tickets` DB handoff (e.g. encrypted `Vision_2021_Modern_History.pdf`) and single-book **Delta Re-Index** (register 1 new `.md` without full rescan). |
| **Step 1 (`1A..1G`)** | Extract TOC -> filter noise -> build `skeleton` + `story.json` -> coverage -> gap research (`1E`) -> 3 reports -> manual Owner Accept (`1G`) | Closes `1E -> 0C` auto-registration + delta `1A..1D` rebuild; defaults UI to `story.json` + TOC diff; enforces hard **Frozen-TOC Lock** after Owner Accept. |
| **Step 2 (`2A..2G`)** | Verify frozen TOC -> extract claims -> strip front-matter -> place claims -> triage orphans -> bind `ca_01..06` -> 3 reports | Adds pauseable **Orphan Triage Queue** when placement `< 90%` (e.g. `economy` `83.0%`) and wires `compute_dirty_units()` so 1 CA edit only passes dirty chapter IDs to Step 3. |
| **Step 2.5 (New)** | Generate 2 pilot chapters -> run `ai_judge` -> Owner split preview -> lock `style_fingerprint.json` | Stops agents from burning model quota on 80-120 chapters before tone, storytelling mode, and visual density are calibrated and locked. |
| **Step 3 (`3A..3G`)** | Context packet -> Pass-1 prose -> verify citations/zero-dash/banned tokens -> plan visuals -> curation -> checkpoint -> 3 reports | Adds per-chapter locking (`active_locks`) + shared `continuity_ledger` (so Kilo Ch 1-30 and another coding agent Ch 31-60 never drift or collide), `chapter_checkpoints` resume (resume at Ch 48 after Ch 47 rate limit), and `/api/step3/ai-action`. |
| **Step 4 (`4A..4F`)** | Sanitize SVGs + `.twin.html` -> visual curation -> `step_critic` + `ai_question_registry` + `ai_judge` + `P11` -> targeted repair (`4D`) -> visual/palette preflight (`4E`) -> 3 reports | Replaces 5 static advisory stubs in `step_critic.py`; enforces max-2-retry circuit breaker -> Owner Triage Queue; adds headless Chromium preflight (`#FAF8F5`/`#1E293B`, SVG overlap, clipped tables). |
| **Step 5 (`5A..5E`)** | Freeze SHA-256 manifest -> verify zero dirty/stale/legacy chapters -> manual Owner Sign-Off -> export + DB push -> 3 reports | Adds automatic cross-step staleness cascade (`PENDING_RE_SIGNOFF` on any upstream Step 0/3 edit) and hard **Legacy-Template Quarantine** blocking `phase-*` chapters (`27/28` legacy History chapters). |

### 8.2 Four Extra Safeguards When Coding Agents Edit the Webapp Itself (`mode="webapp"`)
1. **Per-Agent Git Branch / Worktree Isolation:** Each coding agent (Kilo, Aniket, Qoder, Researcher 2) works in its own git branch/worktree with a single merge gate - never directly in a synced Drive folder (eliminating `skeleton_builder (1).py`, `(2).py`, and duplicate `.planning/` folders).
2. **Frontend-Backend Route Parity Gate:** Automated CI check (`test_api_ui_contract.py`) compares every UI fetch call against `.studio/contracts/api_v2_openapi.json` so missing routes (`/api/step0/amend-subject`, `/api/step3/ai-action`) fail before merge.
3. **Structured Agent-to-Agent Handoff (`agent_handoffs` Table):** When one coding agent finishes 70% of a task and another picks up, `record_handoff` stores files touched, tests passed, open blockers, and released locks so the next agent resumes with zero rediscovery.
4. **Dual-Mode `<LiveAgentDock />`:** Supports both `mode="book"` (chapters, critic scores, model router telemetry) and `mode="webapp"` (active coding agent, git branch, substep, pytest/build status, route parity status) on `localhost:8089`.
