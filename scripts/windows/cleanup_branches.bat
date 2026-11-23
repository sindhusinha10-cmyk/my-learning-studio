@echo off
cd /d "f:\Code by Akshat\mppsc"

echo ====================================================
echo Current Active Branch:
git branch --show-current
echo ====================================================

echo.
echo ====================================================
echo [1/2] Deleting local merged feature branches...
echo ====================================================
git branch -D feature/ch02-making-audit
git branch -D feature/ch03-preamble
git branch -D feature/ch03-elite-document
git branch -D feature/01-historical-background-research

echo.
echo ====================================================
echo [2/2] Deleting remote feature branches on GitHub...
echo (Keeping ONLY arena/fee670f7-mp and main)
echo ====================================================
git push origin --delete feature/ch02-making-audit
git push origin --delete feature/ch03-preamble
git push origin --delete feature/01-historical-background-research

echo.
echo ====================================================
echo Remaining Local Branches:
git branch -a
echo ====================================================
echo.
echo SUCCESS! Branch cleanup complete.
pause
