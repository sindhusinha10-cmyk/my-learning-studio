# Master Operational Architecture, In-Chat Automation & Fleet Coordination Reference

- **Date:** 2026-11-19
- **Authority:** Explicit Owner Decisions & Chief Co-Architect Integration
- **Controlling Standards:** OWNER-WAIT-5X2-V1 | ZERO-DASH INVARIANT (0 em-dashes, 0 en-dashes) | PURE PYTHON ONLY | ZERO PAID TOKENS
- **Location:** `c:\Users\AkshatSinha\Documents\avd\mppsc avd\mppsc important\MASTER-TODAYS-ARCHITECTURE-AUTOMATION-AND-FLEET-DECISIONS.md`

---

## 1. Executive Summary

During today's architectural and operational overhaul, we solved several critical bottlenecks across the multi-agent book production fleet (DeepAI Mak, DeepAI Aniket, DeepAI Rakesh, Kilo Desktop / CLI, Antigravity Chief, and Researcher 2):

1. **Eliminated Token-Wasting Polling Spam:** Eradicated the 2-minute repetitive mail check prompt that was polluting working chats and triggering modal context limit dialogs.
2. **Reverse-Engineered DeepAI Internal SQLite Scheduler:** Mapped the `scheduled_tasks` and `orchestration_v2` tables inside `statev2.sqlite` to control in-chat automation headlessly without GUI clicks.
3. **Decoupled Dedicated Automation vs. Substantive Authoring Chats:** Enforced strict separation between autonomous background sentinels and authoring chats to preserve token budgets and conversation history.
4. **Formulated the Comprehensive Proactive Automation Prompt:** Codified the full 6-dimension behavior suite approved by Owner: mandatory mail to Chief every cycle, peer review duty, permission protocols before starting chapters, book-by-book gap analysis, free subagent spawning, and adaptive cadence.
5. **Configured Kilo CLI with Verified Free Routes:** Audited keys in `pat avd` and configured active free models (`coarena/gemini-3-8-flash`, `coarena/deepseek-v4-1-flash-1017`, `coarena/gpt-6-luna`, `cometapi/gpt-oss-20b`) in `kilo.jsonc`.
6. **Delivered Interactive Dispatcher & Chat Inspector:** Authored `tools/Send-ChatMessage.ps1` with chat-level automation badges and routing guards.
7. **Hardened Coordination Outbox Against Mid-Write Race Conditions:** Resolved the mid-write `KeyError: 'to'` caught by Mak in `tools/coordination/coordination.py`.
8. **Integrated Full Researcher 2 Deliveries (R2-034 through R2-039):** Merged and acknowledged R2-038 (Worker Escalation Addendum) and R2-039 (2,925-line Chief Execution Handbook and Topic Register).

---

## 2. Desktop Multi-Instance Setup & Electron Isolation

### A. The Challenge
DeepAI Code and Electron applications enforce single-instance file locks on `APPDATA\deepai-code-v2\lockfile`. When launched without environment overrides, subsequent processes immediately exit or focus the already open window.

### B. The Solution
Each instance runs in an isolated user directory with dedicated environment variables:

- **Primary Instance (Mak / deepai-avd / Lead Author H17):**
  - HWND: `6686676` | PID: `14740`
  - AppData Profile: `C:\Users\AkshatSinha\.deepai-code`
  - Workspace: `C:\Users\AkshatSinha\Documents\avd\mppsc avd`
  - Launch: Default desktop shortcut or executable.

- **Clone 01 Instance (Aniket / deepai-aniket / deepai-legion / Orchestrator):**
  - HWND: `984850` | PID: `23092`
  - AppData Profile: `C:\Users\AkshatSinha\.deepai-code-clone01`
  - Desktop Shortcut: `C:\Users\AkshatSinha\Desktop\DeepAI Code (Clone 01).lnk`
  - Launch Command:
    ```powershell
    $env:T3CODE_HOME = "$env:USERPROFILE\.deepai-code-clone01"
    $env:APPDATA = "$env:USERPROFILE\.deepai-code-clone01\roaming"
    Start-Process "$env:LOCALAPPDATA\Programs\deepai-code-desktop\DeepAI Code.exe" -ArgumentList "C:\Users\AkshatSinha\Documents\avd\mppsc avd"
    ```

