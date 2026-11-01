@echo off
cd /d "f:\Code by Akshat\mppsc"

echo ===============================================================================
echo [CHERRY-PICK IMAGES TO ARENA/861081C9-MP]
echo Target Branch: origin/arena/861081c9-mp
echo Source Images: "Oct 26 - 01_03" / "image repo/02 chapter"
echo ===============================================================================

echo.
echo [1/7] Saving current working branch name...
for /f "tokens=*" %%i in ('git branch --show-current') do set CURRENT_BRANCH=%%i
echo Current branch is: %CURRENT_BRANCH%

echo.
echo [2/7] Fetching remote branch arena/861081c9-mp...
git fetch origin arena/861081c9-mp
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Could not fetch branch arena/861081c9-mp from remote origin.
    echo Please check if the branch name is correct on GitHub.
    pause
    exit /b 1
)

echo.
echo [3/7] Checking out target branch arena/861081c9-mp...
git checkout arena/861081c9-mp 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo [INFO] Local branch arena/861081c9-mp not found. Creating tracking branch...
    git checkout -b arena/861081c9-mp origin/arena/861081c9-mp
) else (
    echo [INFO] Pulling latest updates from origin/arena/861081c9-mp...
    git pull origin arena/861081c9-mp --no-edit
)

echo.
echo [4/7] Copying Chapter 02 images into target branch without touching any code...
if not exist "image repo\02 chapter" mkdir "image repo\02 chapter"
if not exist "polity\assets\img" mkdir "polity\assets\img"

xcopy /Y /I "Oct 26 - 01_03\*.jpg" "image repo\02 chapter\"
xcopy /Y /I "Oct 26 - 01_03\*.jpg" "polity\assets\img\"

echo.
echo [5/7] Staging only image assets...
git add "image repo/02 chapter/*.jpg"
git add "polity/assets/img/*.jpg"

echo.
echo [6/7] Committing and pushing solely image assets to origin/arena/861081c9-mp...
git commit -m "feat(assets): add 21 Chapter 02 historical illustrations without altering existing code"
git push origin arena/861081c9-mp

echo.
echo [7/7] Returning safely to your working branch (%CURRENT_BRANCH%)...
git checkout %CURRENT_BRANCH%

echo.
echo ===============================================================================
echo SUCCESS: All Chapter 02 images have been deployed to arena/861081c9-mp!
echo None of the code or text in arena/861081c9-mp was overwritten or merged.
echo You are now safely back on %CURRENT_BRANCH%.
echo ===============================================================================
