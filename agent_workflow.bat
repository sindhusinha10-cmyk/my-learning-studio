@echo off
setlocal enabledelayedexpansion
title Multi-Agent Workflow Hub (MPPSC Polity Factory)

:MENU
cls
echo ===============================================================================
echo                MULTI-AGENT OPERATIONAL WORKFLOW CONTROL HUB
echo ===============================================================================
echo  Active Repository: f:\Code by Akshat\mppsc
echo  Architect / Implementor Branch: arena/fee670f7-mp
echo  Chief Auditor / Validator Branch: arena/edcf8c4f-mp
echo  Production Release Branch:       main
echo ===============================================================================
echo.
echo  [1] SYNC TO AUDITOR: Move latest code from fee* to edcf8c4f (Audit AI)
echo  [2] PUSH ARCHITECT: Commit & push current fee* changes to origin
echo  [3] PULL ARCHITECT: Pull latest remote updates on fee* (Architect AI)
echo  [4] SYNC TO MAIN: Merge latest fee* code into main branch & push to origin
echo  [5] STATUS CHECK: Show git branch status and uncommitted files
echo  [6] RUN LOCAL SERVER: Start Python web server to view interactive books
echo  [7] EXIT
echo.
echo ===============================================================================
set /p CHOICE="Select an operation [1-7]: "

if "%CHOICE%"=="1" goto :SYNC_TO_AUDITOR
if "%CHOICE%"=="2" goto :PUSH_ARCHITECT
if "%CHOICE%"=="3" goto :PULL_ARCHITECT
if "%CHOICE%"=="4" goto :SYNC_TO_MAIN
if "%CHOICE%"=="5" goto :GIT_STATUS
if "%CHOICE%"=="6" goto :RUN_SERVER
if "%CHOICE%"=="7" goto :EXIT
echo Invalid choice. Try again.
timeout /t 2 >nul
goto :MENU

:: -----------------------------------------------------------------------------
:SYNC_TO_AUDITOR
cls
echo ===============================================================================
echo [OPERATION 1] Transferring code from arena/fee670f7-mp to arena/edcf8c4f-mp
echo ===============================================================================
echo.
echo [1/6] Fetching all latest updates from origin...
git fetch origin
if %ERRORLEVEL% NEQ 0 ( echo [ERROR] git fetch failed. & pause & goto :MENU )

echo.
echo [2/6] Ensuring fee670f7-mp is fully pulled...
git checkout arena/fee670f7-mp
git pull origin arena/fee670f7-mp
if %ERRORLEVEL% NEQ 0 ( echo [ERROR] git pull on fee* branch failed. & pause & goto :MENU )

echo.
echo [3/6] Switching to Auditor branch (arena/edcf8c4f-mp)...
git checkout arena/edcf8c4f-mp 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo [INFO] Local branch not found. Creating local arena/edcf8c4f-mp tracking origin...
    git checkout -b arena/edcf8c4f-mp origin/arena/edcf8c4f-mp 2>nul
    if %ERRORLEVEL% NEQ 0 (
        echo [INFO] Remote branch not on origin yet. Creating branch from arena/fee670f7-mp...
        git checkout -b arena/edcf8c4f-mp arena/fee670f7-mp
    )
) else (
    echo [INFO] Pulling latest changes on arena/edcf8c4f-mp from origin...
    git pull origin arena/edcf8c4f-mp 2>nul
)

echo.
echo [4/6] Merging arena/fee670f7-mp into arena/edcf8c4f-mp...
git merge arena/fee670f7-mp -m "sync: transfer latest blueprint, prompts, and implementations from fee* to edcf8c4f auditor"
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Merge conflict occurred during merge into edcf8c4f-mp!
    echo Resolve conflicts, commit, and then re-run.
    pause
    goto :MENU
)

echo.
echo [5/6] Pushing updated code to origin/arena/edcf8c4f-mp...
git push origin arena/edcf8c4f-mp
if %ERRORLEVEL% NEQ 0 (
    echo [WARNING] Direct push failed. Trying with upstream set...
    git push -u origin arena/edcf8c4f-mp
)

echo.
echo [6/6] Switching back to working branch arena/fee670f7-mp...
git checkout arena/fee670f7-mp

echo.
echo ===============================================================================
echo SUCCESS: arena/edcf8c4f-mp (Audit AI) is now fully synchronized with fee*!
echo ===============================================================================
pause
goto :MENU

:: -----------------------------------------------------------------------------
:PUSH_ARCHITECT
cls
echo ===============================================================================
echo [OPERATION 2] Committing and Pushing Architect (arena/fee670f7-mp) changes
echo ===============================================================================
echo.
git checkout arena/fee670f7-mp
git add -A
set /p CMSG="Enter commit message (or press ENTER for default): "
if "%CMSG%"=="" set CMSG=feat(ch01): update blueprints, visual compendiums, and multi-agent prompts
git commit -m "%CMSG%"
echo.
echo Pushing to origin/arena/fee670f7-mp...
git push origin arena/fee670f7-mp
echo.
pause
goto :MENU

:: -----------------------------------------------------------------------------
:PULL_ARCHITECT
cls
echo ===============================================================================
echo [OPERATION 3] Pulling latest remote changes for arena/fee670f7-mp
echo ===============================================================================
echo.
git checkout arena/fee670f7-mp
git pull origin arena/fee670f7-mp
echo.
pause
goto :MENU

:: -----------------------------------------------------------------------------
:SYNC_TO_MAIN
cls
echo ===============================================================================
echo [OPERATION 4] Merging arena/fee670f7-mp into main branch
echo ===============================================================================
echo.
call sync_to_main.bat
goto :MENU

:: -----------------------------------------------------------------------------
:GIT_STATUS
cls
echo ===============================================================================
echo [OPERATION 5] Repository Status
echo ===============================================================================
echo.
git status
echo.
echo Recent commits on current branch:
git log -n 5 --oneline
echo.
pause
goto :MENU

:: -----------------------------------------------------------------------------
:RUN_SERVER
cls
echo ===============================================================================
echo [OPERATION 6] Launching Local Book Server
echo ===============================================================================
echo.
echo Starting web server at http://localhost:8000 ...
start "" http://localhost:8000/polity/scenes.html
python -m http.server 8000
goto :MENU

:: -----------------------------------------------------------------------------
:EXIT
exit /b 0
