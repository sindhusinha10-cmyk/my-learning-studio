@echo off
cd /d "f:\Code by Akshat\mppsc"
echo ====================================================
echo Pulling latest commits from arena/fee670f7-mp...
echo ====================================================
git pull origin arena/fee670f7-mp
echo.
echo ====================================================
echo Creating and checking out branch feature/ch02-making-audit...
echo ====================================================
git checkout -b feature/ch02-making-audit
echo.
echo Current branch:
git branch --show-current
echo Done!
pause
