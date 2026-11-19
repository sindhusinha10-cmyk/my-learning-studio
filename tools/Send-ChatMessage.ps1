<#
.SYNOPSIS
    Interactive Multi-Agent Desktop Chat Inspector & Dispatcher
    - Lists active desktop targets (Kilo, DeepAI Mak, DeepAI Aniket)
    - Lists all individual conversation threads inside DeepAI with clear [ACTIVE AUTOMATION] badges
    - Allows sending or drafting messages to specific windows or specific threads
    - Operates silently in the background without stealing user focus
#>

param(
    [string]$Target,
    [string]$Message,
    [switch]$DraftOnly
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $PSScriptRoot

function Show-Header {
    Clear-Host
    Write-Host "=================================================================" -ForegroundColor Cyan
    Write-Host "   MULTI-AGENT DESKTOP CHAT SENDER & AUTOMATION MANAGER          " -ForegroundColor Yellow
    Write-Host "=================================================================" -ForegroundColor Cyan
    Write-Host ""
}

Show-Header
Write-Host "[1/3] Discovering active desktop windows..." -ForegroundColor Green

# 1. Discover desktop windows via Python helper
$pyHelper = @"
import json
import tools.chat_message as cm
targets = cm.list_targets()
print(json.dumps(targets))
"@
$targetsRaw = python -c $pyHelper
$targets = $targetsRaw | ConvertFrom-Json

if ($targets.Count -eq 0) {
    Write-Host "No active chat windows found on desktop!" -ForegroundColor Red
    return
}

Write-Host "`nActive Desktop Windows:" -ForegroundColor Cyan
for ($i = 0; $i -lt $targets.Count; $i++) {
    $t = $targets[$i]
    $roleStr = if ($t.role) { " [Role: $($t.role.ToUpper())]" } else { "" }
    Write-Host "  [$i] $($t.tag.ToUpper())$roleStr - HWND: $($t.hwnd) (Title: '$($t.title)')" -ForegroundColor White
}
Write-Host ""

$selection = Read-Host "Select window index [0-$($targets.Count - 1)]"
$idx = [int]$selection
if ($idx -lt 0 -or $idx -ge $targets.Count) {
    Write-Host "Invalid selection." -ForegroundColor Red
    return
}

$chosen = $targets[$idx]
Write-Host "`nSelected: $($chosen.tag) (HWND: $($chosen.hwnd))" -ForegroundColor Green

# 2. If DeepAI window, list individual chats and automation states
if ($chosen.tag -eq "deepai") {
    $profileName = if ($chosen.role -eq "aniket" -or $chosen.hwnd -eq 984850) { "Clone01 (Aniket)" } else { "Main (Mak)" }
    $dbPath = if ($chosen.role -eq "aniket" -or $chosen.hwnd -eq 984850) {
        "C:\Users\AkshatSinha\.deepai-code-clone01\userdata\statev2.sqlite"
    } else {
        "C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite"
    }

    Write-Host "`n[2/3] Conversation Threads & Automation Status ($profileName):" -ForegroundColor Cyan

    $pyListThreads = @"
import sqlite3, os, json
db = r'$dbPath'
con = sqlite3.connect(db)
cur = con.cursor()

# Get scheduled tasks
cur.execute("SELECT task_id, title, enabled, schedule_json, thread_id FROM scheduled_tasks")
tasks = {r[4]: r for r in cur.fetchall()}

# Get threads
cur.execute("SELECT thread_id, title, updated_at FROM orchestration_v2_projection_threads ORDER BY updated_at DESC LIMIT 12")
threads = cur.fetchall()

result = []
for idx, (tid, title, uat) in enumerate(threads):
    has_auto = False
    auto_desc = ""
    if tid in tasks:
        t = tasks[tid]
        if t[2] == 1:
            has_auto = True
            auto_desc = t[1]
    result.append({
        "index": idx + 1,
        "thread_id": tid,
        "title": title[:65],
        "has_auto": has_auto,
        "auto_desc": auto_desc
    })
print(json.dumps(result))
con.close()
"@
    $threadsRaw = python -c $pyListThreads
    $threads = $threadsRaw | ConvertFrom-Json

    for ($j = 0; $j -lt $threads.Count; $j++) {
        $th = $threads[$j]
        if ($th.has_auto) {
            Write-Host "  [$($th.index)] " -NoNewline -ForegroundColor White
            Write-Host "[ACTIVE AUTOMATION: $($th.auto_desc)] " -NoNewline -ForegroundColor Green
            Write-Host "$($th.title)" -ForegroundColor Yellow
        } else {
            Write-Host "  [$($th.index)] " -NoNewline -ForegroundColor White
            Write-Host "[NO AUTOMATION] " -NoNewline -ForegroundColor DarkGray
            Write-Host "$($th.title)" -ForegroundColor White
        }
    }
}

# 3. Message Input & Silent Background Dispatch
Write-Host "`n[3/3] Message Dispatch" -ForegroundColor Cyan
Write-Host "Options:" -ForegroundColor Yellow
Write-Host "  [1] Send Message (Pastes & Submits with Enter silently in background)" -ForegroundColor White
Write-Host "  [2] Draft Only (Pastes text into composer without submitting)" -ForegroundColor White
Write-Host "  [3] Send from File" -ForegroundColor White
$mode = Read-Host "Select mode [1/2/3] (Default: 1)"

$msgToSend = ""
$filePath = ""

if ($mode -eq "3") {
    $filePath = Read-Host "Enter absolute or relative path to file"
    if (-not (Test-Path $filePath)) {
        Write-Host "File not found: $filePath" -ForegroundColor Red
        return
    }
} else {
    $msgToSend = Read-Host "Enter message text"
    if ([string]::IsNullOrWhiteSpace($msgToSend)) {
        Write-Host "Empty message. Aborted." -ForegroundColor Red
        return
    }
}

Write-Host "`nDispatching silently in background..." -ForegroundColor Green

if ($mode -eq "2") {
    # Draft
    if ($filePath) {
        python "$RepoRoot\tools\chat_message.py" draft --hwnd $chosen.hwnd --message-file $filePath
    } else {
        python "$RepoRoot\tools\chat_message.py" draft --hwnd $chosen.hwnd --message $msgToSend
    }
} else {
    # Send
    if ($filePath) {
        python "$RepoRoot\tools\chat_message.py" send --hwnd $chosen.hwnd --message-file $filePath
    } else {
        python "$RepoRoot\tools\chat_message.py" send --hwnd $chosen.hwnd --message $msgToSend
    }
}

Write-Host "`n[SUCCESS] Message dispatched. Window was restored, focused, pasted, and returned to minimized state." -ForegroundColor Green
