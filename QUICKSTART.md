# Capture2Text - Quick Start Guide

Get up and running with Capture2Text in 5 minutes!

## 🚀 Quick Installation

### Step 1: Install Python Dependencies

```bash
pip install pillow pytesseract opencv-python numpy pyautogui keyboard pyperclip
```

### Step 2: Install Tesseract OCR

1. Download: [Tesseract for Windows](https://github.com/UB-Mannheim/tesseract/wiki)
2. Run installer as Administrator
3. Install to default location: `C:\Program Files\Tesseract-OCR\`

### Step 3: Test Installation

```bash
python test_installation.py
```

### Step 4: Launch Application

```bash
python main.py
```

## 🎯 First Use

1. **Set Your Hotkey**: Default is `Ctrl+Shift+C`
2. **Test Capture**: Press your hotkey anywhere on Windows
3. **Select Region**: Click and drag to select text area
4. **Get Text**: Text is automatically copied to clipboard!

## ⚙️ Essential Settings

### For Best Accuracy:

- **Language**: Select your text language (English, German, French, etc.)
- **OCR Mode**: Use Mode 3 (default) for mixed text
- **Image Enhancement**: Enable "Enhance Contrast" and "Remove Noise"

### For Different Text Types:

- **Single Line**: Use OCR Mode 7
- **Single Word**: Use OCR Mode 8
- **Clean Documents**: Use OCR Mode 6

## 🌍 Multi-Language Support

### Single Language:

- Select "eng - English" for English text
- Select "deu - German" for German text
- etc.

### Multiple Languages:

- Select "eng+deu - English + German" for mixed text
- Works with any combination

### Install More Languages:

1. Download from [tessdata repository](https://github.com/tesseract-ocr/tessdata)
2. Copy `.traineddata` files to `C:\Program Files\Tesseract-OCR\tessdata\`
3. Restart application

## 🔧 Troubleshooting

### "Tesseract not found"

- Install Tesseract OCR (see Step 2 above)
- Or click "Install Tesseract" button in the app

### "Hotkey not working"

- Try different combination (e.g., `Ctrl+Alt+C`)
- Run as Administrator
- Check no other app uses same hotkey

### "Poor text recognition"

- Enable image enhancement options
- Select correct language
- Capture larger text regions
- Try different OCR modes

### "No text detected"

- Ensure text is clearly visible
- Enable "Enhance Contrast"
- Try capturing larger area around text

## 💡 Pro Tips

1. **Capture Larger Regions**: Include context around text for better accuracy
2. **Use Specific Languages**: Don't use "auto-detect" - select exact language
3. **Enable Preprocessing**: Turn on contrast enhancement and noise reduction
4. **Right OCR Mode**: Use Mode 7 for single lines, Mode 8 for single words
5. **Good Lighting**: Capture text with good contrast and lighting

## 🎮 Hotkey Examples

- `ctrl+shift+c` - Default (recommended)
- `ctrl+alt+c` - Alternative
- `win+shift+c` - Windows key variant
- `ctrl+shift+f12` - Function key variant

## 📁 File Locations

- **Config**: `%USERPROFILE%\.capture2text\config.json`
- **Logs**: `%USERPROFILE%\.capture2text\capture2text.log`
- **Tesseract**: `C:\Program Files\Tesseract-OCR\`

## 🆘 Need Help?

1. Run `python test_installation.py` to diagnose issues
2. Check the full [README.md](README.md) for detailed information
3. Review [INSTALL.md](INSTALL.md) for installation troubleshooting

---

**Ready to capture text? Press your hotkey and start selecting!** 🎯
