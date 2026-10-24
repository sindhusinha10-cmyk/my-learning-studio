@echo off
cd /d "f:\Code by Akshat\mppsc"
echo ====================================================
echo Starting Polity Notes Webapp on http://localhost:8080/
echo ====================================================
echo.
echo Open http://localhost:8080/polity/ in your browser.
echo Press Ctrl + C to stop the server anytime.
echo.
python -m http.server 8080
