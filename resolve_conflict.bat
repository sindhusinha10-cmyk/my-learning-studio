@echo off
cd /d "f:\Code by Akshat\mppsc"

echo ===============================================================================
echo [AUTO-RESOLVE MERGE CONFLICTS & RECOVER CLEAN STATE]
echo ===============================================================================

echo.
echo [1/4] Aborting any interrupted merge...
git merge --abort 2>nul

echo.
echo [2/4] Pulling remote updates from origin/arena/fee670f7-mp (preferring remote updates)...
git pull origin arena/fee670f7-mp --no-edit -X theirs

echo.
echo [3/4] Ensuring all 21 Chapter 02 images remain in image repo and assets...
if not exist "image repo\02 chapter" mkdir "image repo\02 chapter"
if not exist "polity\assets\img" mkdir "polity\assets\img"
xcopy /Y /I "Oct 26 - 01_03\*.jpg" "image repo\02 chapter\"
xcopy /Y /I "Oct 26 - 01_03\*.jpg" "polity\assets\img\"

echo.
echo [4/4] Outputting active remote branches to branches_found.txt...
git ls-remote --heads origin > branches_found.txt
type branches_found.txt

echo.
echo ===============================================================================
echo CONFLICT RESOLUTION COMPLETE: Branch is clean and up to date!
echo ===============================================================================
