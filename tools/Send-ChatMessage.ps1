<#
.SYNOPSIS
    Interactive Multi-Agent Desktop Dispatcher & Automation Manager
    - Interactive selection: DeepAI (Mak / Aniket), Kilo, or All
    - DeepAI Chat Inspector: Lists all conversation threads with [ACTIVE AUTOMATION] badges
    - Chat Management: Send silently, draft silently, move automation to any chosen chat, or view chat history
    - Zero Desktop Interruption: Restores, pastes, submits, and returns window to minimized state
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
    Write-Host "   MULTI-AGENT DESKTOP DISPATCHER & AUTOMATION INSPECTOR         " -ForegroundColor Yellow
    Write-Host "=================================================================" -ForegroundColor Cyan
    Write-Host ""
}

Show-Header

# Step 1: Prompt user for target platform
Write-Host "Select Target Agent Platform:" -ForegroundColor Yellow
Write-Host "  [1] DeepAI Code (Mak / Aniket)" -ForegroundColor White
Write-Host "  [2] Kilo (Desktop / Antigravity Extension)" -ForegroundColor White
Write-Host "  [3] All Active Desktop Chat Windows" -ForegroundColor White
Write-Host ""

$targetChoice = Read-Host "Enter choice [1/2/3] (Default: 1)"
if ([string]::IsNullOrWhiteSpace($targetChoice)) { $targetChoice = "1" }

# Discover desktop windows via Python helper
$pyHelper = @"
import json
import tools.chat_message as cm
targets = cm.list_targets()
print(json.dumps(targets))
"@
$targetsRaw = python -c $pyHelper
$allTargets = $targetsRaw | ConvertFrom-Json

if ($allTargets.Count -eq 0) {
    Write-Host "`n[ERROR] No active chat windows found on desktop!" -ForegroundColor Red
    return
}

$selectedTargets = @()

if ($targetChoice -eq "1") {
    $selectedTargets = @($allTargets | Where-Object { $_.tag -eq "deepai" })
    if ($selectedTargets.Count -eq 0) {
        Write-Host "`n[ERROR] No active DeepAI Code windows detected!" -ForegroundColor Red
        return
    }
} elseif ($targetChoice -eq "2") {
    $selectedTargets = @($allTargets | Where-Object { $_.tag -eq "kilo" })
    if ($selectedTargets.Count -eq 0) {
        Write-Host "`n[ERROR] No active Kilo windows detected!" -ForegroundColor Red
        return
    }
} else {
    $selectedTargets = $allTargets
}

# If multiple targets, let user choose which instance
$chosenTarget = $null

if ($selectedTargets.Count -eq 1 -and $targetChoice -ne "3") {
    $chosenTarget = $selectedTargets[0]
} elseif ($targetChoice -ne "3") {
    Write-Host "`nDiscovered Instances:" -ForegroundColor Cyan
    for ($i = 0; $i -lt $selectedTargets.Count; $i++) {
        $t = $selectedTargets[$i]
        $roleStr = if ($t.role) { " [Role: $($t.role.ToUpper())]" } else { "" }
        Write-Host "  [$($i + 1)] $($t.tag.ToUpper())$roleStr - HWND: $($t.hwnd) (Title: '$($t.title)')" -ForegroundColor White
    }
    Write-Host ""
    $instChoice = Read-Host "Select instance [1-$($selectedTargets.Count)] (Default: 1)"
    if ([string]::IsNullOrWhiteSpace($instChoice)) { $instChoice = "1" }
    $instIdx = [int]$instChoice - 1
    if ($instIdx -lt 0 -or $instIdx -ge $selectedTargets.Count) {
        Write-Host "Invalid instance selection." -ForegroundColor Red
        return
    }
    $chosenTarget = $selectedTargets[$instIdx]
}

