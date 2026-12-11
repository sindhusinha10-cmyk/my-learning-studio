<#
.SYNOPSIS
    Clears Freebuff Desktop and CLI local account data for account switching.

.DESCRIPTION
    Freebuff stores account credentials on their servers, but local profile data,
    OAuth tokens in Windows Credential Manager, and project databases can prevent
    clean account switching. This script removes all local traces.

.NOTES
    Run as Administrator for Credential Manager access.
    Backup any important project data first (the .freebuff folder in projects).
#>

$ErrorActionPreference = "Stop"

Write-Host "=== Freebuff Account Switcher ===" -ForegroundColor Cyan
Write-Host "This will remove ALL local Freebuff data." -ForegroundColor Yellow
Write-Host "Account credentials on Freebuff servers are NOT affected." -ForegroundColor Yellow
Write-Host ""

$confirm = Read-Host "Continue? (y/N)"
if ($confirm -notmatch '^[yY]$') {
    Write-Host "Aborted." -ForegroundColor Red
    exit 1
}

$profilePath = "$env:USERPROFILE\.config\freebuff-desktop"
$appDataLogs = "$env:APPDATA\Freebuff\logs"
$cliConfigPath = "$env:USERPROFILE\.config\manicode"
$freebuffAuthPath = "$env:USERPROFILE\.config\freebuff-auth"

$deleted = @()
$errors = @()

function Remove-Path {
    param($path, $label)
    if (Test-Path -LiteralPath $path) {
        try {
            Remove-Item -LiteralPath $path -Recurse -Force -ErrorAction Stop
            $deleted += "$label: $path"
            Write-Host "✓ Deleted: $label" -ForegroundColor Green
        } catch {
            $errors += "$label: $($_.Exception.Message)"
            Write-Host "✗ Failed: $label - $($_.Exception.Message)" -ForegroundColor Red
        }
    } else {
        Write-Host "○ Not found: $label" -ForegroundColor Gray
    }
}

# 1. Freebuff Desktop profile (main account data)
Remove-Path $profilePath "Freebuff Desktop profile"

# 2. Freebuff Desktop app logs
Remove-Path $appDataLogs "Freebuff app logs"

# 3. Freebuff CLI config
Remove-Path $cliConfigPath "Freebuff CLI config"

# 4. Freebuff Auth multi-account manager (if used)
Remove-Path $freebuffAuthPath "Freebuff Auth profiles"

# 5. Windows Credential Manager - Freebuff/Codebuff entries
Write-Host "`n=== Windows Credential Manager ===" -ForegroundColor Cyan
try {
    $creds = cmdkey /list | Select-String -Pattern 'freebuff|codebuff|manicode' -SimpleMatch
    if ($creds) {
        $creds | ForEach-Object {
            $line = $_.ToString().Trim()
            if ($line -match 'Target:\s+(.+)') {
                $target = $matches[1].Trim()
                try {
                    cmdkey /delete:$target | Out-Null
                    $deleted += "Credential: $target"
                    Write-Host "✓ Deleted credential: $target" -ForegroundColor Green
                } catch {
                    $errors += "Credential $target: $($_.Exception.Message)"
                    Write-Host "✗ Failed credential: $target" -ForegroundColor Red
                }
            }
        }
    } else {
        Write-Host "○ No Freebuff/Codebuff credentials found" -ForegroundColor Gray
    }
} catch {
    Write-Host "⚠ Credential Manager access requires Admin" -ForegroundColor Yellow
    $errors += "Credential Manager: $($_.Exception.Message)"
}

# 6. Optional: Project .freebuff folders (uncomment if needed)
# Write-Host "`n=== Project .freebuff folders ===" -ForegroundColor Cyan
# Get-ChildItem -Path $env:USERPROFILE -Recurse -Directory -Name -Filter ".freebuff" -ErrorAction SilentlyContinue | ForEach-Object {
#     $full = Join-Path $env:USERPROFILE $_
#     Remove-Path $full "Project .freebuff: $_"
# }

# Summary
Write-Host "`n=== Summary ===" -ForegroundColor Cyan
if ($deleted.Count -gt 0) {
    Write-Host "Deleted ($($deleted.Count)):" -ForegroundColor Green
    $deleted | ForEach-Object { Write-Host "  $_" }
}
if ($errors.Count -gt 0) {
    Write-Host "Errors ($($errors.Count)):" -ForegroundColor Red
    $errors | ForEach-Object { Write-Host "  $_" }
}
if ($deleted.Count -eq 0 -and $errors.Count -eq 0) {
    Write-Host "Nothing to clean." -ForegroundColor Gray
}

Write-Host "`n=== Next Steps ===" -ForegroundColor Cyan
Write-Host "1. Restart Freebuff Desktop app" -ForegroundColor White
Write-Host "2. Sign in with your new account" -ForegroundColor White
Write-Host "3. If using Freebuff Auth: run 'freebuff-auth add' to register new account" -ForegroundColor White

Write-Host "`nDone." -ForegroundColor Cyan