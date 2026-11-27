@echo off
setlocal
for %%I in ("%~dp0..\..") do set "REPO_ROOT=%%~fI"
set "ANIKET_HOME=%USERPROFILE%\.deepai-code-clone01"
set "ANIKET_ROAMING=%ANIKET_HOME%\roaming"
set "ANIKET_USER_DATA=%ANIKET_ROAMING%\deepai-code-v2"
set "DEEPAI_EXE=%LOCALAPPDATA%\Programs\deepai-code-desktop\DeepAI Code.exe"

if not exist "%ANIKET_HOME%" mkdir "%ANIKET_HOME%"
if not exist "%ANIKET_ROAMING%" mkdir "%ANIKET_ROAMING%"
if not exist "%ANIKET_USER_DATA%" mkdir "%ANIKET_USER_DATA%"

if not exist "%DEEPAI_EXE%" (
    echo ERROR: DeepAI Code.exe not found at "%DEEPAI_EXE%"
    exit /b 1
)

rem Clear inherited ELECTRON_RUN_AS_NODE so Electron IDEs/shells do not launch DeepAI Code.exe as Node.js.
set "ELECTRON_RUN_AS_NODE="
set "T3CODE_HOME=%ANIKET_HOME%"
set "APPDATA=%ANIKET_ROAMING%"
set "T3CODE_DESKTOP_USER_DATA_DIR=%ANIKET_USER_DATA%"
set "T3CODE_DESKTOP_APP_USER_MODEL_ID=org.deepai.code.aniket"
if not defined T3CODE_PORT set "T3CODE_PORT=3774"

echo ============================================================
echo Launching Isolated DeepAI Code Session: Aniket
echo   T3CODE_HOME                : %T3CODE_HOME%
echo   APPDATA                    : %APPDATA%
echo   T3CODE_DESKTOP_USER_DATA   : %T3CODE_DESKTOP_USER_DATA_DIR%
echo   T3CODE_PORT                : %T3CODE_PORT%
echo   Workspace                  : %REPO_ROOT%
echo ============================================================
start "DeepAI Code (Aniket)" "%DEEPAI_EXE%" "%REPO_ROOT%"
endlocal
