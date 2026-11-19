@echo off
REM run_kilo_task.bat
REM Invokes Kilo CLI with verified free models on Windows PowerShell / CMD

set KILO_BIN=C:\Users\AkshatSinha\.antigravity-ide\extensions\kilocode.kilo-code-7.8.30-win32-x64\bin\kilo.exe
set MODEL=coarena/gemini-3-8-flash
set PROMPT_FILE=mppsc important\KILO-CLI-ORCHESTRATION-AND-EXECUTION-PROMPT.md

echo [KILO CLI] Launching Headless Free Agent...
echo [KILO CLI] Model: %MODEL%
echo [KILO CLI] Prompt: %PROMPT_FILE%

"%KILO_BIN%" run -m "%MODEL%" --prompt-file "%PROMPT_FILE%"
