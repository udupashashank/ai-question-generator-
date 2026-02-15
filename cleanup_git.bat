@echo off
taskkill /F /IM vim.exe 2>nul
taskkill /F /IM nvim.exe 2>nul
taskkill /F /IM gvim.exe 2>nul
timeout /t 1 /nobreak >nul
rmdir /S /Q .git\rebase-merge 2>nul
git reset --hard 1325b96
git status
echo.
echo Git state restored!
pause