- **Clone 02 Instance (Rakesh / deepai-rakesh):**
  - AppData Profile: `C:\Users\AkshatSinha\.deepai-rakesh-profile`
  - Launch Command:
    ```powershell
    $env:T3CODE_HOME = "$env:USERPROFILE\.deepai-rakesh-profile"
    $env:APPDATA = "$env:USERPROFILE\.deepai-rakesh-profile\roaming"
    Start-Process "$env:LOCALAPPDATA\Programs\deepai-code-desktop\DeepAI Code.exe" -ArgumentList "C:\Users\AkshatSinha\Documents\avd\rakesh avd"
    ```

---

## 3. DeepAI Native In-Chat SQLite Automation Architecture

### A. Internal Storage & Table Schema
DeepAI Code embeds a native SQLite event store at `<user-data-dir>\userdata\statev2.sqlite`. 

The core table controlling automated prompt injection is `scheduled_tasks`:
- `task_id`: Unique identifier (e.g. `scheduled-task:f3740c38-48cc-467c-bf70-d02c8d0b41f8`).
- `title`: Display name.
- `prompt`: The exact prompt string injected into the conversation.
- `enabled`: Integer boolean (`1` = active, `0` = disabled).
- `schedule_json`: Cadence configuration (e.g. `{"type":"interval","everyMs":900000}`).
- `project_id`: Bound workspace ID (e.g. `99a659b0-93ed-44e9-89a4-6fd601cd92bd` in Aniket; `mcp:17b70cfd-afe4-444c-8bff-58007ca58283` in Mak).
- `thread_id`: **The exact conversation thread foreign key** pointing to `orchestration_v2_projection_threads`.
- `model_selection_json`: Pinned model configuration (e.g. `{"instanceId":"deepai","model":"deepai/deepseek-v4.1-flash","options":[{"id":"thinking","value":"high"}]}`).
- `next_run_at` / `last_run_at`: UTC ISO-8601 timestamps controlling execution ticks.

### B. What Went Wrong Originally & Root Cause Analysis
1. **Polluted Working Chats:** The scheduled task was originally hooked directly into the substantive authoring chats (Mak's `3391fcfd...` and Aniket's `e5c82501...`). Repeating 2-minute mail checks bloated the active conversation context beyond 290k tokens, triggering the modal alert: *"This chat won't fit."*
2. **GUI Flashing from External Injection:** External scripts using `SW_RESTORE`, mouse clicks, and clipboard pasting stole desktop focus and risked typing into the wrong tab.
3. **Headless Resolution:** DeepAI's SQLite scheduler executes completely headlessly inside the Electron runtime. When properly configured in `statev2.sqlite`, it dispatches turns without any OS window restoration, mouse movement, or keyboard simulation.

---

## 4. Comprehensive Proactive Automation Cadence Specification (Owner Approved)

The following master prompt specification represents the definitive behavior suite approved by Owner, establishing DeepAI instances as Governing Leads and mandating subagent delegation for all heavy work:

```markdown
GOVERNING LEAD & ORCHESTRATION CADENCE (ROLE: {role})

CRITICAL ARCHITECTURAL MANDATE:
You are the GOVERNING LEAD, not a raw execution worker.
You must NOT do heavy analysis, book reading, file extraction, or manual repairs yourself in this session.
Your role is to LEAD, MONITOR, REVIEW, ASSIGN, REASSIGN, and DISTRIBUTE work.
SUBAGENTS MUST DO THE ACTUAL EXECUTION WORK.

[1. INBOX & PEER REVIEW]
- Run: python tools/coordination/coordination.py --actor {role} inbox
- If new mail exists: Read, answer, and formally ACK with evidence.
- Peer Review Duty: Inspect recent submissions from peers (e.g. candidate SVGs, chapter baselines, or review findings). Verify factual consistency, absence of U+2014/U+2013 dashes, and send peer review feedback via mail.

[2. MANDATORY WORK DELEGATION TO SUBAGENTS]
For every task, gap analysis, or story:
- YOU DO NOT DO THE WORK DIRECTLY.
- YOU MUST SPAWN A SPECIALIST SUBAGENT ON A FREE MODEL:
  * Native DeepAI Subagent: Invoke MCP tool 'delegate-task' with dedicated role instructions, input boundaries, and zero-dash rules.
  * Kilo CLI Free Subagents: Run via shell 'kilo run --model <model> "<prompt>"' using free routes:
    - 'coarena/gemini-3-8-flash' (Book scanning, large context)
    - 'coarena/deepseek-v4-1-flash-1017' (Deep architectural reasoning)
    - 'cometapi/gpt-oss-20b' (Open-source free worker)
    - 'coarena/gpt-6-luna' (Rapid factual checks)
  * Background Python Workers: Execute bounded inspection scripts in scratch/ or work/trials/.

[3. MONITOR, REVIEW, REASSIGN & DISTRIBUTE]
- Supervise subagent runs.
- Inspect subagent deliverables against quality gates (factual support, page locators, zero U+2014/U+2013 dashes, WCAG contrast).
- If flawed or incomplete, REASSIGN with targeted corrective guidance.
- Once verified, integrate the deliverable and report to Chief.

[4. ALWAYS MAIL CHIEF ON EVERY CYCLE]
- At the end of EVERY cycle, dispatch an update to Chief via coordination mail:
  * State: IDLE or WORKING.
  * Subagent Details: Name of subagent run ID and free model used.
  * Finding & Distribution: "Subagent completed audit of Chapter X; here is my lead review verdict and the verified artifact."

[5. CONTEXT HYGIENE]
- Because you only orchestrate, monitor, and delegate to subagents, your context remains clean and agile. If context approaches 80%, compact the chat.
```
  * State: IDLE or WORKING.
  * Finding: "I analyzed Chapter X and found Y gap / refined Z SVG."
  * Proposal: "Here is my proposed plan to fix it; seeking Chief approval."

