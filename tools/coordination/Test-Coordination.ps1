$ErrorActionPreference = "Stop"
$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "../..")).Path
Push-Location $RepoRoot
try {
    & python -m unittest discover -s tests/coordination -v
    if ($LASTEXITCODE -ne 0) { throw "Tests failed: $LASTEXITCODE" }
    & python tools/coordination/coordination.py --actor chief check
    if ($LASTEXITCODE -ne 0) { throw "Record validation failed: $LASTEXITCODE" }
} finally { Pop-Location }
