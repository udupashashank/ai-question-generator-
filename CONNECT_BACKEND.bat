@echo off
title AI Question Generator - Backend Connection
cls
echo.
echo ========================================
echo   CONNECTING YOUR BACKEND SERVER
echo ========================================
echo.

REM Get the directory where this batch file is located
set "PROJECT_DIR=%~dp0"
echo Project Directory: %PROJECT_DIR%

REM Change to project directory
cd /d "%PROJECT_DIR%"

REM Check if virtual environment exists
if exist "venv\Scripts\activate.bat" (
    echo Found virtual environment
    echo Activating virtual environment...
    call "venv\Scripts\activate.bat"
    echo Virtual environment activated
) else (
    echo No virtual environment found, using system Python
)

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo Python is not available
    echo Please install Python or check your PATH
    pause
    exit /b 1
) else (
    echo Python is available
)

REM Install requirements if needed
if exist "requirements.txt" (
    echo Installing/checking requirements...
    pip install -r requirements.txt >nul 2>&1
)

echo.
echo STARTING BACKEND SERVER...
echo ========================================
echo Server URL: http://localhost:5000
echo API Status: http://localhost:5000/api/status  
echo Upload Test: http://localhost:5000/api/upload
echo ========================================
echo.
echo Your browser will open automatically
echo Press Ctrl+C to stop the server
echo.

REM Start browser after 3 seconds
start /min timeout /t 3 /nobreak >nul && start http://localhost:5000

REM Start the server
if exist "app.py" (
    echo Starting app.py...
    python app.py
) else if exist "server.py" (
    echo Starting server.py...  
    python server.py
) else (
    echo No server file found!
    echo Looking for app.py or server.py...
    dir *.py
)

echo.
echo Server stopped
pause