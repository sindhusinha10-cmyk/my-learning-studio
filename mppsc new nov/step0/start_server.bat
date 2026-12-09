@echo off
cd /d "C:\Users\AkshatSinha\Documents\avd\mppsc avd\mppsc new nov\step0"
if exist runtime\step0\server.lock del runtime\step0\server.lock
.venv\Scripts\python.exe server.py --port 8089