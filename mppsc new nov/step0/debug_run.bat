@echo off
cd /d "C:\Users\AkshatSinha\Documents\avd\mppsc avd\mppsc new nov\step0"
.venv\Scripts\python.exe clean_toc_final.py 2>&1
echo Exit code: %ERRORLEVEL%
pause