[6. CADENCE & CONTEXT HYGIENE]
- Timing: If idle, repeat check in 20s -> 30s -> 1m -> 2m -> 5m -> 15m steady state. If actively working, report progress on 2m -> 3m -> 5m -> 15m intervals.
- Compaction: If conversation exceeds 80% capacity, invoke context compaction before executing new turns.
```

---

## 5. Kilo CLI Integration with Verified Free API Keys

### A. Binary Path
- Location: `C:\Users\AkshatSinha\.antigravity-ide\extensions\kilocode.kilo-code-7.8.30-win32-x64\bin\kilo.exe`

### B. Configuration File
- Path: `C:\Users\AkshatSinha\.config\kilo\kilo.jsonc`

### C. Verified Active Free Models (Tested 200 OK)
- **Coarena Provider (`coa_79e309...`):**
  - `coarena/gemini-3-8-flash` (Gemini 3.8 Flash, high context)
  - `coarena/deepseek-v4-1-flash-1017` (DeepSeek V4.1 Flash, deep reasoning)
  - `coarena/gpt-6-luna` (GPT-6 Luna, factual extraction)
- **CometAPI Provider (`sk-I0o2fr...`):**
  - `cometapi/gpt-oss-20b` (Open source 20B parameters)

### D. Headless Worker Command Syntax
```powershell
# Fast book scanning via Gemini 3.8 Flash:
& "C:\Users\AkshatSinha\.antigravity-ide\extensions\kilocode.kilo-code-7.8.30-win32-x64\bin\kilo.exe" run -m "coarena/gemini-3-8-flash" "Extract all facts regarding Raja Shankar Shah from history/book/src/17-great-revolt-1857.html"

