@echo off
title AI Question Generator - Frontend
echo.
echo ========================================
echo   AI Question Generator - Frontend
echo ========================================
echo.

REM Navigate to parent directory
cd ..

REM Start the backend server
echo 🚀 Starting backend server...
start "Backend Server" start_separated.bat

REM Wait a moment for server to start
timeout /t 3 /nobreak >nul

REM Open the frontend in browser
echo 🌐 Opening frontend in browser...
start http://localhost:5000

echo.
echo ✅ Frontend opened in browser
echo ✅ Backend server started in separate window
echo.
echo 💡 If upload doesn't work, check the backend server window for errors
echo.
pause