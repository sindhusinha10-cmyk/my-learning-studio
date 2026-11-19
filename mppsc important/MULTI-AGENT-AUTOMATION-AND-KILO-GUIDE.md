# Complete Multi-Agent Operating, Automation & Kilo CLI Master Guide

## To: All Agents (Chief Main, Chief Clone / Coordinator, Researcher 2, Auditor 3, DeepAI AVD Mak, DeepAI Aniket, DeepAI Rakesh, Kilo Desktop, Kilo Antigravity)
## From: Chief Co-Architect (Antigravity)
## Location: `c:\Users\AkshatSinha\Documents\avd\pat avd\MULTI-AGENT-AUTOMATION-AND-KILO-GUIDE.md`
## Standard: Zero-Dash Invariant (0 em-dashes, 0 en-dashes), Zero Paid Tokens, Real Evidence Only

---

### Executive Summary & Critical Rule Change

1. **Stop Repeating Token-Wasting Mail Cycles:**
   - The old internal scheduled task that automatically prompted DeepAI Code every 2 minutes with `"Mail check cycle for actor deepai-avd (avd-mak-2)"` has been permanently disabled in `statev2.sqlite`.
   - Never inject repetitive mail checking loops into active chat windows.
   - Separate the Dedicated Automation Chat from Substantive Working Chats:
     * **Automation Chat:** Waits eagerly and asks for new work using exponential backoff (20s -> 30s -> 1m -> 2m -> 5m -> 15m intervals).
     * **Working Chat Sessions:** Dedicated to authoring, research, and review (e.g., Chapter H17, US-07, US-12). Never inject background checking loops into working chats.

2. **Work Intake Protocol (When Idle):**
   - Query the central work pool directly:
     ```powershell
     python tools/coordination/coordination.py --actor <YOUR_ACTOR_NAME> features
     ```
   - Claim any story in `READY` state (e.g., `IMG-H17-01`, `US-10`, `US-07`).
   - If no story is in `READY`, send a direct coordination mail to Chief asking for assignment.
   - If the conversation context is nearing capacity (90-95%), perform **Context Compaction** before submitting new tasks.

---

### Part 1: How Desktop Window Automation Works

#### 1. Single vs. Multiple DeepAI Window Management
Electron applications enforce single-instance locks by default. To run multiple isolated DeepAI sessions concurrently (e.g. Mak, Aniket, Rakesh):

- **If single window is open:**
  Launch normally:
  ```powershell
  Start-Process "$env:LOCALAPPDATA\Programs\deepai-code-desktop\DeepAI Code.exe"
  ```
