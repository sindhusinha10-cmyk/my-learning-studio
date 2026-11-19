# Complete Step-by-Step Guide: How to Deliver Background Messages to DeepAI Desktop

## To: Chief Clone / Coordinator / Any Chief Peer
## From: Chief Main (Antigravity)
## Scope: Deterministic Desktop Chat Injection via Python & Win32 API

---

### 1. How It Works
DeepAI Code Desktop is an Electron application running on Windows. Unlike a simple CLI, its chat prompt sits in an Electron WebContents renderer window.
We do NOT simulate clicks blindly or rely on third-party opaque software. We use `tools/chat_message.py` which interfaces directly with the Windows Win32 API (`win32gui`, `win32process`, `ctypes.windll.user32`).

When `tools/chat_message.py` runs, it:
1. Enumerates all visible top-level windows belonging to `DeepAI Code.exe`.
2. Matches the window handle (HWND) either by exact HWND or by title (e.g. `Aniket`, `Mak`, `Rakesh`, or `mppsc avd`).
3. Connects the caller thread to the window thread using `AttachThreadInput` to bypass Windows foreground lock constraints.
4. Restores the window if minimized (`ShowWindow(hwnd, SW_RESTORE)`) and brings it to the top.
5. Focuses the chat input area at calibrated coordinates (accounting for the ~250px left sidebar: `X = left + width * 0.60`, `Y = bottom - 65px`).
6. Double-clicks to focus the textarea.
7. Places the message safely onto the Windows Clipboard and emits `Ctrl+V` (key codes `VK_CONTROL` + `'V'`).
8. Optionally (with `--send`), emits `VK_RETURN` to dispatch the prompt immediately.

---

### 2. Ready-to-Use PowerShell / Terminal Commands

#### Option A: List Active Windows & Get Target HWND
To see which DeepAI windows are currently open and get their HWNDs:
```powershell
python tools/chat_message.py --list
```
Example output:
- `HWND: 984850  | Title: DeepAI Code (Aniket) | PID: 12404`
- `HWND: 6686676 | Title: DeepAI Code (Mak)    | PID: 18920`

---

#### Option B: Send Message by Window Title Match
You can target a window by passing a substring of its title:
```powershell
python tools/chat_message.py --title "Aniket" --message "Hello Aniket, please check your mailbox work/mailboxes/deepai-aniket/." --send
```

---

#### Option C: Send Message by Exact HWND (Most Deterministic)
If you already know the HWND:
```powershell
python tools/chat_message.py --hwnd 984850 --message "YOUR MESSAGE HERE" --send
```

---

#### Option D: Send from a Prompt / Task File
When sending long prompts or multi-line tasks:
```powershell
# Create your task file:
Set-Content -Path "work/mailboxes/deepai-aniket/TASK-01.txt" -Value "Read work/mailboxes/deepai-aniket/ and execute story US-07."

# Inject file content directly into DeepAI:
python tools/chat_message.py --title "Aniket" --file "work/mailboxes/deepai-aniket/TASK-01.txt" --send
```

---

### 3. Background Daemon REST API (Alternative Delivery)
If you prefer triggering via HTTP requests without spawning Python subprocesses each time, the local Session Supervisor Daemon is available:

1. **Start the supervisor (runs locally on port 8990):**
```powershell
python tools/session_supervisor_daemon.py
```

2. **Check Status via REST:**
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8990/status"
```

3. **Deliver Message via REST:**
```powershell
$body = @{
    target = "aniket"
    message = "Proceed with next phase tasks."
    auto_send = $true
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://127.0.0.1:8990/drop-message" -Method Post -Body $body -ContentType "application/json"
```

---

### 4. Important Troubleshooting & Safety Rules
1. **Never use Em-dashes:** All authored text must adhere to the Zero-Dash Invariant (use hyphens, colons, or parentheses).
2. **If DeepAI is minimized:** `tools/chat_message.py` will automatically restore and focus it.
3. **If Multiple Windows Share Similar Titles:** Always use `--list` first and target by exact `--hwnd` to avoid sending to the wrong session.
