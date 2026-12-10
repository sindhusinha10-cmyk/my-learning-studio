@echo off
setlocal
cd /d "f:\Code by Akshat\mppsc"

:loop
echo [%date% %time%] Fetching and pulling origin/arena/deepai-master-factory...
git fetch origin
git pull --rebase origin arena/deepai-master-factory
echo [%date% %time%] Next sync in 5 minutes (Ctrl+C to stop)...
timeout /t 300 /nobreak >nul
goto loop
