@echo off
echo 🎓 AI Question Generator - Windows Startup
echo ==========================================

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

REM Start the application
echo 🚀 Starting AI Question Generator...
python start_app.py

pause