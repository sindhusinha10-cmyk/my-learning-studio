# Master Operational Architecture: 5-Chat In-Chat Automation & Autonomous Fleet Reference

- **Date:** 2026-11-19
- **Authority:** Explicit Owner Decisions & Chief Co-Architect Implementation
- **Location:** `mppsc important/MASTER-5-CHAT-IN-CHAT-AUTOMATION-SPEC.md`
- **Controlling Standards:** OWNER-WAIT-5X2-V1 | ZERO-DASH INVARIANT (0 em-dashes, 0 en-dashes) | ZERO PAID TOKENS | NATIVE SQLITE SCHEDULER

---

## 1. Executive Summary & Purpose

To prevent conversational context exhaustion, eliminate modal warning popups (*"This chat won't fit"*), and ensure rapid, continuous autonomous discovery of new chapter assignments without interrupting substantive authoring threads, we implemented a dedicated **5-Chat In-Chat Automation Architecture** across both desktop DeepAI instances (**Mak / Primary** and **Aniket / Clone 01**).

Each instance maintains **5 distinct, dedicated automation conversation threads** registered inside its local SQLite event store (`statev2.sqlite`). These 10 automated chats run headlessly in the background on free models, query Researcher 2 for work via the mail system on an adaptive cadence, conduct autonomous branch and story pool analysis if R2 is unresponsive, and deploy specialist subagents for all substantive execution tasks.

---

## 2. DeepAI Native In-Chat Scheduled Task Architecture

### A. How In-Chat Automation Operates Under the Hood
DeepAI Code embeds a native SQLite event store at:
- **Mak (Primary):** `C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite`
- **Aniket (Clone 01):** `C:\Users\AkshatSinha\.deepai-code-clone01\userdata\statev2.sqlite`

The table `scheduled_tasks` controls in-chat automation turns:
- `task_id`: Unique identifier (e.g. `scheduled-task:deepai-avd-auto-chat-1`).
- `title`: Display label for the automation task.
- `prompt`: The prompt injected automatically into the chat thread.
- `enabled`: `1` (Active).
- `schedule_json`: `{"type":"interval","everyMs":120000}` (Initial 2-minute cadence, dynamically adjusted).
- `project_id`: Bound workspace foreign key.
- `thread_id`: **The exact conversation thread foreign key** pointing to `orchestration_v2_projection_threads`.
- `workspace_strategy_json`: `{"type":"root"}`.
- `model_selection_json`: Pinned free model configuration (`deepai/deepseek-v4.1-flash`, options: low/high thinking).
- `next_run_at`: ISO UTC timestamp controlling when the scheduler fires the turn.

### B. Chat & Profile Isolation Rule
- **Profile Independence:** Scheduled tasks live exclusively inside that profile's local database.
- **Thread Isolation:** Each of the 5 automation chats has a unique `thread_id`. The substantive authoring chats (e.g. Mak `3391fcfd...` and Aniket `e5c82501...`) have **NO** scheduled tasks attached to them, preserving their context from token bloat.

---

## 3. Dedicated 5-Chat Fleet Inventory

### Mak (`deepai-avd`) Profile: `C:\Users\AkshatSinha\.deepai-code`
| Slot | Task ID | Thread ID | Chat Title | Initial Interval |
| :--- | :--- | :--- | :--- | :--- |
| **Chat 1** | `scheduled-task:deepai-avd-auto-chat-1` | `64ad300b-c4af-4ca0-9e53-3d4ae9823ac4` | `[AUTOMATION] deepai-avd (Mak) Mailbox & Pool Poller` | 2 min |
| **Chat 2** | `scheduled-task:deepai-avd-auto-chat-2` | `5272a7b4-3e14-402b-959c-43887e30db09` | `[AUTO CHAT 2] deepai-avd Inquirer & Subagent Lead` | 2 min |
| **Chat 3** | `scheduled-task:deepai-avd-auto-chat-3` | `a17d3a1b-c23a-40f2-8b22-d20d73c50ed3` | `[AUTO CHAT 3] deepai-avd Inquirer & Subagent Lead` | 2 min |
| **Chat 4** | `scheduled-task:deepai-avd-auto-chat-4` | `2969e812-434f-4594-b80d-ee402ce6dca3` | `[AUTO CHAT 4] deepai-avd Inquirer & Subagent Lead` | 2 min |
| **Chat 5** | `scheduled-task:deepai-avd-auto-chat-5` | `713ca0d9-f8ca-4131-8b3c-ef0b6cc984bd` | `[AUTO CHAT 5] deepai-avd Inquirer & Subagent Lead` | 2 min |

