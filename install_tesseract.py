#!/usr/bin/env python3
"""
Tesseract OCR Installation Helper
Downloads and provides instructions for installing Tesseract OCR on Windows
"""

import os
import sys
import webbrowser
import subprocess
from pathlib import Path
import tkinter as tk
from tkinter import messagebox, ttk
import urllib.request
import json


class TesseractInstaller:
    def __init__(self):
        self.tesseract_urls = {
            "latest": "https://github.com/UB-Mannheim/tesseract/wiki",
            "direct_download": "https://digi.bib.uni-mannheim.de/tesseract/",
            "github_releases": "https://github.com/UB-Mannheim/tesseract/releases"
        }
        
        self.common_paths = [
            r'C:\Program Files\Tesseract-OCR\tesseract.exe',
            r'C:\Program Files (x86)\Tesseract-OCR\tesseract.exe',
            r'C:\tesseract\tesseract.exe',
            r'C:\Users\{}\AppData\Local\Programs\Tesseract-OCR\tesseract.exe'.format(os.getenv('USERNAME', ''))
        ]
        
    def check_tesseract_installed(self):
        """Check if Tesseract is already installed"""
        # Check common installation paths
        for path in self.common_paths:
            if os.path.exists(path):
                return path
                
        # Check if tesseract is in PATH
        try:
            result = subprocess.run(['tesseract', '--version'], 
                                  capture_output=True, text=True, timeout=5)
            if result.returncode == 0:
                return 'tesseract'  # Available in PATH
        except (subprocess.TimeoutExpired, FileNotFoundError, subprocess.SubprocessError):
            pass
            
        return None
        
    def get_latest_version_info(self):
        """Get information about the latest Tesseract version"""
        try:
            # This is a simplified version - in practice you'd parse the GitHub API
            return {
                "version": "5.3.0",
                "download_url": "https://digi.bib.uni-mannheim.de/tesseract/tesseract-ocr-w64-setup-5.3.0.20221214.exe",
                "size": "~60 MB"
            }
        except Exception:
            return None
            
    def create_installer_gui(self):
        """Create GUI for Tesseract installation"""
        root = tk.Tk()
        root.title("Tesseract OCR Installation Helper")
        root.geometry("600x500")
        root.resizable(True, True)
        
        # Main frame
        main_frame = ttk.Frame(root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(main_frame, text="Tesseract OCR Installation", 
                               font=("Arial", 16, "bold"))
        title_label.pack(pady=(0, 20))
        
        # Check current status
        current_path = self.check_tesseract_installed()
        
        if current_path:
            # Tesseract found
            status_frame = ttk.LabelFrame(main_frame, text="Current Status", padding="10")
            status_frame.pack(fill=tk.X, pady=(0, 20))
            
            ttk.Label(status_frame, text="✅ Tesseract OCR is installed!", 
                     font=("Arial", 12, "bold"), foreground="green").pack(anchor=tk.W)
            ttk.Label(status_frame, text=f"Location: {current_path}").pack(anchor=tk.W, pady=(5, 0))
            
            # Test button
            def test_tesseract():
                try:
                    import pytesseract
                    from PIL import Image
                    
                    if current_path != 'tesseract':
                        pytesseract.pytesseract.tesseract_cmd = current_path
                        
                    # Test with simple image
                    test_image = Image.new('RGB', (200, 50), color='white')
                    from PIL import ImageDraw
                    draw = ImageDraw.Draw(test_image)
                    draw.text((10, 15), "Test OCR", fill='black')
                    
                    text = pytesseract.image_to_string(test_image).strip()
                    if "Test" in text or "OCR" in text:
                        messagebox.showinfo("Test Result", "✅ Tesseract is working correctly!")
                    else:
                        messagebox.showwarning("Test Result", 
                                             f"⚠️ Tesseract is working but accuracy may be low.\nExtracted: '{text}'")
                        
                except Exception as e:
                    messagebox.showerror("Test Failed", f"❌ Tesseract test failed:\n{str(e)}")
                    
            ttk.Button(status_frame, text="Test Tesseract", command=test_tesseract).pack(pady=(10, 0))
            
        else:
            # Tesseract not found
            status_frame = ttk.LabelFrame(main_frame, text="Current Status", padding="10")
            status_frame.pack(fill=tk.X, pady=(0, 20))
            
            ttk.Label(status_frame, text="❌ Tesseract OCR not found", 
                     font=("Arial", 12, "bold"), foreground="red").pack(anchor=tk.W)
            ttk.Label(status_frame, text="Tesseract OCR is required for text recognition.").pack(anchor=tk.W, pady=(5, 0))
            
        # Installation instructions
        install_frame = ttk.LabelFrame(main_frame, text="Installation Instructions", padding="10")
        install_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        
        instructions = """
1. Download Tesseract OCR for Windows
2. Run the installer as Administrator
3. Install to the default location: C:\\Program Files\\Tesseract-OCR\\
4. Restart Capture2Text application

For additional languages:
• Download language packs from tessdata repository
• Copy .traineddata files to tessdata folder
• Restart the application
        """.strip()
        
        text_widget = tk.Text(install_frame, height=10, wrap=tk.WORD, bg="#f0f0f0")
        text_widget.insert(tk.END, instructions)
        text_widget.config(state=tk.DISABLED)
        text_widget.pack(fill=tk.BOTH, expand=True)
        
        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X)
        
        def open_download_page():
            webbrowser.open(self.tesseract_urls["latest"])
            
        def open_direct_download():
            webbrowser.open(self.tesseract_urls["direct_download"])
            
        def open_language_packs():
            webbrowser.open("https://github.com/tesseract-ocr/tessdata")
            
        ttk.Button(button_frame, text="📥 Download Tesseract", 
                  command=open_download_page).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(button_frame, text="🌐 Direct Downloads", 
                  command=open_direct_download).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(button_frame, text="🌍 Language Packs", 
                  command=open_language_packs).pack(side=tk.LEFT, padx=(0, 10))
        
        # Version info
        version_info = self.get_latest_version_info()
        if version_info:
            info_frame = ttk.Frame(main_frame)
            info_frame.pack(fill=tk.X, pady=(10, 0))
            
            ttk.Label(info_frame, text=f"Latest Version: {version_info['version']} ({version_info['size']})", 
                     font=("Arial", 9)).pack()
        
        root.mainloop()
        
    def install_language_packs(self, languages=None):
        """Download and install language packs"""
        if languages is None:
            languages = ['deu', 'fra', 'spa', 'ita', 'por', 'rus', 'chi_sim', 'jpn', 'kor', 'ara']
            
        tesseract_path = self.check_tesseract_installed()
        if not tesseract_path or tesseract_path == 'tesseract':
            print("❌ Tesseract installation path not found")
            return False
            
        tessdata_dir = Path(tesseract_path).parent / 'tessdata'
        if not tessdata_dir.exists():
            print(f"❌ Tessdata directory not found: {tessdata_dir}")
            return False
            
        print(f"Installing language packs to: {tessdata_dir}")
        
        base_url = "https://github.com/tesseract-ocr/tessdata/raw/main/"
        
        for lang in languages:
            try:
                url = f"{base_url}{lang}.traineddata"
                output_path = tessdata_dir / f"{lang}.traineddata"
                
                if output_path.exists():
                    print(f"✅ {lang}.traineddata already exists")
                    continue
                    
                print(f"📥 Downloading {lang}.traineddata...")
                urllib.request.urlretrieve(url, output_path)
                print(f"✅ {lang}.traineddata installed")
                
            except Exception as e:
                print(f"❌ Failed to download {lang}.traineddata: {e}")
                
        return True


