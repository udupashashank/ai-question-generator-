@echo off
echo ========================================
echo   Fresh GitHub Upload (No History)
echo ========================================
echo.

echo This will create a fresh upload without old commits.
echo.
echo BEFORE RUNNING THIS:
echo 1. Go to GitHub and create a NEW repository
echo    OR delete the old one and create it again
echo 2. Copy the repository URL
echo.

set /p REPO_URL="Enter your GitHub repository URL: "

echo.
echo Step 1: Removing old git history...
rmdir /s /q .git
echo.

echo Step 2: Initializing fresh repository...
git init
echo.

echo Step 3: Adding all files...
git add .
echo.

echo Step 4: Creating first commit...
git commit -m "Initial commit: AI Question Generator"
echo.

echo Step 5: Connecting to GitHub...
git remote add origin %REPO_URL%
echo.

echo Step 6: Pushing to GitHub...
git branch -M main
git push -u origin main
echo.

echo ========================================
echo DONE! Check your GitHub repository.
echo ========================================
pause
