# Learning Studio Startup Commands (PowerShell)

Use this command in PowerShell from `C:\Users\AkshatSinha\Documents\avd\learning-studio` to safely start `paper new nov/step0/server.py` on port `8089` (no `C:\tmp\` droppers, no polling loops):

```powershell
$port = 8089
$venvPy = "paper new nov\step0\.venv\Scripts\python.exe"
$serverPy = "paper new nov\step0\server.py"
$lockFile = "paper new nov\runtime\step0\server.lock"

if (-not (Test-Path $venvPy)) {
    Write-Error "Missing venv python at $venvPy"
} elseif (-not (Test-Path $serverPy)) {
    Write-Error "Missing server script at $serverPy"
} else {
    $running = Get-CimInstance Win32_Process -ErrorAction SilentlyContinue |
        Where-Object { $_.Name -eq "python.exe" -and $_.CommandLine -like "*server.py*" }
    if ($running) {
        Write-Host "server.py is already running (PID: $($running.ProcessId -join ', ')) at http://127.0.0.1:$port/"
    } else {
        if (Test-Path $lockFile) {
            Remove-Item $lockFile -Force -ErrorAction SilentlyContinue
            Write-Host "Cleared stale server.lock"
        }
        Write-Host "Starting Learning Studio on http://127.0.0.1:$port/ ..."
        & $venvPy $serverPy --port $port
    }
}
```