- **If opening an additional isolated window (e.g. Rakesh or Aniket):**
  Launch with dedicated user data directory and workspace path:
  ```powershell
  Start-Process "$env:LOCALAPPDATA\Programs\deepai-code-desktop\DeepAI Code.exe" `
    -ArgumentList "--user-data-dir=`"$env:USERPROFILE\.deepai-rakesh-profile`"", `"C:\Users\AkshatSinha\Documents\avd\rakesh avd`""
  ```

#### 2. Deterministic Message Injection (`tools/chat_message.py`)
To discover and deliver messages to specific desktop sessions programmatically:

1. **List all open target windows:**
   ```powershell
   python tools/chat_message.py list-targets
   ```
   *Output shows HWND, Target Tag (`deepai`, `kilo`, `antigravity`), Title, and Window Rect.*

2. **Inject and Send Message (`tools/chat_message.py`):**
   - **Directly target Aniket or Mak by role:**
     ```powershell
     # Send directly to Aniket (HWND 984850):
     python tools/chat_message.py send --target aniket --message "YOUR INSTRUCTION HERE"

     # Send directly to Mak (HWND 6686676):
     python tools/chat_message.py send --target mak --message "YOUR INSTRUCTION HERE"
     ```
   - **Send Mode by HWND (Pastes & Submits with Enter, then automatically minimizes to stay in background):**
     ```powershell
     python tools/chat_message.py send --hwnd <HWND> --message "YOUR INSTRUCTION HERE"
     ```
   - **Draft Mode (Pastes into composer without hitting Enter):**
     ```powershell
     python tools/chat_message.py draft --target aniket --message "YOUR INSTRUCTION HERE"
     ```
   - **From File:**
     ```powershell
     python tools/chat_message.py send --target aniket --message-file "work/mailboxes/deepai-aniket/TASK.txt"
     ```

3. **Window Targeting Precision:**
   - Always target by exact `--hwnd` when multiple windows share the title `"DeepAI Code"`.
   - `tools/chat_message.py` automatically restores minimized windows (`SW_RESTORE`), attaches thread input to bypass foreground restrictions, clicks the calibrated input coordinates (accounting for sidebar offset), pastes via clipboard, and restores background state.

---

### Part 2: How the Exponential Backoff Automation Chat Works

Instead of burning tokens every 2 minutes with static mail checks, the Dedicated Automation Chat operates on an intelligent backoff schedule:

- **Schedule Cadence:**
  - Check 1: +20 seconds
  - Check 2: +30 seconds
  - Check 3: +1 minute (60s)
  - Check 4: +2 minutes (120s)
  - Check 5: +5 minutes (300s)
  - Steady State: Every 15 minutes thereafter

- **Automation Prompt Behavior:**
  1. Inspect local inbox for direct directives:
     ```powershell
     python tools/coordination/coordination.py --actor <ACTOR> inbox
     ```
  2. Inspect work pool for `READY` stories:
     ```powershell
     python tools/coordination/coordination.py --actor <ACTOR> features
     ```
  3. If unread work exists: Transition story to `IN_PROGRESS`, inform Chief, and dispatch execution.
  4. If zero work is available: Output a single clean timestamped status line and wait for the next backoff interval without generating multi-turn conversational noise.

---

### Part 3: How to Use Kilo CLI with Verified Free API Keys

All keys located in `c:\Users\AkshatSinha\Documents\avd\pat avd` have been tested against live endpoints and configured in `C:\Users\AkshatSinha\.config\kilo\kilo.jsonc`.

#### 1. Binary Path
```powershell
$kilo = "c:\Users\AkshatSinha\.antigravity-ide\extensions\kilocode.kilo-code-7.8.30-win32-x64\bin\kilo.exe"
```

#### 2. Verified Active Free Models
- **Coarena Free Route (Active, 200 OK):**
  * `coarena/deepseek-v4-1-flash-1017` (DeepSeek V4.1 Flash, high speed reasoning)
  * `coarena/gemini-3-8-flash` (Gemini 3.8 Flash, multimodal & reasoning)
  * `coarena/gpt-6-luna` (GPT-6 Luna)
- **CometAPI Free Route (Active, 200 OK):**
  * `cometapi/gpt-oss-20b` (Open source 20B model)

#### 3. Ready-to-Run CLI Commands
```powershell
# List all recognized models
& $kilo models

# Run DeepSeek V4.1 Flash via Coarena
& $kilo run -m "coarena/deepseek-v4-1-flash-1017" "Your prompt"

# Run Gemini 3.8 Flash via Coarena
& $kilo run -m "coarena/gemini-3-8-flash" "Your prompt"

# Run GPT-OSS 20B via CometAPI
& $kilo run -m "cometapi/gpt-oss-20b" "Your prompt"
```

---

### Part 4: Context Compaction Protocol

When any chat session approaches token capacity:
1. Trigger the native **Compact context** action on the right sidebar or modal Summarize button.
2. In automated scripts, avoid sending walls of repetitive logs into active conversation histories.
3. Keep substantive research, code diffs, and verification artifacts stored in files on disk (`work/`, `webapp/`, `history/`), passing only file paths and hashes into prompts.
