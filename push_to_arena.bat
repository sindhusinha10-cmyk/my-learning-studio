@echo off
cd /d "f:\Code by Akshat\mppsc"

echo ====================================================
echo [1/5] Staging files, visual specs, styles and AGENTS rules...
echo ====================================================
git add AGENTS.md
git add "polity/scenes.html"
git add "polity/assets/notes.css"
git add "polity/assets/notes.js"
git add "polity/prompts/VISUAL-ASSET-MASTER-SPEC.md"
git add "polity/prompts/01-historical-background-condensed-audit.md"
git add "polity/prompts/02-making-of-constitution-master-audit.md"
git add "polity/prompts/responses/02 making of constitution audit and blueprint.md"
git add "polity/prompts/responses/01-historical-background.md"
git add "polity/prompts/responses/response1.md"
git add "polity/book/01b-crown-rule.html"
git add "polity/book/src/01b-crown-rule.html"
git add "polity/book/read.html"

echo.
echo ====================================================
echo [2/5] Committing changes on feature/ch02-making-audit...
echo ====================================================
git commit -m "feat(polity): complete visual asset spec, style stage architecture, fill scene captions, sanitize third-party citations"

echo.
echo ====================================================
echo [3/5] Pushing feature/ch02-making-audit to origin...
echo ====================================================
git push origin feature/ch02-making-audit

echo.
echo ====================================================
echo [4/5] Switching to arena/fee670f7-mp and merging...
echo ====================================================
git checkout arena/fee670f7-mp
git pull origin arena/fee670f7-mp
git merge feature/ch02-making-audit -m "merge: integrate visual specs, stage styling, and canonical sanitization into arena"
git push origin arena/fee670f7-mp

echo.
echo ====================================================
echo [5/5] Success! Code pushed to arena/fee670f7-mp.
echo Starting Polity Notes Webapp on http://localhost:8080/polity/
echo ====================================================
echo Opening http://localhost:8080/polity/ in your default browser...
start http://localhost:8080/polity/
echo Server running. Press Ctrl + C to stop the server anytime.
python -m http.server 8080