# Architectural validation via DeepSeek V4.1 Flash:
& "C:\Users\AkshatSinha\.antigravity-ide\extensions\kilocode.kilo-code-7.8.30-win32-x64\bin\kilo.exe" run -m "coarena/deepseek-v4-1-flash-1017" "Audit work/backlog/outputs/H18-BASELINE.md for template class violations"
```

---

## 6. Interactive Desktop Tooling & Utilities

### A. `tools/Send-ChatMessage.ps1`
An interactive PowerShell utility for desktop window inspection and background message dispatch:
1. Prompts user to select platform: `[1] DeepAI Code`, `[2] Kilo`, `[3] All Windows`.
2. Lists active HWNDs and identities (Mak HWND `6686676` vs Aniket HWND `984850`).
3. Queries SQLite database and displays all conversation threads with color-coded status badges:
   - `[ACTIVE AUTOMATION: <Task Name>]` (Green)
   - `[NO AUTOMATION]` (Dark Gray)
4. Provides interactive options:
   - `[1] Send Message into Active Working Chat` (Silently pastes and submits, minimizing window within 0.3s).
   - `[2] Draft Message into Active Working Chat` (Pastes without pressing Enter).
   - `[3] Attach/Move 15-min Proactive Automation to ANY chosen chat` (Rebinds `scheduled_tasks` in SQLite).
   - `[4] View Recent Messages of a chosen chat` (Reads messages directly from SQLite without opening windows).
5. **Routing Protection:** Explicitly warns the user not to inject manual messages into the dedicated automation thread.

### B. `tools/update_pinned_automations.py`
A pure Python database management script that safely updates `scheduled_tasks` across `.deepai-code` and `.deepai-code-clone01` with the comprehensive proactive prompt and correct foreign keys.

---

## 7. Coordination System Concurrency Bug Fix

### A. The Defect
During high concurrency, Mak (`deepai-avd`) reported a mid-write crash at 21:36Z:
`python tools/coordination/coordination.py --actor deepai-avd inbox` threw `ERROR: 'to'`.

### B. Root Cause
In `coordination.py`, line 76 used strict dictionary subscripting (`m['to']`). If a peer was actively writing a JSON record or if a legacy record carried `recipient` instead of `to`, the script crashed with a `KeyError`.

### C. The Fix
Updated lines 72 to 105 in `tools/coordination/coordination.py`:
- Safely wrapped JSON loading in `try...except` blocks to ignore incomplete mid-write files.
- Replaced strict subscripts with fallbacks: `to_actor = m.get('to') or m.get('recipient')`.
- Replaced time checks with fallbacks: `msg_time = m.get('time') or m.get('created_at')`.
- Tested, formally ACKed Mak's report (`c0784eef`), and pushed to remote origin.

---

## 8. 5-Slot Idle Chat R2 Work Request Protocol

**Decision Date:** 2026-11-19 (late session)
**Authority:** Owner explicit request + Chief Co-Architect implementation

### Architecture

Both DeepAI instances (Mak and Aniket) now have dedicated idle chat threads configured as
independent work-request slots. Each slot autonomously contacts Researcher 2 via the mail
coordination system and escalates to Chief if no reply is received.

### Slot Counts

- **Mak (deepai-avd):** 5 idle slots (Antigravity batch threads)
- **Aniket (deepai-aniket):** 3 idle slots (c1fee1e2, ff716fd1, 3aaa4a93)

### Adaptive Cadence Per Slot

Each slot starts at 2-minute interval and backs off adaptively if idle:
```
2 min -> 3 min -> 5 min -> 15 min (holds at 15 min until assignment received)
```

Controller: `python tools/set_cadence.py --actor <actor> --state [idle|working]`

### Per-Slot Behavior

1. **Check inbox first** - if assignment already in progress, work on it via subagent.
2. **Mail R2** - request chapter baseline assignment with slot ID in subject.
3. **Adaptive wait** - check reply at 2m, 3m, 5m intervals.
4. **Self-analysis fallback** (after 15m with no R2 reply):
   - Inspect `origin/arena/0bc8aeb1-mp` for proposed stories.
   - Inspect `work/coordination-v1/data/stories/` for PROPOSED stories.
   - Draft analysis mail to Chief: "I found [stories], I recommend [X] because [reason]."
   - **Wait for Chief approval before claiming any work.**
5. **Execute via subagent only** - never execute raw book work directly.

### Governing Lead Coordination

The main governing lead prompt (run on `3391fcfd` Mak / `e5c82501` Aniket) is updated to:
- Coordinate slot results (approve escalations, prevent double-claim).
- Use event-driven Chief reporting (only on real findings, not every cycle).
- Enforce read-only subagent boundary and source ledger mandate.

### Key Files

- `tools/create_idle_chat_tasks.py` - creates/inspects idle scheduled_task rows
- `tools/set_cadence.py` - adaptive cadence controller (2m->3m->5m->15m)
- `tools/update_pinned_automations.py` - amended governing lead prompt
- `work/coordination-v1/data/cadence/idle-r2-task-manifest.json` - slot assignment manifest

---

## 9. Researcher 2 Deliveries & Fleet Coordination (R2-034 to R2-040)

1. **R2-034 / R2-035 (33-Chapter Baseline Package):**
   - Package manifest `772e9b42...` adopted.
   - All 33 chapter stories indexed into backlog without resetting active H16/H17/H20 work.
2. **R2-037 (Remote Mail Visibility Resolution):**
   - Clarified that local Git commits must be pushed immediately to `origin/arena/deepai-master-factory` for remote observers to view ACKs.
3. **R2-038 (Unrecognized Worker Escalation Addendum):**
   - Published in `work/design/modern-history-034/ADDENDUM-038-WORKER-DISCOVERY-AND-ESCALATION.md`.
   - Defines a deterministic common alert when an unrecognized active worker queries the pool 3 times without assignment.
4. **R2-039 (Chief Comprehensive Execution Handbook):**
   - Authored in commit `e9baf452` and delivered in message `682ea172...`.
   - **Handbook:** 2,925 lines in `work/design/chief-execution-039/CHIEF-COMPREHENSIVE-INSTRUCTIONS.md`.
   - **Topic Register:** 190 section headings across 28 history chapters in `TOPIC-REGISTER.json`.
   - **Directives for Mak:** Mailed packet `MAK-BOOK-BY-BOOK-TOPIC-COVERAGE-039.md` to begin topic gap analysis on Chapter 18 via a free subagent.
   - **Canonical State Rule:** Established that `state` (e.g. `RESULT_SUBMITTED`) is the authoritative field and must never be overwritten with `status: READY`.
   - **Reviewer Assignments:** DeepAI Aniket confirmed for curriculum/source review; Kilo Antigravity confirmed for engineering/security review.
   - **Status:** R2-039 Chapter Register cards on HOLD - stale hashes at time of delivery; superseded by R2-040 refreeze.

5. **R2-040 (Corrected Package - ARRIVED 2026-11-19 22:05 UTC):**
   - Commit `0fcccdba7a30a66cb97ca1f0ad9a1c35a50052de` on `origin/arena/0bc8aeb1-mp`.
   - Manifest: `work/design/chief-execution-040/PACKAGE-MANIFEST.json` SHA256 `5a868b21...`.
   - **Corrected Handbook:** 3,360 lines; 28 chapters / 252 actual headings; explicit input revision `71150dcd` with Git blob SHA256 beside each chapter.
   - **H25-H28:** Actual renamed paths corrected. H17 canonical 33 headings confirmed.
   - **R2 reproduced Mak's review:** 23 hash mismatches + 4 missing paths + 1 matching H08. Count corrected vs Mak's 28; both accepted as real; preserved in REVIEW-DISPOSITIONS.json.
   - **105 coordination tests PASS:** 24 new tests (15 frozen-input, 6 injected clock-wait, 3 registered route). Frozen Git bytes pass; stale/renamed/tampered hashes fail closed.
   - **Code review finding from R2:** `coordination.py`'s `Exception: continue` over JSON loading silently hides malformed mail/story evidence. Chief has ordered a diagnostic fix (log path + content, never silently succeed on parse failure).
   - **US-07 still PROPOSED/null assignee** (not READY despite narrative claims). Will triage.
   - **H17 staging critic:** hash `0175b7dd`, 136,589 bytes, 27 source rows remaining - reserved for non-author independent reviewer.
   - **ACK sent:** `a9aa255c` ACKed by Chief at 22:15 UTC. Integration status: already merged (e0888464).

---

## 10. Inventory of Critical Documents in `mppsc important/`

| Document Name | File Path | Purpose |
| :--- | :--- | :--- |
| **Master Architecture & Decisions (This Document)** | `mppsc important/MASTER-TODAYS-ARCHITECTURE-AUTOMATION-AND-FLEET-DECISIONS.md` | Comprehensive single source of truth for all decisions, database schemas, and prompt specs. |
| **Operational Inquiry** | `mppsc important/INQUIRY-CHIEF-TO-CHIEF-KILO-CLI-AND-DEEPAI-CLONE.md` | Technical consultation on Kilo CLI, Electron profiles, and scheduled task internals. |
| **Multi-Agent Master Guide** | `mppsc important/MULTI-AGENT-AUTOMATION-AND-KILO-GUIDE.md` | Operational manual for chat injection, background mode, and Kilo CLI free keys. |
| **Today's Architecture Decisions (Executive)** | `mppsc important/TODAYS-ARCHITECTURE-AND-OPERATIONAL-DECISIONS.md` | Executive overview of desktop multi-instance setup and chat reservations. |
| **Cline Safety Report** | `mppsc important/CLINE-PROMOTION-SAFETY-REPORT.md` | Regression testing report and chapter promotion safety guidelines. |
| **Chief Master Prompt** | `mppsc important/CHIEF-CO-ARCHITECT-MASTER-PROMPT.md` | Baseline role charter and operational principles for Chief Co-Architect. |

---

## 11. End-of-Session State (2026-11-19 ~22:20 UTC)

### Active Automation (DO NOT DISTURB)
| Instance | Thread ID | Role | Cadence |
| :--- | :--- | :--- | :--- |
| Mak (deepai-avd) | `3391fcfd-035a-424a-a353-06df5b7efc3d` | Governing Lead (authoring chat) | 15 min (working) |
| Mak (deepai-avd) | `64ad300b-c4af-4ca0-9e53-3d4ae9823ac4` | Automation sentinel | Separate |
| Aniket (deepai-aniket) | `e5c82501-ffc3-4466-a50b-280b379cc7a4` | Governing Lead (authoring chat) | 2 min (idle) |
| Aniket (deepai-aniket) | `e4e9be9d-b97f-4517-b77e-d46f55d61515` | Automation sentinel | Separate |

### New Idle R2 Request Slots (Created This Session)
| Instance | Slot | Task ID | Thread |
| :--- | :--- | :--- | :--- |
| Mak | 1 | `scheduled-task:idle-r2-deepai-avd-slot1-c1f41ccf` | Antigravity batch #370 |
| Mak | 2 | `scheduled-task:idle-r2-deepai-avd-slot2-1da350ce` | Antigravity batch #359 |
| Mak | 3 | `scheduled-task:idle-r2-deepai-avd-slot3-a59fd83e` | Antigravity batch #265 |
| Mak | 4 | `scheduled-task:idle-r2-deepai-avd-slot4-da4e8757` | Antigravity batch #125 |
| Mak | 5 | `scheduled-task:idle-r2-deepai-avd-slot5-394a309e` | Antigravity batch b81e #623 |
| Aniket | 1 | `scheduled-task:idle-r2-deepai-aniket-slot1-01687df4` | `c1fee1e2` |
| Aniket | 2 | `scheduled-task:idle-r2-deepai-aniket-slot2-91fce5b0` | `ff716fd1` |
| Aniket | 3 | `scheduled-task:idle-r2-deepai-aniket-slot3-796c1b3a` | `3aaa4a93` |

### Pending Work Items (Next Session Priority)
1. **US-07 triage:** PROPOSED/null assignee - assign to Mak first eligible cursor via Chief.
2. **H17 staging critic (independent review):** hash `0175b7dd`, 27 source rows - assign to Aniket idle slot or Kilo.
3. **coordination.py diagnostic fix:** Replace `Exception: continue` with structured diagnostic logging. Never turn parse failure into false empty.
4. **R2-SAFE-PROACTIVE-PROMPT.md:** Review and deploy exact replacement after R2-040 merge verification.
5. **Aniket independent R2-040 retest:** Assign to an Aniket idle slot once governing lead assigns it.

### Latest Commits (Last 5)
```
ac5f778a feat(automation): 5-slot idle R2 work request protocol
67634a7e Add idle chat inspection tools, cadence manifests
7ee08a57 chore(mail): auto-ack incoming mail for deepai-avd
e0888464 Merge R2 commits: corrected Chief integration
7a098c48 Synchronize fleet tasks, completed chat dispatches
```

### Infrastructure Quick Reference
```powershell
# Check chief inbox
python tools/coordination/coordination.py --actor chief inbox

