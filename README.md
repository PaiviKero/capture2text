# Capture2Text - Advanced OCR Screen Capture Tool

A powerful Windows application that captures screen regions and converts text to clipboard using advanced OCR technology with support for multiple languages and fonts.

## Features

### 🎯 Core Functionality

- **Global Hotkey Capture**: Customizable hotkey combinations (default: Ctrl+Shift+C)
- **Interactive Region Selection**: Click and drag to select any screen area
- **Instant Clipboard Copy**: Extracted text is automatically copied to clipboard
- **High Accuracy OCR**: Advanced preprocessing for maximum text recognition accuracy

### 🌍 Multi-Language Support

- **20+ Languages**: English, German, French, Spanish, Italian, Portuguese, Russian, Chinese (Simplified/Traditional), Japanese, Korean, Arabic, and more
- **Multi-Language Detection**: Combine multiple languages for better recognition
- **Auto-Language Detection**: Automatically detect text language (when supported)

### 🔧 Advanced Image Processing

- **Contrast Enhancement**: CLAHE (Contrast Limited Adaptive Histogram Equalization)
- **Noise Reduction**: Bilateral filtering and median blur
- **Auto-Rotation**: Automatically detect and correct text orientation
- **Sharpening**: Optional image sharpening for better character recognition
- **Morphological Operations**: Clean up text artifacts

### ⚙️ Customizable Settings

- **OCR Engine Modes**: Multiple Tesseract PSM modes for different text layouts
- **Preprocessing Options**: Toggle various image enhancement features
- **Hotkey Configuration**: Set custom hotkey combinations
- **Language Selection**: Easy language switching
- **Auto-start**: Optional Windows startup integration

### 🖥️ User Interface

- **Modern GUI**: Clean, intuitive interface built with tkinter
- **Real-time Preview**: See processing results immediately
- **Activity Log**: Track all capture operations
- **Settings Management**: Easy configuration management
- **Test Mode**: Test OCR on existing images

## Installation

### Prerequisites

1. **Python 3.8+** - Download from [python.org](https://python.org)
2. **Tesseract OCR** - Download from [GitHub Tesseract Releases](https://github.com/UB-Mannheim/tesseract/wiki)

### Quick Install

```bash
# Clone the repository
git clone https://github.com/yourusername/capture2text.git
cd capture2text

# Install dependencies
pip install -r requirements.txt

# Run the application
python main.py
```

### Tesseract Installation

1. Download Tesseract installer for Windows
2. Install to default location (C:\Program Files\Tesseract-OCR\)
3. The application will auto-detect the installation
4. For custom paths, configure in Settings

### Language Packs

Install additional language packs for Tesseract:

1. Download language data files from [tessdata repository](https://github.com/tesseract-ocr/tessdata)
2. Place `.traineddata` files in Tesseract's `tessdata` folder
3. Restart Capture2Text to detect new languages

## Usage

### Basic Usage

1. **Launch Application**: Run `python main.py`
2. **Set Hotkey**: Configure your preferred hotkey (default: Ctrl+Shift+C)
3. **Capture Text**: Press hotkey anywhere on Windows
4. **Select Region**: Click and drag to select text area
5. **Get Results**: Text is automatically copied to clipboard

### Advanced Configuration

#### OCR Languages

- **Single Language**: Select from dropdown (e.g., "eng - English")
- **Multiple Languages**: Use combinations (e.g., "eng+deu - English + German")
- **Best Practices**: Use specific language combinations for better accuracy

#### OCR Modes

- **Mode 3 (Default)**: Automatic page segmentation
- **Mode 6**: Single uniform block of text
- **Mode 7**: Single text line
- **Mode 8**: Single word
- **Mode 13**: Raw line without formatting

#### Image Enhancement

- **Contrast Enhancement**: Improves text clarity (recommended: ON)
- **Noise Reduction**: Removes image artifacts (recommended: ON)
- **Sharpening**: Enhances character edges (use for blurry text)
- **Auto-rotation**: Corrects text orientation (recommended: ON)

### Hotkey Examples

- `ctrl+shift+c` - Default combination
- `ctrl+alt+c` - Alternative combination
- `win+shift+c` - Windows key combination
- `ctrl+shift+f12` - Function key combination

## Configuration

### Settings File

Configuration is stored in: `%USERPROFILE%\.capture2text\config.json`

### Key Settings

```json
{
  "hotkey": "ctrl+shift+c",
  "language": "eng",
  "ocr_mode": 3,
  "enhance_contrast": true,
  "denoise": true,
  "sharpen": false,
  "auto_rotate": true
}
```

### Advanced Settings

- **Tesseract Path**: Custom Tesseract installation path
- **Auto-start**: Launch with Windows
- **Minimize to Tray**: Hide in system tray
- **Character Whitelist**: Limit recognized characters
- **Custom OCR Config**: Advanced Tesseract parameters

## Troubleshooting

### Common Issues

#### "Tesseract not found"

- **Solution**: Install Tesseract OCR or set custom path in Settings
- **Check**: Verify Tesseract is in PATH or specify full path

#### "No text detected"

- **Try**: Enable contrast enhancement and noise reduction
- **Check**: Ensure text is clearly visible and not too small
- **Test**: Use different OCR modes for different text layouts

#### "Hotkey not working"

- **Solution**: Try different hotkey combination
- **Check**: Ensure no other application is using the same hotkey
- **Admin**: Run as administrator if needed

#### "Poor OCR accuracy"

- **Language**: Ensure correct language is selected
- **Preprocessing**: Enable image enhancement options
- **Resolution**: Capture larger text regions when possible
- **Mode**: Try different OCR modes for your text layout

### Performance Tips

1. **Use specific languages** instead of auto-detection
2. **Enable preprocessing** for low-quality images
3. **Capture larger regions** for better context
4. **Use appropriate OCR mode** for your text layout

## Development

### Project Structure

```
capture2text/
├── main.py              # Main application entry point
├── src/                 # Source code modules
│   ├── ocr_engine.py    # OCR processing engine
│   ├── screen_capture.py # Screen capture functionality
│   ├── hotkey_manager.py # Global hotkey handling
│   └── config_manager.py # Configuration management
├── requirements.txt     # Python dependencies
├── setup.py            # Package setup
└── README.md           # This file
```

### Building Executable

```bash
# Install PyInstaller
pip install pyinstaller

# Build executable
pyinstaller --onefile --windowed --icon=icon.ico main.py

# Output in dist/ folder
```

### Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- **Tesseract OCR**: Google's open-source OCR engine
- **OpenCV**: Computer vision library for image processing
- **PIL/Pillow**: Python Imaging Library
- **PyAutoGUI**: Cross-platform GUI automation

## Support

- **Issues**: Report bugs on [GitHub Issues](https://github.com/yourusername/capture2text/issues)
- **Discussions**: Join [GitHub Discussions](https://github.com/yourusername/capture2text/discussions)
- **Wiki**: Check the [project wiki](https://github.com/yourusername/capture2text/wiki) for detailed guides

---

**Made with ❤️ for the Windows community**
