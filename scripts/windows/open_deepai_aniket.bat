@echo off
setlocal
for %%I in ("%~dp0..\..") do set "REPO_ROOT=%%~fI"
set "ANIKET_HOME=%USERPROFILE%\.deepai-code-aniket"
set "ANIKET_ROAMING=%ANIKET_HOME%\roaming"
set "DEEPAI_EXE=%LOCALAPPDATA%\Programs\deepai-code-desktop\DeepAI Code.exe"

if not exist "%ANIKET_HOME%" mkdir "%ANIKET_HOME%"
if not exist "%ANIKET_ROAMING%" mkdir "%ANIKET_ROAMING%"

if not exist "%DEEPAI_EXE%" (
    echo ERROR: DeepAI Code.exe not found at "%DEEPAI_EXE%"
    exit /b 1
)

set "T3CODE_HOME=%ANIKET_HOME%"
set "APPDATA=%ANIKET_ROAMING%"

echo ============================================================
echo Launching Isolated DeepAI Code Session: Aniket
echo   T3CODE_HOME : %T3CODE_HOME%
echo   APPDATA     : %APPDATA%
echo   Workspace   : %REPO_ROOT%
echo ============================================================
start "" "%DEEPAI_EXE%" "%REPO_ROOT%"
endlocal