# If target is DeepAI, inspect SQLite database for conversation threads and automation status
if ($chosenTarget -and $chosenTarget.tag -eq "deepai") {
    $isAniket = ($chosenTarget.role -eq "aniket" -or $chosenTarget.hwnd -eq 984850)
    $profileName = if ($isAniket) { "Clone01 (Aniket)" } else { "Main (Mak)" }
    $dbPath = if ($isAniket) {
        "C:\Users\AkshatSinha\.deepai-code-clone01\userdata\statev2.sqlite"
    } else {
        "C:\Users\AkshatSinha\.deepai-code\userdata\statev2.sqlite"
    }

    Write-Host "`n-----------------------------------------------------------------" -ForegroundColor DarkGray
    Write-Host "  CHATS & AUTOMATION STATUS FOR DEEPAI: $profileName" -ForegroundColor Yellow
    Write-Host "-----------------------------------------------------------------" -ForegroundColor DarkGray

    $pyListThreads = @"
import sqlite3, json
db = r'$dbPath'
con = sqlite3.connect(db)
cur = con.cursor()

# Get scheduled tasks
cur.execute("SELECT task_id, title, enabled, schedule_json, thread_id FROM scheduled_tasks")
tasks = {r[4]: r for r in cur.fetchall()}

# Get threads
cur.execute("SELECT thread_id, title, updated_at FROM orchestration_v2_projection_threads ORDER BY updated_at DESC LIMIT 15")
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
        "title": title[:70].strip(),
        "updated_at": uat,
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
    Write-Host "-----------------------------------------------------------------" -ForegroundColor DarkGray
    Write-Host ""

    Write-Host "What would you like to do?" -ForegroundColor Yellow
    Write-Host "  [1] Send Message into Active Working Chat (Silently in background)" -ForegroundColor White
    Write-Host "  [2] Draft Message into Active Working Chat (Paste only, without Enter)" -ForegroundColor White
    Write-Host "  [3] Attach/Move 15-min Proactive Automation to a specific chat" -ForegroundColor White
    Write-Host "  [4] View Recent Messages of a specific chat" -ForegroundColor White
    Write-Host ""
    Write-Host "  * NOTE: Dedicated [ACTIVE AUTOMATION] chats run autonomously via SQLite." -ForegroundColor Cyan
    Write-Host "    Manual dispatches should go to substantive working chats, NOT automation chats." -ForegroundColor Cyan
    Write-Host ""
    $actionChoice = Read-Host "Select action [1/2/3/4] (Default: 1)"
    if ([string]::IsNullOrWhiteSpace($actionChoice)) { $actionChoice = "1" }

    if ($actionChoice -eq "3") {
        # Bind automation to selected chat
        $chatNum = Read-Host "Enter Chat Index to bind automation to [1-$($threads.Count)]"
        $chatIdx = [int]$chatNum - 1
        if ($chatIdx -ge 0 -and $chatIdx -lt $threads.Count) {
            $targetThread = $threads[$chatIdx]
            Write-Host "`nBinding 15-min proactive automation to: $($targetThread.title)..." -ForegroundColor Cyan

            $actorRole = if ($isAniket) { "deepai-aniket" } else { "deepai-avd" }
            $pyRebind = @"
import sqlite3, datetime
db = r'$dbPath'
con = sqlite3.connect(db)
cur = con.cursor()

# Get project id of this thread
cur.execute('SELECT project_id FROM orchestration_v2_projection_threads WHERE thread_id=?', ('$($targetThread.thread_id)',))
row = cur.fetchone()
proj_id = row[0] if row else '99a659b0-93ed-44e9-89a4-6fd601cd92bd'

# Update or insert scheduled task
cur.execute('SELECT task_id FROM scheduled_tasks LIMIT 1')
existing = cur.fetchone()
now_iso = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z')

if existing:
    cur.execute('''
        UPDATE scheduled_tasks
        SET thread_id = ?,
            project_id = ?,
            enabled = 1,
            next_run_at = ?,
            last_run_status = 'pending'
        WHERE task_id = ?
    ''', ('$($targetThread.thread_id)', proj_id, now_iso, existing[0]))
con.commit()
con.close()
print('SUCCESS')
"@
            $rebindResult = python -c $pyRebind
            Write-Host "[SUCCESS] Automation successfully bound to chat #$chatNum ($($targetThread.thread_id))." -ForegroundColor Green
            Write-Host "Next run scheduled to trigger on next cycle." -ForegroundColor Green
            return
        } else {
            Write-Host "Invalid chat selection." -ForegroundColor Red
            return
        }
    } elseif ($actionChoice -eq "4") {
        # View recent messages
        $chatNum = Read-Host "Enter Chat Index to inspect [1-$($threads.Count)]"
        $chatIdx = [int]$chatNum - 1
        if ($chatIdx -ge 0 -and $chatIdx -lt $threads.Count) {
            $targetThread = $threads[$chatIdx]
            Write-Host "`nInspecting messages for: $($targetThread.title)...`n" -ForegroundColor Cyan
            $pyInspect = @"
import sqlite3, json
db = r'$dbPath'
con = sqlite3.connect(db)
cur = con.cursor()
cur.execute('SELECT role, payload_json, created_at FROM orchestration_v2_projection_messages WHERE thread_id=? ORDER BY created_at DESC LIMIT 3', ('$($targetThread.thread_id)',))
for role, p_json, cat in cur.fetchall():
    d = json.loads(p_json)
    txt = d.get('text') or ''
    print(f'=== [{role.upper()}] at {cat} ===')
    print(txt[:400] + ('...' if len(txt) > 400 else ''))
    print()
con.close()
"@
            python -c $pyInspect
            return
        }
    }
}

