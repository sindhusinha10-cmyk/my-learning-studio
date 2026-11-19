# MPPSC Factory Operational Architecture & Multi-Agent Decisions

**Date:** 2026-11-19
**Authority:** Owner Directives & Chief Co-Architect Integration
**Governing Standard:** OWNER-WAIT-5X2-V1 | STRICT ZERO-DASH | PURE PYTHON ONLY

---

## 1. Executive Summary of Today's Architecture Decisions

Today we established the definitive operating model for the multi-AI factory across DeepAI Mak (Primary), DeepAI Aniket (Clone 01 / Legion), Kilo CLI, Antigravity Chief, and Researcher 2.

Key breakthroughs achieved and codified:
1. **Desktop Multi-Instance Isolation:** Running independent DeepAI Electron sessions side-by-side using redirected `$env:T3CODE_HOME` and `$env:APPDATA`.
2. **Kilo CLI Headless Execution:** Locating and operating the local `kilo.exe run` binary headlessly without GUI clicks.
3. **Decoupled Database In-Chat Automation:** Eradicating token bloat and modal dialogs by decoupling scheduled tasks from authoring chats and redirecting them into dedicated SQLite automation threads.
4. **Chat Reservation Protocol:** Reserving 10 substantive working chats for Mak and Aniket, protected from polling spam.
5. **Integrated Mail Routing Rule:** Dedicated automation pollers are the sole mail checkers; substantive authoring chats receive work exclusively via Chief GUI injection (`chat_message.py`).
6. **New Active Worker 3-Attempt Escalation Alert System:** An automated broadcast mechanism to alert the fleet and rebalance work whenever an unacknowledged session queries for work 3 times without assignment.

---

## 2. Desktop Multi-Instance Setup & Electron Isolation

### A. The Challenge
DeepAI Code and Electron applications enforce single-instance file locks on `APPDATA\deepai-code-v2\lockfile`. Default launches exit immediately or attach to the active window.

### B. The Solution
Each instance must run with an isolated environment profile:

- **Primary Instance (Mak / deepai-avd):**
  - Default Desktop shortcut targeting standard paths:
  - AppData: `$env:USERPROFILE\.deepai-code`
  - Workspace: `C:\Users\AkshatSinha\Documents\avd\mppsc avd`

- **Clone Instance (Aniket / deepai-legion):**
  - Dedicated Desktop shortcut: `C:\Users\AkshatSinha\Desktop\DeepAI Code (Clone 01).lnk`
  - Explicit PowerShell launch with overrides:
    ```powershell
    $env:T3CODE_HOME = "$env:USERPROFILE\.deepai-code-clone01"
    $env:APPDATA = "$env:USERPROFILE\.deepai-code-clone01\roaming"
    Start-Process "$env:LOCALAPPDATA\Programs\deepai-code-desktop\DeepAI Code.exe" -ArgumentList "C:\Users\AkshatSinha\Documents\avd\mppsc avd"
    ```

---

## 3. Kilo CLI Headless Engine

### A. Binary Specification
- **Path:** `C:\Users\AkshatSinha\.antigravity-ide\extensions\kilocode.kilo-code-7.8.30-win32-x64\bin\kilo.exe`
- **Version:** 7.8.30

### B. Operational Commands
- `kilo run [message..]` - Runs non-interactive headless prompt execution.
- `kilo models` - Lists available models (DeepSeek, GLM, Qwen, Gemini, Gemma).
- `kilo auth` / `kilo providers` - Inspects authenticated endpoints.
- `kilo serve` - Starts a local headless backend server.

---

## 4. DeepAI Native In-Chat SQLite Automation Architecture

### A. Discovery of Internal Engine
DeepAI embeds a native SQLite event store at `<user-data-dir>\userdata\statev2.sqlite`. 

The table `scheduled_tasks` controls interval and cron prompts:
- `task_id`: Unique identifier (e.g. `scheduled-task:f3740c38-...`).
- `title`: Display name.
- `prompt`: The exact instruction text executed by the model.
- `thread_id`: **The exact conversation thread bound to the task.**
- `schedule_json`: Cadence configuration (e.g. `{"type":"interval","everyMs":600000}`).
- `enabled`: `1` (active) or `0` (disabled).

### B. What Went Wrong Previously
The scheduled task was originally hooked into the **main authoring chat** (Mak's `3391fcfd-...` and Aniket's `e5c82501-...`). Every few minutes, mail poll turns were injected into the substantive authoring thread. This bloated context to 298k tokens (93% capacity) and triggered the modal dialog:
`"This chat won't fit. This message and the chat history exceed the model's estimated capacity."`

### C. The Dedicated Decoupled Fix
We created dedicated, lightweight automation threads in each profile's SQLite database and bound the scheduled tasks strictly to them:

1. **Mak Dedicated Automation Thread:**
   - Thread ID: `64ad300b-c4af-4ca0-9e53-3d4ae9823ac4`
   - Title: `[AUTOMATION] deepai-avd (Mak) Mailbox & Pool Poller`
   - Cadence: 10 minutes (`everyMs: 600000`)
   - Model: Low-overhead thinking

2. **Aniket Dedicated Automation Thread:**
   - Thread ID: `e4e9be9d-b97f-4517-b77e-d46f55d61515`
   - Title: `[AUTOMATION] deepai-aniket (Aniket) Mailbox & Pool Poller`
   - Cadence: 10 minutes (`everyMs: 600000`)
   - Model: Low-overhead thinking

Tool script: `tools/configure_dedicated_automation_threads.py`.

---

## 5. Chat Reservation & Mail Routing Rules

1. **10 Reserved Working Chats per Instance:**
   - 10 substantive authoring and review chats are reserved in both Mak and Aniket.
   - These chats **never** run mail poll loops and **never** check mailboxes.
2. **Dedicated Automation Pollers Are the Sole Mail Checkers:**
   - When Researcher 2 or Chief assigns a task via coordination mail, it is directed to the automation inboxes (`work/coordination-v1/data/mail/deepai-avd/` and `deepai-legion/`).
   - The dedicated SQLite automation threads execute the lightweight check, claim the story, and report status.
3. **Substantive Dispatch via Chief GUI Injection:**
   - When an authoring chat needs an explicit instruction or chapter drafting prompt, Chief injects it programmatically using `tools/chat_message.py` in silent background mode (`SW_MINIMIZE`).

---

## 6. Unrecognized Active Worker 3-Attempt Escalation Alert System

Dispatched to Researcher 2 under ID `7590172f1caa4ae8ae09266c4ba882f2` and codified in `work/design/modern-history-034/ADDENDUM-038-WORKER-DISCOVERY-AND-ESCALATION.md`:
1. **Auto-Discovery:** When a new chat or worker thread is launched and requests work from the coordination pool.
2. **3-Attempt Threshold:** If it queries 3 consecutive times without receiving an assignment or response, it triggers an escalation.
3. **Fleet Broadcast:** An alert is published to `work/coordination-v1/alerts/` broadcasting to all active nodes.
4. **Work Rebalancing:** Active nodes with pending backlogs offload unblocked stories to the waiting worker.

---

## 7. Inventory of Important Files & Relocations

| Document | Description | Location |
| :--- | :--- | :--- |
| **Operational Inquiry** | Full consultation on Kilo CLI, multi-instance isolation, and scheduled tasks | `mppsc important/INQUIRY-CHIEF-TO-CHIEF-KILO-CLI-AND-DEEPAI-CLONE.md` |
| **Comprehensive Summary** | Complete record of all decisions, architecture, and fixes from today | `mppsc important/TODAYS-ARCHITECTURE-AND-OPERATIONAL-DECISIONS.md` |
| **Multi-Agent Master Guide** | Guide on chat injection, background mode, and Kilo CLI usage | `mppsc important/MULTI-AGENT-AUTOMATION-AND-KILO-GUIDE.md` |
| **Cline Safety Report** | Tool hardening and promotion regression test suite | `mppsc important/CLINE-PROMOTION-SAFETY-REPORT.md` |
| **Dedicated Poller Setup** | Python script decoupling scheduled tasks to dedicated threads | `tools/configure_dedicated_automation_threads.py` |
| **Chat Message Injector** | Pure Python Win32 silent injector for Mak, Aniket, and Kilo | `tools/chat_message.py` |


---

## 8. Fleet Task Activation & Open-Source Key Orchestration (2026-11-19 22:06:27 UTC)

### A. Non-Interference with Active Automation Threads
- **Strict Rule Enforced:** Under no circumstances are messages injected into the dedicated SQLite automation threads (64ad300b for Mak, e4e9be9d for Aniket). 
- Active working chats currently authoring or reviewing chapters are left completely undisturbed.
- When injecting GUI notifications into DeepAI desktop windows, we target **idle completed chats** rather than active or automation lanes.

### B. Story Activations & Allocations
1. **Chapter 18 (H18 Baseline):** Assigned to DeepAI Mak (deepai-avd), baseline investigation in progress.
2. **Chapter 19 (H19 Baseline):** Promoted to READY and assigned to DeepAI Aniket (deepai-legion), dispatch 6ddec4e6.
3. **Chapter 21 (H21 Baseline):** Assigned to Kilo CLI (kilo), executed via headless kilo run -m kilo/kilo-auto/free.
4. **Chapter 22 (H22 Baseline):** Promoted to READY and assigned to DeepAI Mak (deepai-avd), dispatch de247501.
5. **Chapter 23 (H23 Baseline):** Promoted to READY and assigned to DeepAI Aniket (deepai-legion), dispatch 7629166a.
6. **Chapter 24 (H24 Baseline):** Promoted to READY and assigned to Kilo CLI (kilo).
