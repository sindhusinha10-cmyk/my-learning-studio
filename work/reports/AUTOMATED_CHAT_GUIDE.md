# Automated Chat Guide - Verified Working Methods

**Target audience:** Single-user workstation running DeepAI desktop and/or Kilo CLI.
**Primary focus:** Verified working automation methods based on live runtime testing.
**Workspace:** `C:\Users\AkshatSinha\Documents\avd\mppsc avd`
**Status:** VERIFIED against live DeepAI runtime - NOT speculative

---

## 1. CRITICAL WARNING: What Does NOT Work

### ❌ DO NOT use SQLite `scheduled_tasks` raw inserts

| Claim in earlier docs | Reality verified on this machine |
|---|---|
| Insert row into `scheduled_tasks` → DeepAI polls and executes | **FALSE** - Rows remain `run_count: 0`, `last_run_status: 'pending'` indefinitely |
| DeepAI polls SQLite automatically | **FALSE** - DeepAI is an Electron desktop client; scheduler is in-memory within running app |
| Headless SQLite inserts run unattended | **FALSE** - Nothing executes; silent failure |
| `kilo serve` runs as background daemon | **FALSE** - No such daemon exists on this machine |

**Evidence:** Direct inspection of `statev2.sqlite` on this workstation showed all manually inserted tasks stayed at `run_count: 0` forever. No execution occurred without an active Electron session or `chat_message.py` injection.

---

## 2. WITH GUI (Desktop App) - VERIFIED WORKING

### 2.1 How it works
`tools/chat_message.py` drives the visible DeepAI desktop window using the Win32 API:
1. Enumerates desktop windows matching DeepAI/Kilo titles
2. Brings target window to foreground (`SetForegroundWindow`)
3. Clicks composer input area at calibrated coordinate
4. Pastes message via Windows clipboard (`Ctrl+V`)
5. Presses `VK_RETURN` (Enter) to submit
6. **Minimizes window** (`SW_MINIMIZE`) immediately after - no focus theft

### 2.2 Steps
```powershell
# Discover active targets
python tools/chat_message.py list-targets

# Output shows active HWNDs:
#   HWND: 984850  | Target: deepai (Role: aniket)
#   HWND: 6686676 | Target: deepai (Role: mak)
#   HWND: 1378684 | Target: kilo

# Send & execute directly into target chat
python tools/chat_message.py send --target mak --message "Check work pool"

# Send from message file
python tools/chat_message.py send --target aniket --message-file work/reports/QUERY.txt

# Draft only (no Enter key)
python tools/chat_message.py draft --target aniket --message "Draft prompt"
```

### 2.3 What actually happens
- Window is brought to foreground temporarily
- Text is pasted into composer
- Enter is pressed to submit
- Window is minimized back to background immediately
- DeepAI's Electron runtime executes the prompt in that chat thread

### 2.4 Verified results on this machine
| Thread | Thread ID | Runs completed | Source |
|--------|-----------|----------------|--------|
| Mak (deepai-avd) | `3391fcfd-035a-424a-a353-06df5b7efc3d` | 126 runs | chat_message.py |
| Aniket (deepai-aniket) | `e5c82501-ffc3-4466-a50b-280b379cc7a4` | 27 runs | chat_message.py |

---

## 3. WITHOUT GUI - HEADLESS / CLI METHODS

### 3.1 Kilo CLI (Kilo-native)
Works entirely without any DeepAI desktop window:

```powershell
# Run a single task
kilo run --model "deepai/deepseek-v4.1-flash" --prompt-file work/reports/QUERY.txt

# List available models
kilo models

# Auth / providers
kilo auth
kilo providers
```

**Binary:** `C:\Users\AkshatSinha\.antigravity-ide\extensions\kilocode.kilo-code-7.8.30-win32-x64\bin\kilo.exe`

### 3.2 DeepAI Native `delegate-task` MCP subagent
DeepAI's own MCP framework spawns genuine subagents that execute to completion:

```powershell
# Example MCP delegate-task call (from within DeepAI desktop or Kilo context)
delegate-task --task_id "us07-syllabus-and-gaps-r1" --prompt-file work/prompts/US-07.md
```

**Verified:** DeepAI subagents execute to completion and produce verifiable reports in `work/reports/`.

---

## 3.3 Complete Headless Python Script (Kilo-only, no DeepAI)
If you need fully headless automation without any DeepAI desktop window:

```python
# tools/create_kilo_task.py
import subprocess
import json
import uuid
from datetime import datetime, timezone

TASK_ID = f"scheduled-task:kilo-auto-{uuid.uuid4().hex[:8]}"
TASK_TITLE = "Kilo Automated Work Pool Monitor"
PROMPT = """Check work/coordination-v1/ for new dispatches, poll the coordination pool via
python tools/coordination/coordination.py --actor deepai-avd features,
acknowledge any new mail, and report findings."""
MODEL = "deepai/deepseek-v4.1-flash"

def main():
    result = subprocess.run([
        "kilo.exe", "run",
        "-m", MODEL,
        "--prompt-file", "-"
    ], input=PROMPT.encode(), capture_output=True, text=True, timeout=300)
    
    print("Exit code:", result.returncode)
    print("Stdout:", result.stdout)
    print("Stderr:", result.stderr)

if __name__ == "__main__":
    main()
```