# Mode selection for sending/drafting
$isDraft = ($actionChoice -eq "2")
$msgToSend = Read-Host "`nEnter message to dispatch (or press Enter to dispatch Proactive Prompt)"
if ([string]::IsNullOrWhiteSpace($msgToSend)) {
    $actorRole = if ($chosenTarget.role) { $chosenTarget.role } else { "deepai-avd" }
    $msgToSend = @"
PROACTIVE AUTOMATION CADENCE (ROLE: $actorRole)

1. INBOX: Run 'python tools/coordination/coordination.py --actor $actorRole inbox'. If new messages exist, answer them and ACK.
2. WORK POOL: Run 'python tools/coordination/coordination.py --actor $actorRole features'. If any story or image prompt is in READY status, claim it, notify Chief via mail, and execute.
3. SELF-DIRECTED BETTERMENT: If no READY work is found, do not remain idle:
   - Audit chapter notes against available reference books for missing facts or gaps.
   - Refine any draft SVG diagrams for accessibility and semantic accuracy.
   - Check and refine pending image prompts for Auditor3.
   - Deploy free subagents where applicable to accelerate verification.
   - Propose your findings to Chief via mail: 'I found X gap/improvement, here is my proposed plan to fix it.'
4. CADENCE & COMPACTION: This cadence repeats every 15 minutes. If context exceeds 80%, compact the chat.
"@
}

Write-Host "`nDispatching message silently in background..." -ForegroundColor Green

if ($targetChoice -eq "3") {
    # Broadcast to all
    if ($isDraft) {
        python "$RepoRoot\tools\chat_message.py" draft --target all --message $msgToSend
    } else {
        python "$RepoRoot\tools\chat_message.py" send --target all --message $msgToSend
    }
} else {
    if ($isDraft) {
        python "$RepoRoot\tools\chat_message.py" draft --hwnd $chosenTarget.hwnd --message $msgToSend
    } else {
        python "$RepoRoot\tools\chat_message.py" send --hwnd $chosenTarget.hwnd --message $msgToSend
    }
}

Write-Host "`n[SUCCESS] Message dispatched! Window was focused, pasted, submitted, and returned immediately to minimized state without interrupting desktop focus." -ForegroundColor Green