def main():
    """Main function"""
    print("=" * 50)
    print("Tesseract OCR Installation Helper")
    print("=" * 50)
    
    installer = TesseractInstaller()
    
    # Check if GUI mode
    if len(sys.argv) > 1 and sys.argv[1] == '--gui':
        installer.create_installer_gui()
        return
        
    # Command line mode
    current_path = installer.check_tesseract_installed()
    
    if current_path:
        print(f"✅ Tesseract OCR found at: {current_path}")
        
        # Test Tesseract
        try:
            import pytesseract
            from PIL import Image
            
            if current_path != 'tesseract':
                pytesseract.pytesseract.tesseract_cmd = current_path
                
            version = pytesseract.get_tesseract_version()
            print(f"✅ Tesseract version: {version}")
            
            # Ask about language packs
            response = input("\nInstall additional language packs? (y/n): ").lower()
            if response == 'y':
                installer.install_language_packs()
                
        except Exception as e:
            print(f"⚠️ Tesseract found but test failed: {e}")
            
    else:
        print("❌ Tesseract OCR not found")
        print("\nTo install Tesseract OCR:")
        print("1. Visit: https://github.com/UB-Mannheim/tesseract/wiki")
        print("2. Download the Windows installer")
        print("3. Install to default location")
        print("4. Restart this script to verify")
        
        response = input("\nOpen download page in browser? (y/n): ").lower()
        if response == 'y':
            webbrowser.open(installer.tesseract_urls["latest"])
            
    print("\nPress Enter to exit...")
    input()


if __name__ == "__main__":
    main()