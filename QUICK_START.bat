@echo off
cls
echo ============================================
echo   AI Question Generator - Quick Start
echo ============================================
echo.
echo [1/2] Stopping any running servers...
taskkill /F /IM python.exe 2>nul
timeout /t 2 /nobreak >nul

echo [2/2] Starting application...
echo.
echo ============================================
echo   OPEN YOUR BROWSER TO:
echo   http://localhost:5001
echo ============================================
echo.
echo Press Ctrl+C to stop the server
echo.
cd backend
python app.py
