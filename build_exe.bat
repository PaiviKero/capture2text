@echo off
echo ========================================
echo Capture2Text Executable Builder
echo ========================================
echo.

REM Check if PyInstaller is installed
pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo Installing PyInstaller...
    pip install pyinstaller
    if errorlevel 1 (
        echo ERROR: Failed to install PyInstaller
        pause
        exit /b 1
    )
)

echo Building executable...
echo.

REM Clean previous builds
if exist "build" rmdir /s /q "build"
if exist "dist" rmdir /s /q "dist"
if exist "*.spec" del "*.spec"

REM Build the executable
pyinstaller ^
    --onefile ^
    --windowed ^
    --name "Capture2Text" ^
    --add-data "src;src" ^
    --hidden-import "PIL._tkinter_finder" ^
    --hidden-import "tkinter" ^
    --hidden-import "tkinter.ttk" ^
    --collect-all "cv2" ^
    --collect-all "pytesseract" ^
    --collect-all "PIL" ^
    --collect-all "numpy" ^
    main.py

if errorlevel 1 (
    echo ERROR: Build failed
    pause
    exit /b 1
)

echo.
echo ========================================
echo Build Complete!
echo ========================================
echo.
echo Executable created: dist\Capture2Text.exe
echo.
echo You can now distribute this single executable file.
echo The executable includes all dependencies except Tesseract OCR.
echo.
echo Users will still need to install Tesseract OCR separately.
echo.
pause