@echo off
title Capture2Text - Quick Start
color 0A

echo.
echo ========================================
echo    CAPTURE2TEXT - QUICK START
echo ========================================
echo.
echo Welcome to Capture2Text!
echo Advanced OCR Screen Capture Tool
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found!
    echo.
    echo Please install Python 3.8+ from: https://python.org
    echo Make sure to check "Add Python to PATH" during installation
    echo.
    pause
    exit /b 1
)

echo [OK] Python found
python --version

echo.
echo What would you like to do?
echo.
echo 1. Test Installation (recommended first time)
echo 2. Install Dependencies
echo 3. Launch Application
echo 4. View Documentation
echo 5. Exit
echo.

set /p choice="Enter your choice (1-5): "

if "%choice%"=="1" goto test
if "%choice%"=="2" goto install
if "%choice%"=="3" goto launch
if "%choice%"=="4" goto docs
if "%choice%"=="5" goto exit
goto invalid

:test
echo.
echo ========================================
echo Testing Installation...
echo ========================================
python test_installation.py
pause
goto menu

:install
echo.
echo ========================================
echo Installing Dependencies...
echo ========================================
pip install pillow pytesseract opencv-python numpy pyautogui keyboard pyperclip
echo.
echo Dependencies installed!
echo.
echo IMPORTANT: You still need to install Tesseract OCR
echo Download from: https://github.com/UB-Mannheim/tesseract/wiki
echo.
pause
goto menu

:launch
echo.
echo ========================================
echo Launching Capture2Text...
echo ========================================
python main.py
goto menu

:docs
echo.
echo ========================================
echo Opening Documentation...
echo ========================================
echo.
echo Available documentation:
echo - README.md (complete guide)
echo - QUICKSTART.md (quick start)
echo - INSTALL.md (installation help)
echo.
echo Opening QUICKSTART.md...
start notepad QUICKSTART.md
goto menu

:invalid
echo.
echo Invalid choice. Please enter 1-5.
echo.
goto menu

:menu
echo.
echo ========================================
goto start

:exit
echo.
echo Thank you for using Capture2Text!
echo.
pause
exit /b 0

:start
echo What would you like to do?
echo.
echo 1. Test Installation
echo 2. Install Dependencies  
echo 3. Launch Application
echo 4. View Documentation
echo 5. Exit
echo.
set /p choice="Enter your choice (1-5): "

if "%choice%"=="1" goto test
if "%choice%"=="2" goto install
if "%choice%"=="3" goto launch
if "%choice%"=="4" goto docs
if "%choice%"=="5" goto exit
goto invalid