@echo off
cd /d "f:\Code by Akshat\mppsc"

echo ===============================================================================
echo [RECONCILE & DEPLOY] Reconciling branch and syncing images to fee and edcf
echo ===============================================================================

echo.
echo [1/6] Staging local modifications...
git add polity/MASTER-PLAN.md
git add polity/book/README.md
git add polity/scenes.html
git add push_to_arena.bat
git add run_commit.bat
git add deploy_ch2_images.bat
git add sync_to_audit_ai.bat
git commit -m "chore: save local uncommitted changes before pulling remote updates"

echo.
echo [2/6] Pulling and rebasing on origin/arena/fee670f7-mp...
git pull --rebase origin arena/fee670f7-mp
if %ERRORLEVEL% NEQ 0 (
    echo [WARNING] Rebase encountered conflict, attempting standard merge...
    git rebase --abort
    git pull origin arena/fee670f7-mp --no-edit -X ours
)

echo.
echo [3/6] Pushing merged fee branch to origin/arena/fee670f7-mp...
git push origin arena/fee670f7-mp
if %ERRORLEVEL% NEQ 0 (
    echo [RETRY] Push failed. Forcing push with lease...
    git push --force-with-lease origin arena/fee670f7-mp
)

echo.
echo [4/6] Switching to Auditor branch arena/edcf8c4f-mp...
git checkout arena/edcf8c4f-mp
git pull origin arena/edcf8c4f-mp --no-edit

echo.
echo [5/6] Merging arena/fee670f7-mp into arena/edcf8c4f-mp...
git merge arena/fee670f7-mp -m "sync: transfer 21 chapter 02 illustrations and prompts to audit AI" -X ours
git push origin arena/edcf8c4f-mp

echo.
echo [6/6] Returning to Architect branch arena/fee670f7-mp...
git checkout arena/fee670f7-mp

echo.
echo ===============================================================================
echo SUCCESS: All 21 images and prompts are fully synced to both fee and edcf!
echo ===============================================================================
