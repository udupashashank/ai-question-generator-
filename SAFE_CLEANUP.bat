@echo off
echo ========================================
echo   Safe Project Cleanup
echo ========================================
echo.
echo This will delete duplicate and unused files
echo The project will continue to work normally
echo.
pause

echo.
echo [1/5] Deleting duplicate root files...
if exist index.html del index.html
if exist script.js del script.js
if exist style.css del style.css
echo ✅ Done

echo.
echo [2/5] Deleting old version files...
if exist app.py del app.py
if exist generator.py del generator.py
if exist robust_generator.py del robust_generator.py
if exist qgen_prototype.py del qgen_prototype.py
if exist working_app.py del working_app.py
if exist server.py del server.py
if exist final_generator.py del final_generator.py
echo ✅ Done

echo.
echo [3/5] Deleting debug/test HTML files...
if exist debug.html del debug.html
if exist debug_upload.html del debug_upload.html
if exist test.html del test.html
if exist test_upload.html del test_upload.html
if exist test_connection.html del test_connection.html
if exist simple.html del simple.html
if exist standalone.html del standalone.html
echo ✅ Done

echo.
echo [4/5] Deleting old startup scripts...
if exist start.bat del start.bat
if exist start_app.py del start_app.py
if exist run.py del run.py
if exist run_now.py del run_now.py
if exist simple_start.py del simple_start.py
if exist start_enhanced.py del start_enhanced.py
if exist start_server_now.py del start_server_now.py
if exist START_HERE.py del START_HERE.py
if exist CONNECT_BACKEND.bat del CONNECT_BACKEND.bat
if exist start_separated.bat del start_separated.bat
echo ✅ Done

echo.
echo [5/5] Deleting generated output files...
if exist generated_questions.txt del generated_questions.txt
if exist robust_questions.txt del robust_questions.txt
if exist "newspaper. html.txt" del "newspaper. html.txt"
echo ✅ Done

echo.
echo ========================================
echo   ✅ Cleanup Complete!
echo ========================================
echo.
echo Kept essential files:
echo   - backend/app.py
echo   - frontend/ (all files)
echo   - START_EVERYTHING.bat
echo   - START_BACKEND_NOW.bat
echo   - requirements.txt
echo   - .env
echo   - .gitignore
echo.
echo Project will work exactly the same!
echo.
pause
