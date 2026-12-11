@echo off
setlocal enabledelayedexpansion
cd /d "f:\Code by Akshat\mppsc"

:loop
echo [%date% %time%] Sync cycle started...

REM Stage all actual file changes (not cache — git only tracks real files)
git add -A

REM Commit local changes if any
git diff --cached --quiet
if errorlevel 1 (
    echo [%date% %time%] Local changes detected, committing...
    git commit -m "Auto-sync local changes"
) else (
    echo [%date% %time%] No local changes to commit.
)

REM Fetch latest from remote
echo [%date% %time%] Fetching from origin...
git fetch origin

REM Try rebase with autostash to integrate remote changes
echo [%date% %time%] Rebasing onto origin/arena/deepai-master-factory...
git pull --rebase --autostash origin arena/deepai-master-factory
if errorlevel 1 (
    echo [%date% %time%] Rebase failed, aborting and trying merge...
    git rebase --abort 2>nul
    git pull origin arena/deepai-master-factory
    if errorlevel 1 (
        echo [%date% %time%] Merge failed — manual intervention needed, skipping push this cycle.
        goto skip_push
    )
)

REM Push to remote
echo [%date% %time%] Pushing to origin/arena/deepai-master-factory...
git push origin HEAD
if errorlevel 1 (
    echo [%date% %time%] Push failed — will retry next cycle.
) else (
    echo [%date% %time%] Push successful.
)

:skip_push
echo [%date% %time%] Sync cycle complete. Next sync in 5 minutes (Ctrl+C to stop)...
timeout /t 300 /nobreak >nul
goto loop
