# Forward explicit commands; no automatic branch changes, push, or polling.
param(
    [Parameter(Mandatory=$true)][string]$Actor,
    [string]$DataRoot = "work/coordination-v1/data",
    [Parameter(ValueFromRemainingArguments=$true)][string[]]$CommandArgs
)
$ErrorActionPreference = "Stop"
$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "../..")).Path
Push-Location $RepoRoot
try {
    & python tools/coordination/coordination.py --root $DataRoot --actor $Actor @CommandArgs
    if ($LASTEXITCODE -ne 0) { throw "Coordination command failed: $LASTEXITCODE" }
} finally { Pop-Location }
