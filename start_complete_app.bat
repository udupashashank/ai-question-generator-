@echo off
echo ========================================
echo   AI Question Generator - Complete Setup
echo ========================================
echo.

echo Starting backend server...
start "Backend Server" cmd /k "python run_now.py"

echo Waiting for backend to start...
timeout /t 3 /nobreak >nul

echo Opening frontend in browser...
start "" "index.html"

echo.
echo ✅ Application started successfully!
echo.
echo 🌐 Frontend: Opening in your default browser
echo 🔧 Backend: Running at http://localhost:5001
echo.
echo Press any key to exit this window...
pause >nul