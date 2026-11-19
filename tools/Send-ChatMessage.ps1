<#
.SYNOPSIS
    Interactive Desktop Chat Sender & Automation Inspector
    Allows sending messages to Kilo or DeepAI (Mak / Aniket) without opening windows on screen.
    Shows active threads and scheduled automation status.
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

# 1. Discover Active Desktop Targets
Show-Header
Write-Host "[1/3] Discovering active desktop windows..." -ForegroundColor Green
$targetsJson = python "$RepoRoot\tools\chat_message.py" list-targets

# Parse targets via Python helper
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

# 2. Present Target Selection
Write-Host ""
Write-Host "Active Desktop Chat Targets:" -ForegroundColor Cyan
for ($i = 0; $i -lt $targets.Count; $i++) {
    $t = $targets[$i]
    $roleStr = if ($t.role) { " [Role: $($t.role)]" } else { "" }
    Write-Host "  [$i] $($t.tag.ToUpper())$roleStr - HWND: $($t.hwnd) (Title: '$($t.title)')" -ForegroundColor White
}
Write-Host ""

$selection = Read-Host "Select target index [0-$($targets.Count - 1)]"
$idx = [int]$selection
if ($idx -lt 0 -or $idx -ge $targets.Count) {
    Write-Host "Invalid selection." -ForegroundColor Red
    return
}

$chosen = $targets[$idx]
Write-Host ""
Write-Host "Selected: $($chosen.tag) (HWND: $($chosen.hwnd))" -ForegroundColor Green

# 3. If DeepAI, inspect Profile & Active Automation Tasks
if ($chosen.tag -eq "deepai") {
    Write-Host "`n[2/3] Checking profile database & scheduled automations..." -ForegroundColor Cyan
    
    $pyDbCheck = @"
import sqlite3, os
pid = $($chosen.hwnd)
# Check both main and clone profile statev2.sqlite
profiles = [
    ('Main (Mak)', r'C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite'),
    ('Clone01 (Aniket)', r'C:\Users\AkshatSinha\.deepai-code-clone01\userdata\statev2.sqlite')
]
for name, db in profiles:
    if os.path.exists(db):
        con = sqlite3.connect(db)
        cur = con.cursor()
        cur.execute("SELECT task_id, title, enabled, schedule_json, thread_id FROM scheduled_tasks")
        tasks = cur.fetchall()
        print(f'=== {name} ===')
        if not tasks:
            print('  No scheduled automation tasks.')
        for t in tasks:
            st = 'ENABLED' if t[2] == 1 else 'DISABLED'
            print(f'  [{st}] Task: {t[1]} (ID: {t[0][:20]}...)')
            # Check thread title
            cur.execute("SELECT title FROM orchestration_v2_projection_threads WHERE thread_id = ?", (t[4],))
            tr = cur.fetchone()
            thread_title = tr[0][:50] if tr else 'Unknown Thread'
            print(f'         Bound Chat: \"{thread_title}\"')
        con.close()
"@
    python -c $pyDbCheck
}

# 4. Message Input & Dispatch
Write-Host "`n[3/3] Message Dispatch" -ForegroundColor Cyan
Write-Host "Options:" -ForegroundColor Yellow
Write-Host "  [1] Send Message (Pastes & Submits with Enter silently)" -ForegroundColor White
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

Write-Host "`n[SUCCESS] Operation completed. Target window remains minimized in background." -ForegroundColor Green
