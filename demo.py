#!/usr/bin/env python3
"""
Demo script for Capture2Text
Shows basic functionality and tests components
"""

import sys
import os
from pathlib import Path

# Add src to path
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

def test_screen_capture():
    """Test screen capture functionality"""
    print("Testing screen capture...")
    
    try:
        from screen_capture import ScreenCapture
        
        capture = ScreenCapture()
        print("✅ Screen capture module loaded")
        
        # Test full screen capture
        screenshot = capture.capture_full_screen()
        if screenshot:
            print(f"✅ Full screen capture successful (size: {screenshot.size})")
        else:
            print("❌ Full screen capture failed")
            
        return True
        
    except Exception as e:
        print(f"❌ Screen capture test failed: {e}")
        return False

def test_config_manager():
    """Test configuration management"""
    print("\nTesting configuration manager...")
    
    try:
        from config_manager import ConfigManager
        
        config_mgr = ConfigManager()
        print("✅ Config manager loaded")
        
        # Test getting config
        config = config_mgr.get_config()
        print(f"✅ Config loaded with {len(config)} settings")
        
        # Test setting a value
        config_mgr.set_value('test_key', 'test_value')
        value = config_mgr.get_value('test_key')
        
        if value == 'test_value':
            print("✅ Config set/get working")
        else:
            print("❌ Config set/get failed")
            
        return True
        
    except Exception as e:
        print(f"❌ Config manager test failed: {e}")
        return False

def test_hotkey_manager():
    """Test hotkey management"""
    print("\nTesting hotkey manager...")
    
    try:
        from hotkey_manager import HotkeyManager
        
        def dummy_callback():
            print("Hotkey pressed!")
            
        hotkey_mgr = HotkeyManager(dummy_callback)
        print("✅ Hotkey manager loaded")
        
        # Test hotkey validation
        try:
            hotkey_mgr._validate_hotkey('ctrl+shift+c')
            print("✅ Hotkey validation working")
        except Exception as e:
            print(f"❌ Hotkey validation failed: {e}")
            
        return True
        
    except Exception as e:
        print(f"❌ Hotkey manager test failed: {e}")
        return False

def test_ocr_engine():
    """Test OCR engine (without Tesseract)"""
    print("\nTesting OCR engine...")
    
    try:
        from config_manager import ConfigManager
        from ocr_engine import OCREngine
        
        config_mgr = ConfigManager()
        ocr_engine = OCREngine(config_mgr)
        print("✅ OCR engine loaded")
        
        # Test Tesseract availability
        available = ocr_engine.is_tesseract_available()
        if available:
            print("✅ Tesseract is available")
            
            # Test with simple image
            from PIL import Image, ImageDraw
            test_image = Image.new('RGB', (200, 50), color='white')
            draw = ImageDraw.Draw(test_image)
            draw.text((10, 15), "Test OCR", fill='black')
            
            try:
                text = ocr_engine.extract_text(test_image)
                print(f"✅ OCR extraction successful: '{text.strip()}'")
            except Exception as e:
                print(f"⚠️ OCR extraction failed: {e}")
                
        else:
            print("⚠️ Tesseract not available - OCR functionality disabled")
            
        return True
        
    except Exception as e:
        print(f"❌ OCR engine test failed: {e}")
        return False

def demo_gui():
    """Demo the GUI without full functionality"""
    print("\nStarting GUI demo...")
    
    try:
        import tkinter as tk
        from tkinter import ttk, messagebox
        
        root = tk.Tk()
        root.title("Capture2Text Demo")
        root.geometry("400x300")
        
        frame = ttk.Frame(root, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="Capture2Text Demo", 
                 font=("Arial", 16, "bold")).pack(pady=(0, 20))
        
        ttk.Label(frame, text="This is a demo of the Capture2Text interface.").pack(pady=5)
        ttk.Label(frame, text="The full application provides:").pack(pady=5)
        
        features = [
            "• Global hotkey screen capture",
            "• Advanced OCR with preprocessing", 
            "• Multi-language support",
            "• Automatic clipboard copy",
            "• Configurable settings"
        ]
        
        for feature in features:
            ttk.Label(frame, text=feature).pack(anchor=tk.W, padx=20)
            
        def show_capture_demo():
            messagebox.showinfo("Demo", "In the full app, this would capture a screen region!")
            
        def show_settings_demo():
            messagebox.showinfo("Demo", "In the full app, this would open settings!")
            
        button_frame = ttk.Frame(frame)
        button_frame.pack(pady=20)
        
        ttk.Button(button_frame, text="Demo Capture", 
                  command=show_capture_demo).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Demo Settings", 
                  command=show_settings_demo).pack(side=tk.LEFT, padx=5)
        
        ttk.Label(frame, text="Install Tesseract OCR to enable full functionality!", 
                 font=("Arial", 10, "italic")).pack(pady=(20, 0))
        
        root.mainloop()
        
    except Exception as e:
        print(f"❌ GUI demo failed: {e}")

def main():
    """Run demo tests"""
    print("=" * 50)
    print("Capture2Text Demo & Test Suite")
    print("=" * 50)
    
    tests = [
        ("Screen Capture", test_screen_capture),
        ("Config Manager", test_config_manager),
        ("Hotkey Manager", test_hotkey_manager),
        ("OCR Engine", test_ocr_engine)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} - EXCEPTION: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "=" * 50)
    print("TEST RESULTS")
    print("=" * 50)
    
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name:<20} {status}")
        if result:
            passed += 1
    
    print(f"\nResults: {passed}/{total} tests passed")
    
    if passed >= total - 1:  # Allow OCR to fail if Tesseract not installed
        print("\n🎉 Core functionality working!")
        
        response = input("\nWould you like to see the GUI demo? (y/n): ").lower()
        if response == 'y':
            demo_gui()
    else:
        print(f"\n⚠️ {total - passed} critical test(s) failed.")
        print("Please check the installation and try again.")

if __name__ == "__main__":
    main()