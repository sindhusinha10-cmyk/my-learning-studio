@echo off
cd /d "f:\Code by Akshat\mppsc"

echo [1/3] Adding resolved files...
git add polity/assets/notes.css
git add AGENTS.md
git add push_to_arena.bat
git add run_commit.bat

echo [2/3] Committing merge...
git commit -m "merge: resolve merge conflict in notes.css between visual stages and arena updates"

echo [3/3] Pushing to origin arena/fee670f7-mp...
git push origin arena/fee670f7-mp

echo.
echo ====================================================
echo MERGE AND PUSH COMPLETED SUCCESSFULLY!
echo ====================================================
