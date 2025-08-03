# Capture2Text Installation Guide

This guide will help you install and set up Capture2Text on your Windows system.

## Quick Installation

### Option 1: Automated Installation (Recommended)

1. Download or clone this repository
2. Run `install.bat` as Administrator
3. Follow the on-screen instructions

### Option 2: Manual Installation

Follow the detailed steps below for manual installation.

## Prerequisites

### 1. Python 3.8+

- Download from [python.org](https://www.python.org/downloads/)
- **Important**: Check "Add Python to PATH" during installation
- Verify installation: Open Command Prompt and run `python --version`

### 2. Tesseract OCR Engine

- Download from [UB-Mannheim Tesseract](https://github.com/UB-Mannheim/tesseract/wiki)
- Choose the latest Windows installer (e.g., `tesseract-ocr-w64-setup-v5.3.0.20221214.exe`)
- Install to default location: `C:\Program Files\Tesseract-OCR\`
- The application will auto-detect this location

## Step-by-Step Installation

### Step 1: Download Capture2Text

```bash
# Option A: Clone with Git
git clone https://github.com/yourusername/capture2text.git
cd capture2text

# Option B: Download ZIP
# Download and extract the ZIP file to a folder
```

### Step 2: Install Python Dependencies

Open Command Prompt in the project folder and run:

```bash
pip install -r requirements.txt
```

This will install:

- Pillow (image processing)
- pytesseract (OCR interface)
- opencv-python (computer vision)
- numpy (numerical operations)
- pyautogui (screen capture)
- keyboard (hotkey handling)
- pyperclip (clipboard operations)

### Step 3: Verify Installation

Run the test script to check everything is working:

```bash
python test_installation.py
```

This will test:

- Python version compatibility
- All required dependencies
- Tesseract OCR installation
- Screen capture functionality
- Hotkey system
- Clipboard operations
- GUI system

### Step 4: Launch Application

```bash
# Option A: Direct launch
python main.py

# Option B: Use launcher script
launch.bat

# Option C: Command line with options
python main.py --language eng --hotkey "ctrl+alt+c"
```

## Tesseract Language Packs

### Installing Additional Languages

1. Visit [tessdata repository](https://github.com/tesseract-ocr/tessdata)
2. Download `.traineddata` files for desired languages
3. Copy files to: `C:\Program Files\Tesseract-OCR\tessdata\`
4. Restart Capture2Text

### Available Languages

- `eng.traineddata` - English (included)
- `deu.traineddata` - German
- `fra.traineddata` - French
- `spa.traineddata` - Spanish
- `ita.traineddata` - Italian
- `por.traineddata` - Portuguese
- `rus.traineddata` - Russian
- `chi_sim.traineddata` - Chinese Simplified
- `chi_tra.traineddata` - Chinese Traditional
- `jpn.traineddata` - Japanese
- `kor.traineddata` - Korean
- `ara.traineddata` - Arabic

### Language Pack Installation Script

```batch
@echo off
echo Downloading common language packs...

set TESSDATA_DIR=C:\Program Files\Tesseract-OCR\tessdata

REM Download common languages
curl -L -o "%TESSDATA_DIR%\deu.traineddata" https://github.com/tesseract-ocr/tessdata/raw/main/deu.traineddata
curl -L -o "%TESSDATA_DIR%\fra.traineddata" https://github.com/tesseract-ocr/tessdata/raw/main/fra.traineddata
curl -L -o "%TESSDATA_DIR%\spa.traineddata" https://github.com/tesseract-ocr/tessdata/raw/main/spa.traineddata

echo Language packs installed!
pause
```

## Building Executable

### Create Standalone EXE

```bash
# Install PyInstaller
pip install pyinstaller

# Build executable
build_exe.bat

# Output: dist\Capture2Text.exe
```

### Distribution Package

The executable includes all Python dependencies but users still need:

1. Tesseract OCR installed
2. Language packs (if using non-English)

## Troubleshooting

### Common Issues

#### "Python is not recognized"

- **Cause**: Python not in PATH
- **Solution**: Reinstall Python with "Add to PATH" checked
- **Alternative**: Add Python manually to system PATH

#### "pip is not recognized"

- **Cause**: pip not installed or not in PATH
- **Solution**: Reinstall Python or run `python -m pip` instead of `pip`

#### "Tesseract not found"

- **Cause**: Tesseract not installed or wrong path
- **Solutions**:
  1. Install Tesseract to default location
  2. Set custom path in application settings
  3. Add Tesseract to system PATH

#### "No module named 'cv2'"

- **Cause**: OpenCV not installed properly
- **Solution**: `pip install opencv-python`

#### "Permission denied" errors

- **Cause**: Insufficient permissions
- **Solution**: Run Command Prompt as Administrator

#### "Hotkey not working"

- **Causes**:
  - Another application using same hotkey
  - Application needs administrator privileges
  - Antivirus blocking keyboard hooks
- **Solutions**:
  1. Try different hotkey combination
  2. Run as Administrator
  3. Add exception to antivirus

#### "Poor OCR accuracy"

- **Solutions**:
  1. Install correct language pack
  2. Enable image preprocessing options
  3. Capture larger text regions
  4. Use appropriate OCR mode for text layout

### Performance Issues

#### Slow OCR processing

- **Causes**: Large images, complex preprocessing
- **Solutions**:
  1. Capture smaller regions
  2. Disable unnecessary preprocessing
  3. Use faster OCR mode (PSM 8 for single words)

#### High memory usage

- **Cause**: Large screenshots kept in memory
- **Solution**: Restart application periodically

### Advanced Configuration

#### Custom Tesseract Path

If Tesseract is installed in a non-standard location:

1. Open application settings
2. Set "Tesseract Path" to full path of `tesseract.exe`
3. Example: `D:\Tools\Tesseract\tesseract.exe`

#### Custom OCR Parameters

For advanced users, you can set custom Tesseract parameters:

1. Open advanced settings
2. Set "Custom OCR Config" field
3. Example: `-c tessedit_char_whitelist=0123456789`

#### Startup Configuration

To start with Windows:

1. Enable "Start with Windows" in settings
2. Or manually add shortcut to startup folder:
   - Press `Win+R`, type `shell:startup`
   - Copy application shortcut to this folder

## Uninstallation

### Remove Application

1. Delete the application folder
2. Remove desktop shortcut
3. Remove from startup (if configured)

### Remove Configuration

Delete folder: `%USERPROFILE%\.capture2text`

### Remove Dependencies

```bash
pip uninstall pillow pytesseract opencv-python numpy pyautogui keyboard pyperclip
```

### Remove Tesseract (Optional)

Uninstall through Windows "Add or Remove Programs"

## Support

### Getting Help

1. Check this installation guide
2. Run `python test_installation.py` to diagnose issues
3. Check [GitHub Issues](https://github.com/yourusername/capture2text/issues)
4. Review application logs in `%USERPROFILE%\.capture2text\capture2text.log`

### Reporting Issues

When reporting issues, include:

1. Windows version
2. Python version (`python --version`)
3. Test results (`python test_installation.py`)
4. Error messages or screenshots
5. Steps to reproduce the problem

---

**Need more help?** Check the main [README.md](README.md) for usage instructions and features.
