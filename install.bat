@echo off
echo ========================================
echo Capture2Text Installation Script
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://python.org
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

echo Python found. Checking version...
python -c "import sys; print(f'Python {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}')"

REM Check if pip is available
pip --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: pip is not available
    echo Please ensure pip is installed with Python
    pause
    exit /b 1
)

echo.
echo Installing Python dependencies...
pip install -r requirements.txt

if errorlevel 1 (
    echo ERROR: Failed to install Python dependencies
    echo Please check your internet connection and try again
    pause
    exit /b 1
)

echo.
echo ========================================
echo Checking Tesseract OCR Installation
echo ========================================

REM Check common Tesseract installation paths
set TESSERACT_FOUND=0

if exist "C:\Program Files\Tesseract-OCR\tesseract.exe" (
    echo Tesseract found at: C:\Program Files\Tesseract-OCR\tesseract.exe
    set TESSERACT_FOUND=1
)

if exist "C:\Program Files (x86)\Tesseract-OCR\tesseract.exe" (
    echo Tesseract found at: C:\Program Files (x86)\Tesseract-OCR\tesseract.exe
    set TESSERACT_FOUND=1
)

if %TESSERACT_FOUND%==0 (
    echo.
    echo WARNING: Tesseract OCR not found in common locations
    echo.
    echo Please install Tesseract OCR:
    echo 1. Download from: https://github.com/UB-Mannheim/tesseract/wiki
    echo 2. Install to default location
    echo 3. Restart this installation script
    echo.
    echo Or configure custom path in application settings
    echo.
    set /p CONTINUE="Continue anyway? (y/n): "
    if /i not "%CONTINUE%"=="y" (
        echo Installation cancelled
        pause
        exit /b 1
    )
) else (
    echo Tesseract OCR installation verified!
)

echo.
echo ========================================
echo Creating Desktop Shortcut
echo ========================================

REM Create desktop shortcut
set DESKTOP=%USERPROFILE%\Desktop
set SHORTCUT_PATH=%DESKTOP%\Capture2Text.lnk
set TARGET_PATH=%CD%\main.py
set ICON_PATH=%CD%\icon.ico

REM Create VBS script to create shortcut
echo Set oWS = WScript.CreateObject("WScript.Shell") > CreateShortcut.vbs
echo sLinkFile = "%SHORTCUT_PATH%" >> CreateShortcut.vbs
echo Set oLink = oWS.CreateShortcut(sLinkFile) >> CreateShortcut.vbs
echo oLink.TargetPath = "python" >> CreateShortcut.vbs
echo oLink.Arguments = """%TARGET_PATH%""" >> CreateShortcut.vbs
echo oLink.WorkingDirectory = "%CD%" >> CreateShortcut.vbs
echo oLink.Description = "Capture2Text - OCR Screen Capture Tool" >> CreateShortcut.vbs
if exist "%ICON_PATH%" (
    echo oLink.IconLocation = "%ICON_PATH%" >> CreateShortcut.vbs
)
echo oLink.Save >> CreateShortcut.vbs

REM Execute VBS script
cscript CreateShortcut.vbs >nul 2>&1
del CreateShortcut.vbs

if exist "%SHORTCUT_PATH%" (
    echo Desktop shortcut created successfully!
) else (
    echo Warning: Could not create desktop shortcut
)

echo.
echo ========================================
echo Installation Complete!
echo ========================================
echo.
echo Capture2Text has been installed successfully!
echo.
echo To start the application:
echo 1. Double-click the desktop shortcut, or
echo 2. Run: python main.py
echo.
echo Default hotkey: Ctrl+Shift+C
echo.
echo For help and documentation, see README.md
echo.
echo Press any key to launch Capture2Text now...
pause >nul

REM Launch the application
python main.py