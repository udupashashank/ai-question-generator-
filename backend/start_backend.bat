@echo off
echo 🚀 AI Question Generator - Backend Server
echo ========================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python from https://python.org
    pause
    exit /b 1
)

REM Install requirements if needed
echo 📦 Installing/checking requirements...
pip install -r requirements.txt

REM Start the backend server
echo 🚀 Starting Backend API Server on port 5001...
echo 📡 Backend will be available at: http://localhost:5001
echo 🔧 API Status: http://localhost:5001/api/status
echo.
python app.py

pause