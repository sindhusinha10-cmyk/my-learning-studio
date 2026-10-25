@echo off
cd /d "f:\Code by Akshat\mppsc"

echo ====================================================
echo [1/4] Staging resolved conflict and updated assets...
echo ====================================================
git add polity/assets/notes.css
git add AGENTS.md
git add push_to_arena.bat
git add run_commit.bat
git add polity/scenes.html
git add polity/prompts/VISUAL-ASSET-MASTER-SPEC.md
git add polity/book/01b-crown-rule.html
git add polity/book/src/01b-crown-rule.html
git add polity/book/read.html

echo.
echo ====================================================
echo [2/4] Committing merge on feature branch...
echo ====================================================
git commit -m "merge: resolve notes.css conflict integrating visual stages and arena upstream"

echo.
echo ====================================================
echo [3/4] Switching to arena/fee670f7-mp...
echo ====================================================
git checkout arena/fee670f7-mp
git pull origin arena/fee670f7-mp
git merge feature/ch02-making-audit -m "merge: integrate visual specs and sanitized audit into arena"

echo.
echo ====================================================
echo [4/4] Pushing to Arena AI (origin/arena/fee670f7-mp)...
echo ====================================================
git push origin arena/fee670f7-mp
git push origin feature/ch02-making-audit

echo.
echo ====================================================
echo SUCCESS! Pushed to arena/fee670f7-mp.
echo ====================================================
pause