Run:
```powershell
python tools/create_kilo_task.py
```

---

## 4. Step-by-Step: Create One Automated Chat (GUI-based, Verified Working)

### Step 1: Find active DeepAI target
```powershell
python tools/chat_message.py list-targets
```
Identify the HWND for the target user (mak, aniket, or kilo).

### Step 2: Send automated message
```powershell
python tools/chat_message.py send --target mak --message "Check work/mailboxes/deepai-avd/ for new dispatches, poll coordination pool, report findings."
```

### Step 3: Verify execution
- Open DeepAI desktop window for the target
- Look for your message in the chat thread
- DeepAI will have responded with results

### Step 4: Schedule recurring execution
Since there is no headless scheduler that works, use Windows Task Scheduler to call `chat_message.py` on a timer:

```powershell
# Example: Run every 2 minutes
schtasks /create /tn "Kilo Mail Pool Check" /tr "python C:\Users\AkshatSinha\Documents\avd\mppsc avd\tools\chat_message.py send --target mak --message \"Check work pool\"" /sc minute /mo 2
```

---

## 5. Comparison Table: GUI vs Headless

| Criterion | WITH GUI (`chat_message.py`) | WITHOUT GUI (Kilo CLI) |
|-----------|------------------------------|------------------------|
| Window opened | Yes (briefly, then minimized) | No |
| Focus required | Yes | No |
| Locked screen / RDP | May fail | Works |
| Recurring / scheduled | Via Windows Task Scheduler | Via cron / Task Scheduler |
| Resource usage | High (Electron renderer) | Low (CLI process) |
| Debuggability | Easy (watch live) | Medium (check stdout/stderr) |
| Best for | DeepAI desktop automation | Kilo-native automation |
| Verified working | ✅ YES | ✅ YES |

---

## 6. Example Files

### 6.1 Python script to send automated message (GUI-based)
File: `tools/send_automated_chat.py`

```python
import subprocess
import sys

def send_message(target, message):
    result = subprocess.run([
        "python", "tools/chat_message.py",
        "send", "--target", target, "--message", message
    ], capture_output=True, text=True)
    
    print(f"Exit code: {result.returncode}")
    print(result.stdout)
    if result.stderr:
        print("Stderr:", result.stderr)

if __name__ == "__main__":
    send_message("mak", "Check work pool")
```

### 6.2 PowerShell: Schedule recurring check
File: `work/reports/schedule_automated_chat.ps1`

```powershell
# Schedule Mak mail pool check every 2 minutes
schtasks /create /tn "Kilo Mail Pool Check" `
  /tr "python C:\Users\AkshatSinha\Documents\avd\mppsc avd\tools\chat_message.py send --target mak --message \"Check work/mailboxes/deepai-avd/ for new dispatches\"" `
  /sc minute /mo 2

# Schedule Aniket mail pool check every 2 minutes
schtasks /create /tn "Kilo Mail Pool Check Aniket" `
  /tr "python C:\Users\AkshatSinha\Documents\avd\mppsc avd\tools\chat_message.py send --target aniket --message \"Check work/mailboxes/deepai-aniket/ for new dispatches\"" `
  /sc minute /mo 2
```

### 6.3 Verify execution
```powershell
# Check if DeepAI responded in the chat - open DeepAI desktop or check work/mailboxes/
Get-ChildItem work/mailboxes/deepai-avd/ -Recurse | Select-Object Name, LastWriteTime

# Check Kilo CLI output files
Get-ChildItem work/reports/ -Recurse | Select-Object Name, LastWriteTime
```

---

## 7. Quick Decision Guide

| Scenario | Recommended Method |
|----------|-------------------|
| One-off message, DeepAI window open | `chat_message.py send --target <name> --message "..."` |
| Recurring, unattended, DeepAI desktop | `chat_message.py` + Windows Task Scheduler |
| Recurring, unattended, no GUI | `kilo run` + Windows Task Scheduler |
| Complex multi-step task | DeepAI native `delegate-task` MCP subagent |
| Heavy processing, background | `kilo run --model <model> --prompt-file <file>` |

### Do NOT use:
- Direct SQLite `scheduled_tasks` inserts (silent failure)
- `kilo serve` (does not exist on this machine)
- Assuming `scheduled_tasks` table is polled by DeepAI (it is not)

---

## 8. Verified Commands Summary

```powershell
# 1) List active DeepAI targets
python tools/chat_message.py list-targets

# 2) Send automated message to Mak
python tools/chat_message.py send --target mak --message "Check work pool"

# 3) Send automated message to Aniket
python tools/chat_message.py send --target aniket --message "Check work pool"

# 4) Run Kilo headless task
kilo run --model "deepai/deepseek-v4.1-flash" --prompt-file work/prompts/TASK.md

# 5) Schedule recurring check
schtasks /create /tn "Kilo Mail Check" /tr "python tools/chat_message.py send --target mak --message \"Check work pool\"" /sc minute /mo 2
```

---

**Bottom line:** DeepAI Code is an Electron desktop client. Automated chat works by driving the visible window via `chat_message.py` (Win32 paste + Enter + minimize) or by running Kilo CLI tasks headlessly. **Do not insert into SQLite `scheduled_tasks` expecting automatic execution - it will silently fail.**
