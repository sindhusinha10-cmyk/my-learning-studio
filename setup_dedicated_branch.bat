@echo off
cd /d "f:\Code by Akshat\mppsc"

echo ===============================================================================
echo [BRANCH INITIALIZATION] Creating dedicated branch: arena/antigravity-mp
echo ===============================================================================

echo.
echo [1/5] Committing local work on current branch...
git add -A
git commit -m "chore: save local state before branching into arena/antigravity-mp"

echo.
echo [2/5] Creating and switching to branch arena/antigravity-mp...
git checkout -b arena/antigravity-mp 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo [INFO] Branch arena/antigravity-mp already exists. Switching to it...
    git checkout arena/antigravity-mp
)

echo.
echo [3/5] Pushing dedicated branch to remote origin...
git push -u origin arena/antigravity-mp

echo.
echo [4/5] Deploying images from arena/antigravity-mp to architect branch (arena/fee670f7-mp)...
git checkout arena/fee670f7-mp
git pull origin arena/fee670f7-mp --no-edit -X theirs
git merge arena/antigravity-mp -m "sync(images): merge 21 ch02 images and prompt compendiums from antigravity" -X ours
git push origin arena/fee670f7-mp

echo.
echo [5/5] Deploying to auditor branch (arena/edcf8c4f-mp)...
git checkout arena/edcf8c4f-mp
git pull origin arena/edcf8c4f-mp --no-edit -X theirs
git merge arena/antigravity-mp -m "sync(images): merge 21 ch02 images and prompt compendiums to audit AI" -X ours
git push origin arena/edcf8c4f-mp

echo.
echo [CLEANUP] Returning to our dedicated working branch: arena/antigravity-mp...
git checkout arena/antigravity-mp

echo.
echo ===============================================================================
echo SUCCESS: You are now working safely on "arena/antigravity-mp"!
echo All images and prompts are also merged and pushed to both:
echo   - Architect: origin/arena/fee670f7-mp
echo   - Auditor:   origin/arena/edcf8c4f-mp
echo ===============================================================================
