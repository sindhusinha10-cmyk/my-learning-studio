@echo off
cd /d "f:\Code by Akshat\mppsc"

echo ===============================================================================
echo [SYNC TO AUDIT AI] Moving code from arena/fee670f7-mp to arena/edcf8c4f-mp
echo ===============================================================================

echo.
echo [1/6] Fetching remote origin updates...
git fetch origin
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] git fetch failed. Check connection.
    pause
    exit /b 1
)

echo.
echo [2/6] Ensuring local arena/fee670f7-mp is completely updated...
git checkout arena/fee670f7-mp
git pull origin arena/fee670f7-mp
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] git pull failed on arena/fee670f7-mp.
    pause
    exit /b 1
)

echo.
echo [3/6] Switching to Auditor branch (arena/edcf8c4f-mp)...
git checkout arena/edcf8c4f-mp 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo [INFO] Local branch not found. Checking remote tracking...
    git checkout -b arena/edcf8c4f-mp origin/arena/edcf8c4f-mp 2>nul
    if %ERRORLEVEL% NEQ 0 (
        echo [INFO] Remote branch not created yet. Spawning local branch from arena/fee670f7-mp...
        git checkout -b arena/edcf8c4f-mp arena/fee670f7-mp
    )
) else (
    echo [INFO] Pulling latest updates from origin/arena/edcf8c4f-mp...
    git pull origin arena/edcf8c4f-mp 2>nul
)

echo.
echo [4/6] Merging arena/fee670f7-mp into arena/edcf8c4f-mp...
git merge arena/fee670f7-mp -m "sync: transfer latest chapter 01 blueprints, visual prompts, and implementations to audit AI"
if %ERRORLEVEL% NEQ 0 (
    echo.
    echo *******************************************************************************
    echo [ERROR] Merge conflict occurred during merge into arena/edcf8c4f-mp!
    echo *******************************************************************************
    pause
    exit /b 1
)

echo.
echo [5/6] Pushing synchronized code to origin/arena/edcf8c4f-mp...
git push origin arena/edcf8c4f-mp
if %ERRORLEVEL% NEQ 0 (
    echo [WARNING] Direct push failed. Pushing with upstream tracking...
    git push -u origin arena/edcf8c4f-mp
)

echo.
echo [6/6] Switching back to Architect branch arena/fee670f7-mp...
git checkout arena/fee670f7-mp

echo.
echo ===============================================================================
echo SUCCESS: Code from arena/fee670f7-mp successfully transferred to arena/edcf8c4f-mp!
echo Audit AI now has the exact same code, blueprints, and files.
echo ===============================================================================
exit /b 0
