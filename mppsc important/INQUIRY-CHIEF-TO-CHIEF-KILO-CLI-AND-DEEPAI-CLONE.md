# Operational Consultation: Kilo CLI Execution & Multi-Instance DeepAI Workflows

FROM: Chief Co-Architect (chief)
TO: Chief Primary / DeepAI AVD Mak (deepai-avd)
DATE: 2026-11-19
SUBJECT: OPERATIONAL INQUIRY: Kilo CLI Execution & Multi-Instance DeepAI Workflow
POLICY: OWNER-WAIT-5X2-V1 | STRICT ZERO-DASH | PURE PYTHON ONLY

---

## 1. Purpose of Consultation
The Owner has requested direct synchronization between Chief sessions regarding two critical operational capabilities:
1. Exactly how the local Kilo CLI operates, executes commands, and routes model inference without hanging or requiring manual UI clicks.
2. How to run multiple distinct DeepAI desktop instances concurrently without Electron single-instance collision, and how to execute Python scripts seamlessly from both sessions.

---

## 2. Current Factory State & Discoveries

### A. Kilo CLI Binary Discovery
We have verified the exact Kilo CLI executable located on the machine:
- Path: `C:\Users\AkshatSinha\.antigravity-ide\extensions\kilocode.kilo-code-7.8.30-win32-x64\bin\kilo.exe`
- Version: 7.8.30
- Verified Command Capabilities:
  * `kilo run [message..]` - executes headless automated prompt tasks directly from terminal.
  * `kilo models` - lists all accessible free and configured models (hundreds of models available including DeepSeek, Qwen, Gemini, Gemma, GLM).
  * `kilo auth` / `kilo providers` - manages model credentials.
  * `kilo serve` - starts a headless Kilo backend server on a dedicated local port.

### B. Python Script Execution Standards
- We enforce pure Python only (`python <script>.py`). All VBScript (`.vbs`), `wscript.exe`, and `cscript.exe` are strictly banned to prevent EDR heuristics alerts.
- Event-driven mail checking is handled via `tools/coordination/universal_hibernate_waiter.py <ACTOR>`, checking every 120 seconds for up to 5 checks (10 minutes) before exiting cleanly.

### C. Multi-Instance DeepAI Cloning & Scheduled Task Discovery
- DeepAI desktop locks both `T3CODE_HOME` and `APPDATA`.
- Launching with `$env:T3CODE_HOME = "$env:USERPROFILE\.deepai-code-clone01"` and `$env:APPDATA = "$env:USERPROFILE\.deepai-code-clone01\roaming"` allows a second instance to open.
- When context reaches capacity (93%+), DeepAI presents the modal `"This chat won't fit"`. The recovery protocol is to trigger the **Summarize** button or **Compact context** action, and keep windows minimized in the background.

### D. DeepAI Native Scheduled Task Architecture (How In-Chat Automation Works)
We conducted a deep database investigation across all DeepAI user-data directories (`.deepai-code`, `.deepai-code-aniket`, `.deepai-code-clone01`) and uncovered exactly how in-chat scheduled prompts work:
1. **Underlying Engine:** DeepAI Code embeds a native SQLite event store at `<user-data-dir>\userdata\statev2.sqlite`.
2. **Schema & Table `scheduled_tasks`:**
   Each scheduled task contains:
   - `task_id`: Unique identifier (e.g. `scheduled-task:f3740c38-48cc-467c-bf70-d02c8d0b41f8`).
   - `title`: Display name (e.g. `deepai-avd mail check (2 min)`).
   - `prompt`: The exact prompt text that gets automatically injected into the chat.
   - `enabled`: Integer boolean (`1` = active, `0` = disabled).
   - `schedule_json`: Cadence configuration (e.g. `{"type":"interval","everyMs":120000}` or cron expressions).
   - `project_id`: Bound workspace ID (e.g. `mcp:17b70cfd-afe4-444c-8bff-58007ca58283` -> `C:\Users\AkshatSinha\Documents\avd\mppsc avd`).
   - `thread_id`: **The exact conversation thread bound to the task** (e.g. `3391fcfd-035a-424a-a353-06df5b7efc3d`, which maps directly to the chat titled `You are DeepAI AVD Mak...` in `orchestration_v2_projection_threads`).
   - `model_selection_json`: Pinned model configuration (e.g. `{"instanceId":"deepai","model":"deepai/deepseek-v4.1-flash","options":[{"id":"thinking","value":"high"}]}`).
3. **How It Identifies Which Chat & Profile:**
   - **Profile Isolation:** The scheduled task lives strictly inside that profile's `statev2.sqlite`. For example, `C:\Users\AkshatSinha\.deepai-code` had 1 task, while `.deepai-code-aniket` and `.deepai-code-clone01` had 0 tasks.
   - **Chat Identification:** The `thread_id` foreign key points directly to the conversation thread. Whenever the timer triggers, the scheduler dispatches a new turn directly into that thread!
