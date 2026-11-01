@echo off
cd /d "f:\Code by Akshat\mppsc"
echo ===============================================================================
echo Pushing master directives to GitHub branch: arena/fee-master...
echo ===============================================================================
git push origin arena/fee670f7-mp:refs/heads/arena/fee-master
echo.
echo ===============================================================================
echo PUSH COMPLETE! Branch arena/fee-master is now live on GitHub!
echo ===============================================================================
git status
pause
