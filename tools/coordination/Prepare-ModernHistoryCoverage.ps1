<#
Preparation-only handoff for the Owner's Windows host. This script does NOT click,
paste, send, invoke Python or assert worker delivery. The inspected factory adapter
uses coordinate clicks and lacks conversation/delivery verification; see R2-030.
Python remains the required automation implementation. This thin PowerShell helper
only packages a UTF-8 prompt after Chief's reply. No credentials are read.
#>
[CmdletBinding()]
param(
    [string]$RepositoryRoot = (Join-Path $PSScriptRoot '..\..'),
    [Parameter(Mandatory=$true)][ValidateNotNullOrEmpty()][string]$TargetSession,
    [string]$OutputDirectory = (Join-Path $env:TEMP 'ModernHistoryCoverageHandoff')
)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$root = (Resolve-Path -LiteralPath $RepositoryRoot).Path
$promptPath = Join-Path $root 'work\researcher-2\MODERN-HISTORY-COVERAGE-WORKER-PROMPT-030.txt'
$planPath = Join-Path $root 'work\coordination-v1\prompts\MODERN-HISTORY-END-TO-END-SOURCE-TO-REVIEWABLE-BOOK-030.md'
if (-not (Test-Path -LiteralPath $promptPath -PathType Leaf)) { throw 'Coverage prompt missing. Adopt the published R2-030 files first.' }
if (-not (Test-Path -LiteralPath $planPath -PathType Leaf)) { throw 'Full directive missing. Adopt the published R2-030 files first.' }
# TargetSession is metadata only, never interpolated into executable commands.
if ($TargetSession.Length -gt 160 -or $TargetSession -match '[\r\n]') { throw 'Use a single bounded registered session label.' }
$id = 'R2-030-' + [Guid]::NewGuid().ToString('N')
$destination = Join-Path $OutputDirectory $id
[void](New-Item -ItemType Directory -Path $destination -Force)
$utf8 = New-Object System.Text.UTF8Encoding($false)
$text = [System.IO.File]::ReadAllText($promptPath)
$packet = "Delivery ID: $id`nIntended session (NOT verified): $TargetSession`nStatus: PREPARED_ONLY_NOT_SENT`n`n$text"
$messageFile = Join-Path $destination 'coverage-message.txt'
[System.IO.File]::WriteAllText($messageFile, $packet, $utf8)
$receipt = [ordered]@{
    delivery_id = $id
    target_session = $TargetSession
    target_binding_verified = $false
    status = 'PREPARED_ONLY_NOT_SENT'
    created_at_utc = [DateTime]::UtcNow.ToString('o')
    message_file = $messageFile
    message_sha256 = (Get-FileHash -LiteralPath $messageFile -Algorithm SHA256).Hash.ToLowerInvariant()
    directive_sha256 = (Get-FileHash -LiteralPath $planPath -Algorithm SHA256).Hash.ToLowerInvariant()
    automation_execution = 'BLOCKED_PENDING_SAFE_ADAPTER_REVIEW_AND_REAL_TARGET_BINDING'
    reason = 'Inspected chat_message.py uses title matching and coordinate clicks, no receipt verification or durable delivery-ID deduplication. No program invoked.'
}
$receiptPath = Join-Path $destination 'prepared-receipt.json'
[System.IO.File]::WriteAllText($receiptPath, ($receipt | ConvertTo-Json -Depth 5), $utf8)
Write-Output "Prepared message file: $messageFile"
Write-Output "Prepared receipt: $receiptPath"
Write-Warning 'NOT SENT. No chat was selected or changed. Do not call this a completed wake or assignment. Chief must provide a reviewed adapter and confirmed conversation before an execution launcher is enabled.'
