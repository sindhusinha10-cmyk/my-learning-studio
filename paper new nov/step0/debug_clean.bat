@echo off
cd /d "C:\Users\AkshatSinha\Documents\avd\mppsc avd\mppsc new nov\step0"
.venv\Scripts\python.exe clean_toc_final.py > output.txt 2>&1
type output.txt
pause