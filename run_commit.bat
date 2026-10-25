@echo off
cd /d "f:\Code by Akshat\mppsc"
echo [1/3] Staging files, visual specs, styles and AGENTS rules...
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

echo [2/3] Committing on current branch...
git commit -m "feat(polity): complete visual asset spec, style stage architecture, fill scene captions, sanitize third-party citations"

echo [3/4] Checking status...
git status

echo.
echo [4/4] Pushing feature branch to remote origin...
git push -u origin feature/ch02-making-audit

echo.
echo All done! Markdown files and visual assets committed and pushed cleanly.
pause