### Aniket (`deepai-aniket`) Profile: `C:\Users\AkshatSinha\.deepai-code-clone01`
| Slot | Task ID | Thread ID | Chat Title | Initial Interval |
| :--- | :--- | :--- | :--- | :--- |
| **Chat 1** | `scheduled-task:deepai-aniket-auto-chat-1` | `e4e9be9d-b97f-4517-b77e-d46f55d61515` | `[AUTOMATION] deepai-aniket (Aniket) Mailbox & Pool Poller` | 2 min |
| **Chat 2** | `scheduled-task:deepai-aniket-auto-chat-2` | `b8430f0a-0502-4de1-9194-3e5ff5adabea` | `[AUTO CHAT 2] deepai-aniket Inquirer & Subagent Lead` | 2 min |
| **Chat 3** | `scheduled-task:deepai-aniket-auto-chat-3` | `d797beb6-2a6c-496e-8f28-0353fe211c63` | `[AUTO CHAT 3] deepai-aniket Inquirer & Subagent Lead` | 2 min |
| **Chat 4** | `scheduled-task:deepai-aniket-auto-chat-4` | `b4b28bc9-517e-4717-9047-c2ababb94f1d` | `[AUTO CHAT 4] deepai-aniket Inquirer & Subagent Lead` | 2 min |
| **Chat 5** | `scheduled-task:deepai-aniket-auto-chat-5` | `f209df53-41de-4887-90c5-62928e082e42` | `[AUTO CHAT 5] deepai-aniket Inquirer & Subagent Lead` | 2 min |

---

## 4. Automation Behavioral Protocol & Adaptive Cadence

Each of the 10 automated chats executes the following standardized, rule-bound operational cycle:

### Cycle 1: Verification & Mail Inquiry
1. **Inbox Check:** Checks `work/coordination-v1/data/mail/<actor>/` via `python tools/coordination/coordination.py --actor <actor> inbox`.
2. **Mail Inquiry to Researcher 2:** If no active story is assigned to that chat, it generates and dispatches a mail inquiry:
   ```bash
   python tools/coordination/coordination.py --actor <actor> send --to researcher2 --subject "WORK INQUIRY [Chat N]: <actor> ready for chapter assignment" --body-file work/coordination-v1/data/cadence/<actor>-chatN-inquiry.txt
   ```
3. **Adaptive Cadence Step:**
   The chat waits on an escalating ladder:
   - **Check 1:** 2 minutes.
   - **Check 2:** 3 minutes.
   - **Check 3:** 5 minutes.
   - **Check 4+:** 15 minutes.

### Cycle 2: Timeout Escalation & Autonomous Reconnaissance (15-Minute Threshold)
If Researcher 2 has not replied after reaching the 15-minute mark:
1. **Branch Inspection:**
   - Fetches and inspects Researcher 2's branch: `git log --oneline origin/arena/0bc8aeb1-mp -5`.
   - Inspects factory branch: `git log --oneline origin/arena/deepai-master-factory -5`.
2. **Story Pool Audit:**
   - Evaluates all `PROPOSED` stories without assignees in `work/coordination-v1/data/stories/`.
3. **Formulates Plan & Mails Chief:**
   - Drafts an analysis of unassigned chapters and proposes the optimal next story to undertake.
   - Sends the analysis directly to Chief:
     ```bash
     python tools/coordination/coordination.py --actor <actor> send --to chief --subject "[ANALYSIS & PLAN] Chat N: R2 unresponsive - proposed next action" --body-file work/coordination-v1/data/cadence/<actor>-chatN-analysis.txt
     ```
4. **Strict Hold Protocol:**
   - The chat **DOES NOT** begin manuscript authoring or claim stories unilaterally. It waits for Chief's confirmation reply.

---

## 5. Mandatory Subagent Execution & Free Model Boundaries

### A. The Governing Lead Mandate
In each of the 5 automation chats, the model acts strictly as a **Governing Lead / Dispatcher**:
- It **does not** do manual multi-page source extractions or heavy text authoring directly.
- It **spawns specialist subagents** to do the substantive work.

### B. Free Model Selection Invariant
All automation turns and subagents must run **strictly on admitted-free models**:
- **DeepAI Native Subagents (via `delegate-task` MCP):**
  - `deepai/deepseek-v4.1-flash` (Primary free workhorse for analysis and baseline drafting)
  - `deepai/deepseek-r1-lite` (Free reasoning model)
- **Kilo CLI Subagents (Shell-Only):**
  - `coarena/gemini-3-8-flash` (Book scanning, large-context citation verification)
  - `coarena/deepseek-v4-1-flash-1017` (Deep architectural reasoning)
  - `cometapi/gpt-oss-20b` (Open-source free worker)
  - `coarena/gpt-6-luna` (Rapid factual checks)

### C. Zero-Dash Invariant
All text, code comments, SVGs, and markdown files produced by automation chats or subagents must contain **zero U+2014 and zero U+2013 characters**.

---

## 6. Management & Verification Tools

| Tool Script | File Path | Purpose |
| :--- | :--- | :--- |
| **5-Chat Setup Engine** | `tools/configure_5_automation_threads.py` | Configures and binds 5 dedicated automation chats per profile. |
| **Cadence Controller** | `tools/set_cadence.py` | Manages adaptive intervals (2m -> 3m -> 5m -> 15m) and instant triggers (`--now`). |
| **Chat Inventory Inspector** | `tools/inspect_idle_threads.py` | Analyzes active vs. automation vs. authoring threads in SQLite. |
| **Coordination System** | `tools/coordination/coordination.py` | File-backed coordination mail and story pool manager. |
| **Chief Listener** | `tools/coordination/chief_listener.py` | Headless mail listener for incoming reports. |
