@echo off
echo ========================================
echo   AI Question Generator - FULL STARTUP
echo ========================================
echo.

echo [1/3] Starting Backend Server on port 5001...
start "Backend Server" cmd /k "cd backend && python app.py"

echo [2/3] Waiting for backend to initialize...
timeout /t 3 /nobreak >nul

echo [3/3] Starting Frontend Server on port 8000...
start "Frontend Server" cmd /k "cd frontend && python -m http.server 8000"

echo.
echo Waiting for frontend server...
timeout /t 2 /nobreak >nul

echo.
echo ========================================
echo   ✅ BOTH SERVERS RUNNING!
echo ========================================
echo.
echo 🔧 Backend:  http://localhost:5001
echo 🌐 Frontend: http://localhost:8000
echo.
echo Opening application in browser...
start http://localhost:8000

echo.
echo ✅ Application is ready!
echo.
echo To stop: Close both server windows
echo.
pause