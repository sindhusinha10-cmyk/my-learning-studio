@echo off
cd /d "f:\Code by Akshat\mppsc"
echo [1/2] Staging all resolved files...
git add .
echo [2/2] Committing the merge...
git commit -m "Merge branch 'feature/ch03-preamble' and remote changes into arena/fee670f7-mp"
echo All done! Current status:
git status


