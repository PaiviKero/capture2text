@echo off
title Capture2Text
cd /d "%~dp0"

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found
    echo Please install Python 3.8+ and add it to PATH
    pause
    exit /b 1
)

REM Launch the application
echo Starting Capture2Text...
python main.py

REM Keep window open if there's an error
if errorlevel 1 (
    echo.
    echo Application exited with error
    pause
)