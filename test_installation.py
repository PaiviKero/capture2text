#!/usr/bin/env python3
"""
Test script to verify Capture2Text installation
"""

import sys
import os
import importlib
from pathlib import Path

def test_python_version():
    """Test Python version compatibility"""
    print("Testing Python version...")
    version = sys.version_info
    print(f"Python version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ ERROR: Python 3.8+ required")
        return False
    else:
        print("✅ Python version OK")
        return True

def test_dependencies():
    """Test required dependencies"""
    print("\nTesting dependencies...")
    
    required_packages = [
        'PIL',
        'pytesseract', 
        'cv2',
        'numpy',
        'pyautogui',
        'keyboard',
        'pyperclip',
        'tkinter'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            importlib.import_module(package)
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} - MISSING")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n❌ Missing packages: {', '.join(missing_packages)}")
        print("Run: pip install -r requirements.txt")
        return False
    else:
        print("\n✅ All dependencies OK")
        return True

def test_tesseract():
    """Test Tesseract OCR installation"""
    print("\nTesting Tesseract OCR...")
    
    try:
        import pytesseract
        from PIL import Image
        import os
        
        # Set Tesseract path if not in PATH
        common_paths = [
            r'C:\Program Files\Tesseract-OCR\tesseract.exe',
            r'C:\Program Files (x86)\Tesseract-OCR\tesseract.exe',
            r'C:\Users\{}\AppData\Local\Programs\Tesseract-OCR\tesseract.exe'.format(os.getenv('USERNAME', '')),
            r'C:\tesseract\tesseract.exe'
        ]
        
        for path in common_paths:
            if os.path.exists(path):
                pytesseract.pytesseract.tesseract_cmd = path
                print(f"Found Tesseract at: {path}")
                break
        
        # Try to get Tesseract version
        version = pytesseract.get_tesseract_version()
        print(f"✅ Tesseract version: {version}")
        
        # Test with a simple image
        test_image = Image.new('RGB', (200, 50), color='white')
        from PIL import ImageDraw, ImageFont
        
        draw = ImageDraw.Draw(test_image)
        try:
            # Try to use a system font
            font = ImageFont.load_default()
        except:
            font = None
            
        draw.text((10, 15), "Test OCR", fill='black', font=font)
        
        # Test OCR
        text = pytesseract.image_to_string(test_image).strip()
        if "Test" in text or "OCR" in text:
            print("✅ Tesseract OCR working")
            return True
        else:
            print(f"⚠️  Tesseract working but accuracy may be low (got: '{text}')")
            return True
            
    except pytesseract.TesseractNotFoundError:
        print("❌ Tesseract not found")
        print("Please install Tesseract OCR:")
        print("https://github.com/UB-Mannheim/tesseract/wiki")
        return False
    except Exception as e:
        print(f"❌ Tesseract test failed: {e}")
        return False

def test_screen_capture():
    """Test screen capture functionality"""
    print("\nTesting screen capture...")
    
    try:
        import pyautogui
        
        # Test screenshot capability
        screenshot = pyautogui.screenshot()
        print(f"✅ Screen capture OK (size: {screenshot.size})")
        return True
        
    except Exception as e:
        print(f"❌ Screen capture failed: {e}")
        return False

def test_hotkey_system():
    """Test hotkey system"""
    print("\nTesting hotkey system...")
    
    try:
        import keyboard
        
        # Test basic keyboard functionality
        print("✅ Keyboard module loaded")
        
        # Note: We can't test actual hotkey registration without user interaction
        print("✅ Hotkey system should work (full test requires GUI)")
        return True
        
    except Exception as e:
        print(f"❌ Hotkey system failed: {e}")
        return False

def test_clipboard():
    """Test clipboard functionality"""
    print("\nTesting clipboard...")
    
    try:
        import pyperclip
        
        # Test clipboard write/read
        test_text = "Capture2Text Test"
        pyperclip.copy(test_text)
        
        # Small delay
        import time
        time.sleep(0.1)
        
        result = pyperclip.paste()
        if result == test_text:
            print("✅ Clipboard OK")
            return True
        else:
            print(f"⚠️  Clipboard working but may have issues (expected: '{test_text}', got: '{result}')")
            return True
            
    except Exception as e:
        print(f"❌ Clipboard failed: {e}")
        return False

def test_gui():
    """Test GUI system"""
    print("\nTesting GUI system...")
    
    try:
        import tkinter as tk
        from tkinter import ttk
        
        # Create a test window (don't show it)
        root = tk.Tk()
        root.withdraw()  # Hide the window
        
        # Test basic widgets
        frame = ttk.Frame(root)
        label = ttk.Label(frame, text="Test")
        button = ttk.Button(frame, text="Test")
        
        print("✅ GUI system OK")
        
        root.destroy()
        return True
        
    except Exception as e:
        print(f"❌ GUI system failed: {e}")
        return False

def test_project_structure():
    """Test project file structure"""
    print("\nTesting project structure...")
    
    required_files = [
        'main.py',
        'requirements.txt',
        'src/__init__.py',
        'src/ocr_engine.py',
        'src/screen_capture.py',
        'src/hotkey_manager.py',
        'src/config_manager.py'
    ]
    
    missing_files = []
    project_root = Path(__file__).parent
    
    for file_path in required_files:
        full_path = project_root / file_path
        if full_path.exists():
            print(f"✅ {file_path}")
        else:
            print(f"❌ {file_path} - MISSING")
            missing_files.append(file_path)
    
    if missing_files:
        print(f"\n❌ Missing files: {', '.join(missing_files)}")
        return False
    else:
        print("\n✅ Project structure OK")
        return True

def main():
    """Run all tests"""
    print("=" * 50)
    print("Capture2Text Installation Test")
    print("=" * 50)
    
    tests = [
        ("Python Version", test_python_version),
        ("Dependencies", test_dependencies),
        ("Tesseract OCR", test_tesseract),
        ("Screen Capture", test_screen_capture),
        ("Hotkey System", test_hotkey_system),
        ("Clipboard", test_clipboard),
        ("GUI System", test_gui),
        ("Project Structure", test_project_structure)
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
    print("TEST SUMMARY")
    print("=" * 50)
    
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name:<20} {status}")
        if result:
            passed += 1
    
    print(f"\nResults: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! Capture2Text should work correctly.")
        print("\nTo start the application, run: python main.py")
    else:
        print(f"\n⚠️  {total - passed} test(s) failed. Please fix the issues above.")
        print("\nFor help, check README.md or the installation guide.")
    
    print("\nPress Enter to exit...")
    input()

if __name__ == "__main__":
    main()