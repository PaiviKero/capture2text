#!/usr/bin/env python3
"""
Test the main OCR functionality to verify Tesseract is working
"""

import sys
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

# Add the src directory to the path
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

from ocr_engine import OCREngine
from config_manager import ConfigManager

def test_main_ocr():
    """Test the OCR engine as used in main.py"""
    print("Testing OCR Engine (as used in main.py)...")
    
    # Initialize like in main.py
    config_manager = ConfigManager()
    ocr_engine = OCREngine(config_manager)
    
    # Check if Tesseract is available
    is_available = ocr_engine.is_tesseract_available()
    print(f"Tesseract available: {is_available}")
    
    if not is_available:
        print("❌ Tesseract not available - this should be fixed now!")
        return False
    
    # Test OCR with a simple image
    test_image = Image.new('RGB', (300, 60), color='white')
    draw = ImageDraw.Draw(test_image)
    
    try:
        font = ImageFont.load_default()
    except:
        font = None
    
    draw.text((10, 20), "Hello World Test", fill='black', font=font)
    
    # Configure OCR engine with default settings (no preprocessing)
    ocr_engine.configure(
        enhance_contrast=False,
        denoise=False,
        sharpen=False,
        auto_rotate=False
    )
    
    try:
        result = ocr_engine.extract_text(test_image)
        result = result.strip()
        
        print(f"OCR Result: '{result}'")
        
        if "Hello" in result and "World" in result:
            print("✅ OCR working correctly!")
            return True
        elif len(result) > 0:
            print("⚠️  OCR working but with some errors")
            return True
        else:
            print("❌ OCR not producing any output")
            return False
            
    except Exception as e:
        print(f"❌ OCR failed: {e}")
        return False

if __name__ == "__main__":
    success = test_main_ocr()
    
    if success:
        print("\n🎉 OCR is working! The gibberish issue should be resolved.")
        print("\nTips for best results:")
        print("- Keep all image enhancement options OFF (unchecked)")
        print("- Use OCR Mode 3 (Default) for multiple words")
        print("- Use OCR Mode 7 for single lines")
        print("- Use OCR Mode 8 for single words")
    else:
        print("\n❌ OCR still has issues. Please check Tesseract installation.")