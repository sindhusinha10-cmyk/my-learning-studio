@echo off
cd /d "f:\Code by Akshat\mppsc"

echo ====================================================
echo [1/3] Staging updated AGENTS.md, prompts, scenes, and SVGs...
echo ====================================================
git add AGENTS.md
git add polity/scenes.html
git add polity/prompts/00-MASTER-AI-AGENT-PROMPT-PACK.md
git add polity/prompts/01-MASTER-OPERATIONAL-IMAGE-PROMPT.md
git add polity/prompts/01-MASTER-STORYBOARD-AND-VISUAL-PLAN.md
git add polity/prompts/01-MASTER-ARTISTIC-PROMPTS-ALL-SCENES.md
git add polity/prompts/01-MASTER-GAP-ANALYSIS-AND-BOOK-PROMPT.md
git add "polity/prompts/01 audit reponse from different ai.md"
git add polity/figures/01-parliament-actors-1773.svg
git add push_to_arena.bat

echo.
echo ====================================================
echo [2/3] Committing changes...
echo ====================================================
git commit -m "docs(agents): document multi-agent pipeline protocol, resolve scenes.html, and add ch01 blueprints"

echo.
echo ====================================================
echo [3/3] Pushing to Arena AI remote (origin arena/fee670f7-mp)...
echo ====================================================
git push origin arena/fee670f7-mp

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ====================================================
    echo SUCCESS: Committed and pushed to origin/arena/fee670f7-mp
    echo ====================================================
) else (
    echo.
    echo ====================================================
    echo ERROR: Push failed. Check your network or credentials.
    echo ====================================================
)
