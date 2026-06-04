@echo off
title LinguaSwift Local App

echo ===================================================
echo Starting LinguaSwift Translator...
echo Please wait, your browser will open shortly.
echo Keep this window open while using the application.
echo To exit, simply close this window.
echo ===================================================

:: Ensure python is available
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo ERROR: Python is not installed or not in your system PATH.
    echo Please install Python 3 to use this launcher.
    echo.
    pause
    exit /b 1
)

:: Run the python script from the same directory as this batch file
python "%~dp0start_app.py"
