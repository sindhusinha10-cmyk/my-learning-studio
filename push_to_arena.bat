@echo off
cd /d "f:\Code by Akshat\mppsc"

echo ====================================================
echo [1/3] Staging resolved conflicts, prompts, and SVGs...
echo ====================================================
git add "polity/scenes.html"
git add "polity/prompts/01-MASTER-OPERATIONAL-IMAGE-PROMPT.md"
git add "polity/prompts/01-MASTER-STORYBOARD-AND-VISUAL-PLAN.md"
git add "polity/prompts/01-MASTER-ARTISTIC-PROMPTS-ALL-SCENES.md"
git add "polity/prompts/01-MASTER-GAP-ANALYSIS-AND-BOOK-PROMPT.md"
git add "polity/prompts/01 audit reponse from different ai.md"
git add "polity/figures/01-parliament-actors-1773.svg"
git add "push_to_arena.bat"

echo.
echo ====================================================
echo [2/3] Committing changes to arena/fee670f7-mp...
echo ====================================================
git commit -m "feat(ch01): resolve scenes.html conflict and push 30-scene operational prompt, gap analysis, and SVGs"

echo.
echo ====================================================
echo [3/3] Pushing to Arena AI remote (origin arena/fee670f7-mp)...
echo ====================================================
git push origin arena/fee670f7-mp

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ====================================================
    echo SUCCESS: All changes committed and pushed to Arena AI.
    echo ====================================================
) else (
    echo.
    echo ====================================================
    echo ERROR: Failed to push to origin/arena/fee670f7-mp
    echo ====================================================
)
