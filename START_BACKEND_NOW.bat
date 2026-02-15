@echo off
title AI Question Generator - Backend Server
echo.
echo ========================================
echo   STARTING OPTIMIZED BACKEND SERVER
echo ========================================
echo.

REM Navigate to the correct directory
pushd "%~dp0"

REM Activate virtual environment if it exists
if exist "venv\Scripts\activate.bat" (
    echo Activating virtual environment...
    call "venv\Scripts\activate.bat"
)

echo.
echo Starting optimized backend server...
echo Server URL: http://localhost:5001
echo API Status: http://localhost:5001/api/status
echo Upload Test: http://localhost:5001/api/upload
echo.
echo Press Ctrl+C to stop the server
echo.

REM Start the backend server
python backend\app.py

echo.
echo Server stopped.
pause