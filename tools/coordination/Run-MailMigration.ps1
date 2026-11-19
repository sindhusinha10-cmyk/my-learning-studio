param(
    [Parameter(Mandatory=$true)][string]$Actor,
    [string]$DataRoot = "work/coordination-v1/data",
    [Parameter(ValueFromRemainingArguments=$true)][string[]]$CommandArgs
)
$ErrorActionPreference = "Stop"
$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "../..")).Path
Push-Location $RepoRoot
try {
    & python tools/coordination/migrate_mail.py --root $DataRoot --repo . --actor $Actor @CommandArgs
    if ($LASTEXITCODE -ne 0) { throw "Migration failed: $LASTEXITCODE" }
} finally { Pop-Location }
