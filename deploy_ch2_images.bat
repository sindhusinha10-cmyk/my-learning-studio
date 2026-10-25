@echo off
cd /d "f:\Code by Akshat\mppsc"

echo [1/4] Copying images from "Oct 26 - 01_03" to "image repo\02 chapter"...
if not exist "image repo\02 chapter" mkdir "image repo\02 chapter"
xcopy /Y /I "Oct 26 - 01_03\*.jpg" "image repo\02 chapter\"

echo [2/4] Copying images to "polity\assets\img"...
xcopy /Y /I "Oct 26 - 01_03\*.jpg" "polity\assets\img\"

echo [3/4] Staging and committing to arena/fee670f7-mp...
git add "image repo\02 chapter"
git add "polity/assets/img"
git add polity/prompts/02-MASTER-OPERATIONAL-IMAGE-PROMPT.md
git commit -m "feat(ch02): ingest 21 generated scene and character illustrations for Making of the Constitution"
git push origin arena/fee670f7-mp

echo [4/4] Syncing to audit AI branch (arena/edcf8c4f-mp)...
call sync_to_audit_ai.bat

echo.
echo ===============================================================================
echo DONE: All 21 images deployed to both arena/fee670f7-mp and arena/edcf8c4f-mp!
echo ===============================================================================
