@echo off
cd /d "f:\Code by Akshat\mppsc"

echo ====================================================
echo [1/5] Fetching all latest updates from origin...
echo ====================================================
git fetch origin
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] git fetch origin failed.
    goto :FAIL
)

echo.
echo ====================================================
echo [2/5] Pulling latest code on arena/fee670f7-mp...
echo ====================================================
git checkout arena/fee670f7-mp
git pull origin arena/fee670f7-mp
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] git pull on arena branch failed.
    goto :FAIL
)

echo.
echo ====================================================
echo [3/5] Switching to main branch...
echo ====================================================
git checkout main 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo [INFO] Creating local main tracking origin/main...
    git checkout -b main origin/main
) else (
    echo [INFO] Pulling latest origin/main...
    git pull origin main
)
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Failed to switch or pull main branch.
    goto :FAIL
)

echo.
echo ====================================================
echo [4/5] Merging arena/fee670f7-mp into main...
echo ====================================================
git merge arena/fee670f7-mp -m "merge(main): integrate latest chapter 01 visual compendium, multi-agent prompts, and gap analysis"
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Merge conflict occurred during merge into main.
    goto :FAIL
)

echo.
echo ====================================================
echo [5/5] Pushing merged changes to origin/main...
echo ====================================================
git push origin main
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] git push origin main failed.
    goto :FAIL
)

echo.
echo ====================================================
echo Returning to arena/fee670f7-mp...
echo ====================================================
git checkout arena/fee670f7-mp

echo.
echo ====================================================
echo SUCCESS: main is now completely updated and synced with arena!
echo ====================================================
pause
exit /b 0

:FAIL
echo.
echo ====================================================
echo OPERATION FAILED. Please review the output above.
echo ====================================================
pause
exit /b 1
