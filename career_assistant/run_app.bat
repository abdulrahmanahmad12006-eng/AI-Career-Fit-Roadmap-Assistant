@echo off
REM This script launches the AI Career Assistant using the configured virtual environment.

REM Change directory to the folder where this script is located
cd /d "%~dp0"

echo ========================================================
echo      Starting AI Career Fit & Roadmap Assistant...
echo ========================================================
echo.
echo Launching Streamlit...
echo.

REM Run the app using the absolute path to the venv python
"C:\Users\dell\venv\Scripts\python.exe" -m streamlit run app.py

REM Pause if it crashes so the user can read the error
if %errorlevel% neq 0 (
    echo.
    echo ❌ An error occurred.
    pause
)
