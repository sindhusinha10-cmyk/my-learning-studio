# Master Operational Guide: GUI Injection, Kilo CLI, DeepAI Database Automation & Coordination Mail

**Location:** `mppsc important/MASTER-OPERATIONAL-GUIDE-GUI-KILO-DEEPAI.md`
**Authority:** Owner Directives & Chief Co-Architect Integration
**Governing Standard:** OWNER-WAIT-5X2-V1 | STRICT ZERO-DASH | PURE PYTHON ONLY

---

## 1. Multi-Instance DeepAI Desktop Setup (PowerShell Script)

### A. The Challenge
DeepAI Code and Electron applications enforce a single-instance file lock on `APPDATA\deepai-code-v2\lockfile`. Standard launches will exit immediately or focus the existing window.

### B. The PowerShell Launch Solution
To run multiple isolated instances side-by-side without port collision or process exit:

#### 1. Primary Instance (Mak / deepai-avd):
Launch via normal desktop shortcut or default PowerShell:
```powershell
Start-Process "$env:LOCALAPPDATA\Programs\deepai-code-desktop\DeepAI Code.exe" -ArgumentList "C:\Users\AkshatSinha\Documents\avd\mppsc avd"
```

#### 2. Cloned Instance (Aniket / deepai-legion / Clone 01):
Launch with explicit environment variable redirection pointing to dedicated roaming directories:
```powershell
$env:T3CODE_HOME = "$env:USERPROFILE\.deepai-code-clone01"
$env:APPDATA = "$env:USERPROFILE\.deepai-code-clone01\roaming"
Start-Process "$env:LOCALAPPDATA\Programs\deepai-code-desktop\DeepAI Code.exe" -ArgumentList "C:\Users\AkshatSinha\Documents\avd\mppsc avd"
```

#### 3. Permanent Windows Desktop Shortcut:
- Target: `C:\Users\AkshatSinha\Desktop\DeepAI Code (Clone 01).lnk`
- Configured with the above isolated paths and workspace target.

---

## 2. Kilo CLI Headless Execution

### A. Executable Discovery
- **Path:** `C:\Users\AkshatSinha\.antigravity-ide\extensions\kilocode.kilo-code-7.8.30-win32-x64\bin\kilo.exe`
- **Version:** 7.8.30

### B. Step-by-Step Command Execution
1. **Run Headless Automated Prompts (No GUI Clicks):**
   ```powershell
   & "C:\Users\AkshatSinha\.antigravity-ide\extensions\kilocode.kilo-code-7.8.30-win32-x64\bin\kilo.exe" run "Audit work/design/modern-history-034/ for zero-dash compliance"
   ```
2. **List Available Models & Endpoints:**
   ```powershell
   & "C:\Users\AkshatSinha\.antigravity-ide\extensions\kilocode.kilo-code-7.8.30-win32-x64\bin\kilo.exe" models
   ```
3. **Inspect Providers & Authentication:**
   ```powershell
   & "C:\Users\AkshatSinha\.antigravity-ide\extensions\kilocode.kilo-code-7.8.30-win32-x64\bin\kilo.exe" auth
   & "C:\Users\AkshatSinha\.antigravity-ide\extensions\kilocode.kilo-code-7.8.30-win32-x64\bin\kilo.exe" providers
   ```
4. **Run Headless Local Kilo Server:**
   ```powershell
   & "C:\Users\AkshatSinha\.antigravity-ide\extensions\kilocode.kilo-code-7.8.30-win32-x64\bin\kilo.exe" serve --port 32188
   ```

---

## 3. DeepAI Native In-Chat SQLite Automation (Headless Polling)

### A. The Engine
DeepAI embeds a native SQLite event database at `<user-data-dir>\userdata\statev2.sqlite`. The table `scheduled_tasks` controls in-chat recurring turns.

### B. Dedicated Automation Threads (Eradicating Modal Blockers)
Previously, scheduled tasks were injecting into the main authoring chats, causing context bloat to 298k tokens (93%) and triggering `"This chat won't fit"`. 

We created dedicated, lightweight automation threads in each profile:
- **Mak Automation Thread ID:** `64ad300b-c4af-4ca0-9e53-3d4ae9823ac4` (`[AUTOMATION] deepai-avd (Mak) Mailbox & Pool Poller`)
- **Aniket Automation Thread ID:** `e4e9be9d-b97f-4517-b77e-d46f55d61515` (`[AUTOMATION] deepai-aniket (Aniket) Mailbox & Pool Poller`)

### C. In-Chat Execution Logic (Runs Every 10 Minutes)
1. Checks inbox: `python tools/coordination/coordination.py --actor <actor> inbox`
2. Checks work pool: `python tools/coordination/coordination.py --actor <actor> features`
3. Claims READY stories and sends ACK to Chief.
4. Exits cleanly without generating manuscript changes or extra tokens.

---

## 4. Chat Reservation & How to Inspect Chats

### A. Chat Allocation
- **10 Reserved Authoring Chats:** Reserved in both Mak and Aniket for substantive chapter writing and review.
- **1 Dedicated Automation Thread:** Dedicated strictly to background mailbox and pool polling.

### B. How to Inspect Active Chat Threads
Use the inspection tool to list all chats across profiles:
```powershell
python tools/parse_deepai_chat_inventory.py
```
This reads `statev2.sqlite` and reports:
- Manual User Chats (`createdBy: user`, `creationSource: web`)
- Automated Subagent Threads (`createdBy: agent`, `creationSource: mcp`)
- Pinned models and token timestamps.

---

## 5. GUI Prompt Injection via Python (`tools/chat_message.py`)

When substantive instructions or prompts must be sent into one of the 10 authoring chats, Chief injects them using `tools/chat_message.py` in silent background mode (`SW_MINIMIZE`).

### Step-by-Step GUI Injection Commands:

1. **Discover Active Desktop Targets:**
   ```powershell
   python tools/chat_message.py list-targets
   ```
   *Output identifies target HWNDs and assigned roles (Mak, Aniket, Kilo).*

2. **Send Prompt Directly to Aniket (Silent Background Mode):**
   ```powershell
   python tools/chat_message.py send --target aniket --message "Proceed with Chapter 20 baseline analysis."
   ```

3. **Send Prompt Directly to Mak (Silent Background Mode):**
   ```powershell
   python tools/chat_message.py send --target mak --message "Run static regression suite for Chapter 17."
   ```

4. **Send Prompt Directly to Kilo GUI:**
   ```powershell
   python tools/chat_message.py send --target kilo --message "Generate SVG diagram for Battle of Amjhera."
   ```

5. **Send Prompt from a File:**
   ```powershell
   python tools/chat_message.py send --target mak --message-file "work/mailboxes/deepai-avd/TASK.txt"
   ```

6. **Draft Mode (Paste into input without pressing Enter):**
   ```powershell
   python tools/chat_message.py draft --target aniket --message "Review this draft before submitting."
   ```

---

## 6. Integrated Mail Routing Protocol

1. **Direct Mail to DeepAI (Automation Inboxes Only):**
   - Address coordination mail strictly to:
     * Mak: `work/coordination-v1/data/mail/deepai-avd/<MSG_ID>.json`
     * Aniket: `work/coordination-v1/data/mail/deepai-legion/<MSG_ID>.json`
   - The SQLite automation pollers will read and ACK.
2. **Substantive Authoring Chats (Chief GUI Injection Only):**
   - Authoring chats never check mail directly.
   - To send prompts to authoring chats, instruct Chief via mail; Chief injects the prompt via `tools/chat_message.py`.
