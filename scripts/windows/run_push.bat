@echo off
cd /d "f:\Code by Akshat\mppsc"

echo ====================================================
echo [1/4] Discarding local edits to run_commit.bat to unblock merge...
echo ====================================================
git restore run_commit.bat
if %ERRORLEVEL% NEQ 0 (
    echo [WARNING] Failed to restore run_commit.bat, proceeding...
)

echo.
echo ====================================================
echo [2/4] Pulling remote arena/fee670f7-mp branch...
echo ====================================================
git pull origin arena/fee670f7-mp
if %ERRORLEVEL% NEQ 0 (
    echo.
    echo ****************************************************
    echo [ERROR] Git pull encountered an error!
    echo ****************************************************
    goto :END
)

echo.
echo ====================================================
echo [3/4] Merging feature/ch02-making-audit...
echo ====================================================
git merge feature/ch02-making-audit -m "merge: integrate visual specs and sanitized audit into arena"
if %ERRORLEVEL% NEQ 0 (
    echo.
    echo ****************************************************
    echo [ERROR] Git merge encountered an error!
    echo ****************************************************
    goto :END
)

echo.
echo ====================================================
echo [4/4] Pushing to Arena AI (origin/arena/fee670f7-mp)...
echo ====================================================
git push origin arena/fee670f7-mp
if %ERRORLEVEL% NEQ 0 (
    echo.
    echo ****************************************************
    echo [ERROR] Git push encountered an error!
    echo ****************************************************
    goto :END
)

echo.
echo ====================================================
echo SUCCESS! All changes merged and pushed to Arena AI.
echo ====================================================

:END
echo.
pause
