@echo off
setlocal
set PROMPT_FILE="C:\Users\AkshatSinha\Documents\avd\mppsc avd\work/reports/test_headless_prompt.md"
set PROMPT_CONTENT=

for /f "delims=" %%a in (%PROMPT_FILE%) do set PROMPT_CONTENT=!PROMPT_CONTENT!%%a^&lt;newline^&

"C:\Users\AkshatSinha\.antigravity-ide\extensions\kilocode.kilo-code-7.8.30-win32-x64\bin\kilo.exe" run -m deepseek/deepseek-v4-flash "%PROMPT_CONTENT%"