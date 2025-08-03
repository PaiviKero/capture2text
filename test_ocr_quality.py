#!/usr/bin/env python3
"""
Test OCR quality with different settings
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

def create_test_image(text, size=(400, 100), font_size=20):
    """Create a test image with text"""
    image = Image.new('RGB', size, color='white')
    draw = ImageDraw.Draw(image)
    
    try:
        # Try to use a better font
        font = ImageFont.load_default()
    except:
        font = None
    
    # Calculate text position to center it
    text_bbox = draw.textbbox((0, 0), text, font=font)
    text_width = text_bbox[2] - text_bbox[0]
    text_height = text_bbox[3] - text_bbox[1]
    
    x = (size[0] - text_width) // 2
    y = (size[1] - text_height) // 2
    
    draw.text((x, y), text, fill='black', font=font)
    return image

def test_ocr_modes():
    """Test different OCR modes"""
    print("Testing OCR with different modes...")
    
    config_manager = ConfigManager()
    ocr_engine = OCREngine(config_manager)
    
    test_texts = [
        "Hello World",
        "This is a test sentence with multiple words.",
        "123 Main Street, City, State 12345",
        "Email: test@example.com Phone: (555) 123-4567"
    ]
    
    ocr_modes = [
        (3, "Default (Automatic)"),
        (6, "Single uniform block"),
        (7, "Single text line"),
        (8, "Single word")
    ]
    
    for test_text in test_texts:
        print(f"\nTesting text: '{test_text}'")
        test_image = create_test_image(test_text)
        
        for mode, mode_name in ocr_modes:
            ocr_engine.set_ocr_mode(mode)
            
            try:
                result = ocr_engine.extract_text(test_image)
                result = result.strip()
                
                # Calculate accuracy
                if result.lower() == test_text.lower():
                    accuracy = "✅ Perfect"
                elif result.lower() in test_text.lower() or test_text.lower() in result.lower():
                    accuracy = "⚠️  Partial"
                else:
                    accuracy = "❌ Poor"
                
                print(f"  Mode {mode} ({mode_name}): '{result}' - {accuracy}")
                
            except Exception as e:
                print(f"  Mode {mode} ({mode_name}): ERROR - {e}")

def test_preprocessing_options():
    """Test different preprocessing options"""
    print("\n" + "="*60)
    print("Testing preprocessing options...")
    
    config_manager = ConfigManager()
    ocr_engine = OCREngine(config_manager)
    
    test_text = "The quick brown fox jumps over the lazy dog."
    test_image = create_test_image(test_text, size=(600, 80))
    
    preprocessing_configs = [
        (True, True, False, True, "Default settings"),
        (False, False, False, False, "No preprocessing"),
        (True, False, False, False, "Contrast only"),
        (False, True, False, False, "Denoise only"),
        (False, False, True, False, "Sharpen only"),
        (True, True, True, True, "All enhancements")
    ]
    
    for enhance_contrast, denoise, sharpen, auto_rotate, description in preprocessing_configs:
        ocr_engine.configure(
            enhance_contrast=enhance_contrast,
            denoise=denoise,
            sharpen=sharpen,
            auto_rotate=auto_rotate
        )
        
        try:
            result = ocr_engine.extract_text(test_image).strip()
            
            # Calculate accuracy
            if result.lower() == test_text.lower():
                accuracy = "✅ Perfect"
            elif len(result) > len(test_text) * 0.7:
                accuracy = "⚠️  Good"
            else:
                accuracy = "❌ Poor"
            
            print(f"{description}: '{result}' - {accuracy}")
            
        except Exception as e:
            print(f"{description}: ERROR - {e}")

if __name__ == "__main__":
    print("OCR Quality Test")
    print("="*60)
    
    try:
        test_ocr_modes()
        test_preprocessing_options()
        
        print("\n" + "="*60)
        print("Test completed!")
        print("\nRecommendations:")
        print("- For single words: Use mode 8")
        print("- For single lines: Use mode 7") 
        print("- For multiple lines: Use mode 3 (default)")
        print("- For best quality: Enable contrast enhancement and denoising")
        
    except Exception as e:
        print(f"Test failed: {e}")
        import traceback
        traceback.print_exc()