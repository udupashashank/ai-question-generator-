@echo off
echo ========================================
echo   AI Question Generator
echo   GitHub Upload Helper
echo ========================================
echo.

echo Step 1: Checking Git installation...
git --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Git is not installed!
    echo Please install Git from: https://git-scm.com/downloads
    pause
    exit /b 1
)
echo Git is installed!
echo.

echo Step 2: Checking for sensitive files...
if exist "backend\.env" (
    echo WARNING: .env file found!
    echo Make sure it's in .gitignore before proceeding.
    echo.
)

if exist "venv\" (
    echo INFO: venv folder found (will be ignored by .gitignore)
)
echo.

echo Step 3: Initializing Git repository...
git init
echo.

echo Step 4: Checking git status...
git status
echo.

echo ========================================
echo IMPORTANT: Review the files above!
echo Make sure .env and venv are NOT listed!
echo ========================================
echo.

set /p CONTINUE="Do you want to continue? (y/n): "
if /i not "%CONTINUE%"=="y" (
    echo Upload cancelled.
    pause
    exit /b 0
)

echo.
echo Step 5: Adding files to git...
git add .
echo.

echo Step 6: Creating first commit...
git commit -m "Initial commit: AI Question Generator with Groq API integration"
echo.

echo ========================================
echo Next Steps:
echo ========================================
echo 1. Create a new repository on GitHub
echo 2. Copy the repository URL
echo 3. Run these commands:
echo.
echo    git remote add origin YOUR_GITHUB_URL
echo    git branch -M main
echo    git push -u origin main
echo.
echo For detailed instructions, see GITHUB_UPLOAD_GUIDE.md
echo ========================================
echo.

pause
