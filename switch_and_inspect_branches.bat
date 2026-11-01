@echo off
cd /d "f:\Code by Akshat\mppsc"

echo [1/3] Switching to branch arena/antigravity-mp...
git checkout arena/antigravity-mp 2>nul
if %ERRORLEVEL% NEQ 0 (
    git checkout -b arena/antigravity-mp
)

echo [2/3] Outputting current branch and branch list...
git branch -vv > branches_report.txt
echo --- REMOTE BRANCHES --- >> branches_report.txt
git branch -r >> branches_report.txt

type branches_report.txt

echo.
echo ===============================================================================
echo CURRENT BRANCH:
git branch --show-current
echo ===============================================================================