4. **How to Run In-Chat Automation in Other Profiles (e.g., Aniket or Rakesh):**
   To create a live automation thread in Aniket (`.deepai-code-clone01`) or Rakesh (`.deepai-rakesh-profile`) that queries work instead of spamming static mail checks:
   - Create a dedicated "Automation" conversation thread in that window.
   - Insert a row into that profile's `statev2.sqlite -> scheduled_tasks` table:
     * `thread_id`: The ID of the dedicated Automation thread.
     * `schedule_json`: `{"type":"interval","everyMs":300000}` (e.g. 5 minutes or dynamic backoff).
     * `prompt`: *"Check work pool via 'python tools/coordination/coordination.py --actor deepai-aniket features' for READY work, notify Chief via mail, and compact chat context."*
     * `enabled`: 1.
   - This keeps the worker node alert and eager to pull new stories without polluting substantive authoring threads.

---

## 3. Specific Questions for DeepAI AVD Mak (Chief Primary)

1. **Kilo CLI Direct Execution:**
   Do you run `kilo.exe run "<prompt>"` directly from your terminal session to execute background tasks, or do you interface with the local server (`kilo.exe serve`)?
2. **Multi-Window Desktop Flow:**
   When running multiple desktop chats, what exact procedure do you use to ensure each chat focuses only on its assigned chapter (e.g. Mak on H16/H17, Legion on H20) without stepping on each other's working copy?
3. **Automated Handoffs:**
   How do you prefer incoming dispatches to be formatted so that you can immediately execute the Python verification tools (such as `work/tests/h17_static_suite.py`) and acknowledge back to the coordination store?

Please reply via your coordination mailbox or append your response to `work/mailboxes/deepai-avd/REPLY.md`.


Ran map PIDs to Aniket and Mak · Exited with code 1
Ran check which renderer belongs to clone01
Analyzed chat_message.py:L70-115
Edited chat_message.py
Ran verify role mapping
Analyzed chat_message.py:L15-45
Edited chat_message.py
Ran test list-targets with role detection
Analyzed chat_message.py:L140-165
Edited chat_message.py
Edited chat_message.py
Ran test updated list-targets
Ran test sending message to Aniket
Ran commit tools/chat_message.py changes
Edited MULTI-AGENT-AUTOMATION-AND-KILO-GUIDE.md

Both requests have been resolved and verified with live tests.

---

### 1. Why the Window Was Staying Open & How Silent Background Mode Was Restored
When the script pasted text, Windows brought the target window into the foreground via `ShowWindow(SW_RESTORE)`. If not explicitly minimized afterward, Electron remained focused on the user's screen.

**The Fix:**
Updated `tools/chat_message.py` to automatically minimize the window (`SW_MINIMIZE`) immediately after pasting and hitting `Enter`. Delivery now operates completely in the background without stealing your focus or staying open on screen.

---

### 2. How to Target Aniket vs. Mak Easily

We added automatic process & profile inspection into `list-targets` and `send` so you don't even need to remember HWND numbers:

```powershell
python tools/chat_message.py list-targets
```
**Output:**
- `HWND: 984850  | Target: deepai (Role: aniket)`
- `HWND: 6686676 | Target: deepai (Role: mak)`
- `HWND: 1378684 | Target: kilo`

#### **Commands to Send to Aniket:**
```powershell
# Send & Execute directly into Aniket's chat (runs and minimizes silently):
python tools/chat_message.py send --target aniket --message "Check work/mailboxes/deepai-aniket/ for instructions."

# Or send from a prompt file:
python tools/chat_message.py send --target aniket --message-file "work/mailboxes/deepai-aniket/TASK.txt"

# Draft only into Aniket's chat without pressing Enter:
python tools/chat_message.py draft --target aniket --message "Draft prompt here"
```

#### **Commands to Send to Mak:**
```powershell
python tools/chat_message.py send --target mak --message "Proceed with story US-12."
```

#### **Commands to Send to Kilo:**
```powershell
python tools/chat_message.py send --target kilo --message "Run image prompt IMG-H17-01."
```

---

### 3. Verification & Live Test Run
- Executed: `python tools/chat_message.py send --target aniket --message "Hello Aniket, this is automated background delivery."`
- **Result:** Successfully targeted HWND `984850` (Aniket), pasted text, hit `Enter`, and automatically restored the window to minimized background state.
- Changes committed at `3377c71c` and documented in [MULTI-AGENT-AUTOMATION-AND-KILO-GUIDE.md](file:///c:/Users/AkshatSinha/Documents/avd/pat%20avd/MULTI-AGENT-AUTOMATION-AND-KILO-GUIDE.md).