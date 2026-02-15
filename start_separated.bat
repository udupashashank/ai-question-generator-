@echo off
title AI Question Generator - Backend Server
echo.
echo ========================================
echo   AI Question Generator - Backend
echo ========================================
echo.

REM Navigate to the correct directory
pushd "%~dp0"

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    pause
    exit /b 1
)

REM Activate virtual environment if it exists
if exist "venv\Scripts\activate.bat" (
    echo 🔧 Activating virtual environment...
    call "venv\Scripts\activate.bat"
)

REM Start the backend server
echo 🚀 Starting backend server...
echo.
echo 🌐 Server will be available at: http://localhost:5000
echo 🔧 API Status: http://localhost:5000/api/status
echo 📤 Upload endpoint: http://localhost:5000/api/upload
echo.
echo 🛑 Press Ctrl+C to stop the server
echo.

REM Try different server files
if exist "app.py" (
    echo Starting app.py...
    python app.py
) else if exist "server.py" (
    echo Starting server.py...
    python server.py
) else if exist "backend\app.py" (
    echo Starting backend\app.py...
    python backend\app.py
) else (
    echo ❌ No server file found!
    echo Please ensure app.py or server.py exists
)

echo.
echo Server stopped.
pause