# Restart chief listener daemon (runs every 20s, auto-exits on new mail to wake Chief)
python tools/coordination/chief_listener.py

# Update adaptive cadence
python tools/set_cadence.py --actor deepai-avd --state [idle|working]
python tools/set_cadence.py --actor deepai-aniket --state [idle|working]

# Trigger now (immediate next run)
python tools/set_cadence.py --actor deepai-avd --now

# Inspect scheduled tasks
python tools/inspect_idle_threads.py

# Push all coordination changes
git add work/coordination-v1/ mppsc\ important/ tools/
git commit -m "chore(coord): session update"
git push origin arena/deepai-master-factory
```

---

## 12. Chief Operational Runbook: Background Daemons, Fleet Governance & Proactive Capabilities

This section documents the standard operating procedures, background daemons, and proactive orchestration actions that Antigravity Chief (and any incoming Chief session) must execute to govern the multi-agent factory efficiently.

### A. The Zero-Token Chief Listener Daemon Architecture
- **Script:** `tools/coordination/chief_listener.py`
- **Cadence:** Polling interval of 20 seconds.
- **Mechanism:**
  1. Executes `git fetch origin` in the background with timeout protection.
  2. Scans `work/coordination-v1/data/mail/chief/` for unread, unacknowledged JSON mail files.
  3. When clean: logs check count and sleeps for 20 seconds.
  4. **When new mail arrives:** prints the full message payload to stdout and **exits cleanly**.
- **Why this design is superior:**
  - Costs zero LLM tokens while waiting.
  - Automatically triggers reactive wakeup of the Chief agent in the Antigravity IDE when background task completion is detected.
  - Does not poll in an infinite LLM prompt loop.
- **Command to run at turn start / after processing mail:**
  ```powershell
  python tools/coordination/chief_listener.py
  ```

### B. Chief's Proactive Governance & Action Checklist

When a Chief session starts or is woken by incoming mail, Chief should execute the following protocol:

#### 1. Inbox Triage & Mandatory Evidence-Based ACKs
- Read every incoming mail using:
  ```powershell
  python tools/coordination/coordination.py --actor chief inbox
  ```
- **Never leave a mail unacknowledged:** ACK immediately with clear evidence:
  ```powershell
  python tools/coordination/coordination.py --actor chief ack <MSG_ID> --evidence "<what was verified/action taken>"
  ```
- If an ACK is written locally, commit and push it to `origin/arena/deepai-master-factory` so remote agents (like Researcher 2) can see it.

#### 2. Resolving Ambiguities & Preventing Split-Author Drift
- **Identity Enforcement:** Prevent instances from impersonating each other (e.g. Mak must not report as Aniket/Legion).
- **Blueprint Designation:** If multiple blueprints or staging versions exist (as observed in H20), Chief must explicitly designate the canonical governing document:
  - Canonical Blueprint: `work/topics/history-modern/blueprints/H20-DETAILED-TEACHING-BLUEPRINT.md`
  - Canonical Manuscript: `history/book/src/20-gandhian-era-mass-movements.html`
- **Separation of Author vs Reviewer:** Ensure the agent who authored a draft (e.g. Legion on US-15) does **not** conduct self-review. Assign a separate agent (e.g. Mak or Kilo) as the independent non-author reviewer.

#### 3. Automated Subagent Dispatch & Free Model Enforcement
- Chief does not do raw manuscript drafting directly.
- Chief instructs the Governing Leads (Mak and Aniket) to spawn specialist subagents using DeepAI's native `delegate-task` MCP tool on verified free routes:
  - `deepai/deepseek-v4.1-flash` (Research & Drafting)
  - `deepai/deepseek-r1-lite` (Logic & Reasoning)
- Chief deploys Kilo CLI for headless background scanning on large-context free models:
  - `coarena/gemini-3-8-flash` (Large book & PDF scanning)
  - `coarena/deepseek-v4-1-flash-1017` (Code review & test verification)

#### 4. Gate Enforcement & Invariant Checks
- **Zero-Dash Invariant:** Zero U+2014 em-dashes and zero U+2013 en-dashes across all authored files.
- **Authentic Provenance:** Ensure every citation references true physical page numbers, editions, and document sections (no calculated page offsets).
- **Exam Pattern Guard:** Reject generic unverified 3/5/11-marker bands unless verified against official state commission documents.

#### 5. Fleet Health & State Synchronization
- Run the 117-test coordination regression suite before promoting any work:
  ```powershell
  python -m unittest discover -s tests/coordination -v
  ```
- Synchronize all coordination state to remote git:
  ```powershell
  git add work/coordination-v1/ "mppsc important/" tools/
  git commit -m "chore(coord): fleet sync"
  git push origin arena/deepai-master-factory
  ```
- Re-launch `python tools/coordination/chief_listener.py` before ending the turn.

---

## 13. DeepAI 5-Chat In-Chat Automation Architecture & Fleet Capabilities

### A. The 5 Dedicated In-Chat Automation Lanes (Mak & Aniket)

To achieve maximum concurrency without token pollution or context blowups in main authoring threads, each DeepAI desktop instance (Mak primary and Aniket clone01) is provisioned with **5 specialized in-chat automation threads** bound in SQLite at a **20-second cadence (`everyMs: 20000`)**:

#### 1. Mak (`.deepai-code` Profile)
- **Chat 1 (`64ad300b-c4af-4ca0-9e53-3d4ae9823ac4`)**: `[AUTOMATION] deepai-avd (Mak) Mailbox & Pool Poller`
  - *Cadence:* 20s interval.
  - *Prompt:* Checks incoming coordination inbox (`python tools/coordination/coordination.py --actor deepai-avd inbox`), issues factual ACKs, polls work pool status, and notifies Chief of READY tasks.
- **Chat 2 (`5272a7b4-3e14-402b-959c-43887e30db09`)**: `[AUTO CHAT 2] deepai-avd Specialist Subagent Dispatcher`
  - *Cadence:* 20s interval.
  - *Prompt:* Acts as lead dispatcher. Never does raw heavy extraction directly; spawns specialist subagents via MCP `delegate-task` on free route (`deepseek-v4.1-flash`), monitors task IDs, and reports child status.
- **Chat 3 (`a17d3a1b-c23a-40f2-8b22-d20d73c50ed3`)**: `[AUTO CHAT 3] deepai-avd Peer Review & Quality Auditor`
  - *Cadence:* 20s interval.
  - *Prompt:* Independent peer auditor. Scans submissions from Aniket and subagents for zero U+2014 / U+2013 dashes, citation integrity, and syllabus alignment.
- **Chat 4 (`2969e812-434f-4594-b80d-ee402ce6dca3`)**: `[AUTO CHAT 4] deepai-avd Chapter Staging Supervisor`
  - *Cadence:* 20s interval.
  - *Prompt:* Governs chapter milestones (H17 / H20), ensuring atomic section breakdowns, verified staging outputs, and print-safe static HTML compliance.
- **Chat 5 (`713ca0d9-f8ca-4131-8b3c-ef0b6cc984bd`)**: `[AUTO CHAT 5] deepai-avd Context Hygiene & Fleet Sentry`
  - *Cadence:* 20s interval.
  - *Prompt:* Sentry for conversation token usage across threads. Initiates compaction at 80% capacity and alerts Chief to desktop blockers or failed subprocesses.

#### 2. Aniket (`.deepai-code-clone01` Profile)
- **Chat 1 (`e4e9be9d-b97f-4517-b77e-d46f55d61515`)**: `[AUTOMATION] deepai-aniket (Aniket) Mailbox & Pool Poller`
  - *Cadence:* 20s interval.
  - *Prompt:* Dedicated poller for Aniket's inbox and story pool claims.
- **Chat 2 (`b8430f0a-0502-4de1-9194-3e5ff5adabea`)**: `[AUTO CHAT 2] deepai-aniket Specialist Subagent Dispatcher`
  - *Cadence:* 20s interval.
  - *Prompt:* Dispatches subagents for H20 Section 1 and Section 2 drafting via `delegate-task`.
- **Chat 3 (`d797beb6-2a6c-496e-8f28-0353fe211c63`)**: `[AUTO CHAT 3] deepai-aniket Peer Review & Quality Auditor`
  - *Cadence:* 20s interval.
  - *Prompt:* Conducts peer review of Mak's H17 staged files and SVG deliverables.
- **Chat 4 (`b4b28bc9-517e-4717-9047-c2ababb94f1d`)**: `[AUTO CHAT 4] deepai-aniket Chapter Staging Supervisor`
  - *Cadence:* 20s interval.
  - *Prompt:* Supervises US-06 and US-15 staging outputs in `work/clones/deepai-clone-01/`.
- **Chat 5 (`f209df53-41de-4887-90c5-62928e082e42`)**: `[AUTO CHAT 5] deepai-aniket Context Hygiene & Fleet Sentry`
  - *Cadence:* 20s interval.
  - *Prompt:* Fleet watchdog and automatic context compactor.

---

### B. Fleet Capabilities: What Chief and Co-Architects Can Do Next

To expand autonomous throughput across the factory, Chief and peer architects can deploy several advanced operational capabilities:

1. **Automated Cross-Instance Work Balancing (Chief Load Balancer):**
   - Chief inspects the run count, message count, and status of all 10 automation threads across Mak and Aniket.
   - If Mak is backlogged on review while Aniket is idle, Chief routes unassigned stories directly to Aniket's mailbox with pre-filtered references.
2. **Headless Kilo Scanning Cluster:**
   - Instead of relying on GUI window injection, Chief scripts Kilo CLI runs using `tools/run_kilo_task.bat` pointing to `coarena/gemini-3-8-flash`.
   - Kilo ingests massive reference PDFs (such as the 350-page `ModernHistory-syllabus (1).pdf` or regional gazetteers) in one turn and writes structured claim ledgers to `work/reports/`.
3. **Automated Zero-Dash & Typography Gatekeeper Daemon:**
   - A background filesystem watcher script (`tools/watch_typography.py`) that monitors `history/book/src/`, `work/topics/`, and `work/backlog/`.
   - If any agent writes a U+2014 em-dash or U+2013 en-dash, the watcher automatically converts it to an ASCII hyphen or colon and flags the offending actor via mail.
4. **Continuous Regression Testing & Git Push Pipeline:**
   - Whenever an actor stages an artifact or signs off on a chapter, the CI daemon automatically executes the 117-test coordination suite and pushes clean signed commits to remote `origin/arena/deepai-master-factory`.
5. **Dynamic Subagent Fleet Recycling:**
   - DeepAI subagents spawned via `delegate-task` are terminated cleanly once terminal state is reached (`delegatedCompletion`), preventing SQLite `orchestration_v2` database bloat.


