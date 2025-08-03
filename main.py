#!/usr/bin/env python3
"""
Capture2Text - Advanced OCR Screen Capture Tool
Captures screen regions and converts text to clipboard with high accuracy
"""

import tkinter as tk
from tkinter import ttk, messagebox
import threading
import sys
import os
from pathlib import Path

# Add the src directory to the path
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

from ocr_engine import OCREngine
from screen_capture import ScreenCapture
from hotkey_manager import HotkeyManager
from config_manager import ConfigManager


class Capture2TextApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Capture2Text - OCR Screen Capture")
        self.root.geometry("500x400")
        self.root.resizable(True, True)
        
        # Initialize components
        self.config_manager = ConfigManager()
        self.ocr_engine = OCREngine(self.config_manager)
        self.screen_capture = ScreenCapture()
        self.hotkey_manager = HotkeyManager(self.on_capture_hotkey)
        
        # Check Tesseract availability
        self.tesseract_available = self.ocr_engine.is_tesseract_available()
        
        # UI state
        self.is_capturing = False
        
        self.setup_ui()
        self.load_settings()
        
        # Start hotkey monitoring in background thread
        self.hotkey_thread = threading.Thread(target=self.hotkey_manager.start_monitoring, daemon=True)
        self.hotkey_thread.start()
        
    def setup_ui(self):
        """Setup the main UI"""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="Capture2Text", font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Hotkey configuration
        ttk.Label(main_frame, text="Capture Hotkey:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.hotkey_var = tk.StringVar(value="ctrl+shift+c")
        hotkey_frame = ttk.Frame(main_frame)
        hotkey_frame.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=5)
        
        self.hotkey_entry = ttk.Entry(hotkey_frame, textvariable=self.hotkey_var, width=20)
        self.hotkey_entry.pack(side=tk.LEFT, padx=(0, 5))
        
        ttk.Button(hotkey_frame, text="Update", command=self.update_hotkey).pack(side=tk.LEFT)
        
        # Language selection
        ttk.Label(main_frame, text="OCR Language:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.language_var = tk.StringVar(value="eng")
        language_combo = ttk.Combobox(main_frame, textvariable=self.language_var, width=30)
        language_combo['values'] = [
            'eng - English',
            'eng+deu - English + German',
            'eng+fra - English + French', 
            'eng+spa - English + Spanish',
            'eng+ita - English + Italian',
            'eng+por - English + Portuguese',
            'eng+rus - English + Russian',
            'eng+chi_sim - English + Chinese Simplified',
            'eng+jpn - English + Japanese',
            'eng+kor - English + Korean',
            'eng+ara - English + Arabic',
            'deu - German',
            'fra - French',
            'spa - Spanish',
            'ita - Italian',
            'por - Portuguese',
            'rus - Russian',
            'chi_sim - Chinese Simplified',
            'chi_tra - Chinese Traditional',
            'jpn - Japanese',
            'kor - Korean',
            'ara - Arabic'
        ]
        language_combo.grid(row=2, column=1, sticky=(tk.W, tk.E), pady=5)
        language_combo.bind('<<ComboboxSelected>>', self.on_language_change)
        
        # OCR Engine Mode
        ttk.Label(main_frame, text="OCR Mode:").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.ocr_mode_var = tk.StringVar(value="3")
        ocr_mode_combo = ttk.Combobox(main_frame, textvariable=self.ocr_mode_var, width=30)
        ocr_mode_combo['values'] = [
            '3 - Default (Automatic)',
            '6 - Single uniform block',
            '7 - Single text line',
            '8 - Single word',
            '13 - Raw line (no formatting)'
        ]
        ocr_mode_combo.grid(row=3, column=1, sticky=(tk.W, tk.E), pady=5)
        ocr_mode_combo.bind('<<ComboboxSelected>>', self.on_ocr_mode_change)
        
        # Image preprocessing options
        preprocessing_frame = ttk.LabelFrame(main_frame, text="Image Enhancement", padding="5")
        preprocessing_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        preprocessing_frame.columnconfigure(1, weight=1)
        
        self.enhance_contrast_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(preprocessing_frame, text="Enhance Contrast", 
                       variable=self.enhance_contrast_var).grid(row=0, column=0, sticky=tk.W)
        
        self.denoise_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(preprocessing_frame, text="Remove Noise", 
                       variable=self.denoise_var).grid(row=0, column=1, sticky=tk.W)
        
        self.sharpen_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(preprocessing_frame, text="Sharpen Image", 
                       variable=self.sharpen_var).grid(row=1, column=0, sticky=tk.W)
        
        self.auto_rotate_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(preprocessing_frame, text="Auto-rotate Text", 
                       variable=self.auto_rotate_var).grid(row=1, column=1, sticky=tk.W)
        
        # Control buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=5, column=0, columnspan=2, pady=20)
        
        self.capture_btn = ttk.Button(button_frame, text="Capture Screen Region", 
                                     command=self.manual_capture, style="Accent.TButton")
        self.capture_btn.pack(side=tk.LEFT, padx=5)
        
        ttk.Button(button_frame, text="Test OCR", command=self.test_ocr).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Settings", command=self.open_settings).pack(side=tk.LEFT, padx=5)
        
        # Add Tesseract installation button if not available
        if not self.tesseract_available:
            ttk.Button(button_frame, text="Install Tesseract", 
                      command=self.install_tesseract, style="Accent.TButton").pack(side=tk.LEFT, padx=5)
        
        # Status and log
        status_frame = ttk.LabelFrame(main_frame, text="Status & Log", padding="5")
        status_frame.grid(row=6, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        status_frame.columnconfigure(0, weight=1)
        status_frame.rowconfigure(1, weight=1)
        
        # Set initial status based on Tesseract availability
        if self.tesseract_available:
            initial_status = "Ready - Press hotkey to capture"
        else:
            initial_status = "⚠️ Tesseract OCR not found - Install Tesseract to enable OCR"
        self.status_var = tk.StringVar(value=initial_status)
        status_label = ttk.Label(status_frame, textvariable=self.status_var)
        status_label.grid(row=0, column=0, sticky=tk.W)
        
        # Log text area
        log_frame = ttk.Frame(status_frame)
        log_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(5, 0))
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
        
        self.log_text = tk.Text(log_frame, height=8, wrap=tk.WORD)
        log_scrollbar = ttk.Scrollbar(log_frame, orient=tk.VERTICAL, command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=log_scrollbar.set)
        
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        log_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Configure main frame row weights
        main_frame.rowconfigure(6, weight=1)
        
    def log_message(self, message):
        """Add message to log"""
        self.log_text.insert(tk.END, f"{message}\n")
        self.log_text.see(tk.END)
        self.root.update_idletasks()
        
    def update_status(self, status):
        """Update status label"""
        self.status_var.set(status)
        self.root.update_idletasks()
        
    def load_settings(self):
        """Load settings from config"""
        config = self.config_manager.get_config()
        self.hotkey_var.set(config.get('hotkey', 'ctrl+shift+c'))
        self.language_var.set(config.get('language', 'eng'))
        self.ocr_mode_var.set(str(config.get('ocr_mode', 3)))
        self.enhance_contrast_var.set(config.get('enhance_contrast', False))
        self.denoise_var.set(config.get('denoise', False))
        self.sharpen_var.set(config.get('sharpen', False))
        self.auto_rotate_var.set(config.get('auto_rotate', False))
        
    def save_settings(self):
        """Save current settings"""
        config = {
            'hotkey': self.hotkey_var.get(),
            'language': self.language_var.get().split(' - ')[0],
            'ocr_mode': int(self.ocr_mode_var.get().split(' - ')[0]),
            'enhance_contrast': self.enhance_contrast_var.get(),
            'denoise': self.denoise_var.get(),
            'sharpen': self.sharpen_var.get(),
            'auto_rotate': self.auto_rotate_var.get()
        }
        self.config_manager.save_config(config)
        
    def update_hotkey(self):
        """Update the capture hotkey"""
        try:
            new_hotkey = self.hotkey_var.get()
            self.hotkey_manager.update_hotkey(new_hotkey)
            self.save_settings()
            self.log_message(f"Hotkey updated to: {new_hotkey}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to update hotkey: {str(e)}")
            
    def on_language_change(self, event=None):
        """Handle language selection change"""
        language = self.language_var.get().split(' - ')[0]
        self.ocr_engine.set_language(language)
        self.save_settings()
        self.log_message(f"OCR language changed to: {language}")
        
    def on_ocr_mode_change(self, event=None):
        """Handle OCR mode change"""
        mode = int(self.ocr_mode_var.get().split(' - ')[0])
        self.ocr_engine.set_ocr_mode(mode)
        self.save_settings()
        self.log_message(f"OCR mode changed to: {mode}")
        
    def on_capture_hotkey(self):
        """Handle hotkey press"""
        if not self.is_capturing:
            threading.Thread(target=self.perform_capture, daemon=True).start()
            
    def manual_capture(self):
        """Manual capture button pressed"""
        if not self.is_capturing:
            threading.Thread(target=self.perform_capture, daemon=True).start()
            
    def perform_capture(self):
        """Perform the screen capture and OCR"""
        try:
            self.is_capturing = True
            
            # Check if Tesseract is available
            if not self.tesseract_available:
                self.log_message("❌ Tesseract OCR not available")
                self.update_status("Cannot capture - Tesseract OCR not installed")
                messagebox.showerror("OCR Not Available", 
                                   "Tesseract OCR is not installed.\n\nClick 'Install Tesseract' button to install it.")
                return
            
            self.update_status("Select screen region to capture...")
            self.log_message("Starting screen capture...")
            
            # Hide main window during capture
            self.root.withdraw()
            
            # Capture screen region
            image = self.screen_capture.capture_region()
            
            if image is None:
                self.log_message("Capture cancelled by user")
                return
                
            self.update_status("Processing image...")
            self.log_message("Image captured, processing with OCR...")
            
            # Configure OCR engine with current settings
            self.ocr_engine.configure(
                enhance_contrast=self.enhance_contrast_var.get(),
                denoise=self.denoise_var.get(),
                sharpen=self.sharpen_var.get(),
                auto_rotate=self.auto_rotate_var.get()
            )
            
            # Perform OCR
            text = self.ocr_engine.extract_text(image)
            
            if text.strip():
                # Copy to clipboard
                import pyperclip
                pyperclip.copy(text)
                self.log_message(f"Text extracted and copied to clipboard:\n{text[:100]}{'...' if len(text) > 100 else ''}")
                self.update_status(f"Success! Copied {len(text)} characters to clipboard")
            else:
                self.log_message("No text found in the captured image")
                self.update_status("No text detected in captured region")
                
        except Exception as e:
            error_msg = f"Error during capture: {str(e)}"
            self.log_message(error_msg)
            self.update_status("Capture failed - see log for details")
            messagebox.showerror("Capture Error", error_msg)
            
        finally:
            self.is_capturing = False
            # Show main window again
            self.root.deiconify()
            
    def test_ocr(self):
        """Test OCR with a sample image"""
        try:
            from tkinter import filedialog
            file_path = filedialog.askopenfilename(
                title="Select image for OCR test",
                filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp *.tiff *.gif")]
            )
            
            if file_path:
                self.update_status("Testing OCR...")
                self.log_message(f"Testing OCR on: {file_path}")
                
                from PIL import Image
                image = Image.open(file_path)
                
                # Configure OCR engine
                self.ocr_engine.configure(
                    enhance_contrast=self.enhance_contrast_var.get(),
                    denoise=self.denoise_var.get(),
                    sharpen=self.sharpen_var.get(),
                    auto_rotate=self.auto_rotate_var.get()
                )
                
                text = self.ocr_engine.extract_text(image)
                
                if text.strip():
                    # Show result in a new window
                    self.show_ocr_result(text)
                    self.log_message(f"OCR test completed. Found {len(text)} characters.")
                else:
                    self.log_message("OCR test: No text found in image")
                    messagebox.showinfo("OCR Test", "No text detected in the image")
                    
                self.update_status("OCR test completed")
                
        except Exception as e:
            error_msg = f"OCR test failed: {str(e)}"
            self.log_message(error_msg)
            messagebox.showerror("OCR Test Error", error_msg)
            
    def show_ocr_result(self, text):
        """Show OCR result in a new window"""
        result_window = tk.Toplevel(self.root)
        result_window.title("OCR Test Result")
        result_window.geometry("600x400")
        
        frame = ttk.Frame(result_window, padding="10")
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="Extracted Text:", font=("Arial", 12, "bold")).pack(anchor=tk.W)
        
        text_frame = ttk.Frame(frame)
        text_frame.pack(fill=tk.BOTH, expand=True, pady=(5, 0))
        
        text_widget = tk.Text(text_frame, wrap=tk.WORD)
        scrollbar = ttk.Scrollbar(text_frame, orient=tk.VERTICAL, command=text_widget.yview)
        text_widget.configure(yscrollcommand=scrollbar.set)
        
        text_widget.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        text_widget.insert(tk.END, text)
        text_widget.config(state=tk.DISABLED)
        
        # Copy button
        def copy_text():
            import pyperclip
            pyperclip.copy(text)
            messagebox.showinfo("Copied", "Text copied to clipboard!")
            
        ttk.Button(frame, text="Copy to Clipboard", command=copy_text).pack(pady=(10, 0))
        
    def open_settings(self):
        """Open advanced settings window"""
        settings_window = tk.Toplevel(self.root)
        settings_window.title("Advanced Settings")
        settings_window.geometry("400x300")
        settings_window.transient(self.root)
        settings_window.grab_set()
        
        frame = ttk.Frame(settings_window, padding="10")
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="Advanced OCR Settings", font=("Arial", 12, "bold")).pack(pady=(0, 10))
        
        # Tesseract path
        ttk.Label(frame, text="Tesseract Path (leave empty for auto-detect):").pack(anchor=tk.W)
        tesseract_var = tk.StringVar(value=self.config_manager.get_config().get('tesseract_path', ''))
        tesseract_entry = ttk.Entry(frame, textvariable=tesseract_var, width=50)
        tesseract_entry.pack(fill=tk.X, pady=(0, 10))
        
        # Auto-start with Windows
        auto_start_var = tk.BooleanVar(value=self.config_manager.get_config().get('auto_start', False))
        ttk.Checkbutton(frame, text="Start with Windows", variable=auto_start_var).pack(anchor=tk.W, pady=5)
        
        # Minimize to tray
        minimize_tray_var = tk.BooleanVar(value=self.config_manager.get_config().get('minimize_to_tray', True))
        ttk.Checkbutton(frame, text="Minimize to system tray", variable=minimize_tray_var).pack(anchor=tk.W, pady=5)
        
        # Save button
        def save_advanced_settings():
            config = self.config_manager.get_config()
            config['tesseract_path'] = tesseract_var.get()
            config['auto_start'] = auto_start_var.get()
            config['minimize_to_tray'] = minimize_tray_var.get()
            self.config_manager.save_config(config)
            
            if tesseract_var.get():
                self.ocr_engine.set_tesseract_path(tesseract_var.get())
                
            messagebox.showinfo("Settings", "Advanced settings saved!")
            settings_window.destroy()
            
        ttk.Button(frame, text="Save Settings", command=save_advanced_settings).pack(pady=20)
        
    def install_tesseract(self):
        """Open Tesseract installation helper"""
        try:
            import subprocess
            import sys
            
            # Run the Tesseract installer helper
            subprocess.Popen([sys.executable, "install_tesseract.py", "--gui"], 
                           cwd=os.path.dirname(__file__))
            
        except Exception as e:
            # Fallback to opening download page
            import webbrowser
            webbrowser.open("https://github.com/UB-Mannheim/tesseract/wiki")
            messagebox.showinfo("Install Tesseract", 
                              "Opening Tesseract download page in browser.\n\n" +
                              "After installation, restart Capture2Text.")
                              
    def refresh_tesseract_status(self):
        """Refresh Tesseract availability status"""
        old_status = self.tesseract_available
        self.tesseract_available = self.ocr_engine.is_tesseract_available()
        
        if old_status != self.tesseract_available:
            if self.tesseract_available:
                self.log_message("✅ Tesseract OCR is now available!")
                self.update_status("Ready - Press hotkey to capture")
                # Remove install button if it exists
                # Note: In a full implementation, you'd need to track the button reference
            else:
                self.log_message("⚠️ Tesseract OCR is no longer available")
                self.update_status("⚠️ Tesseract OCR not found - Install Tesseract to enable OCR")
        
    def run(self):
        """Start the application"""
        try:
            self.log_message("Capture2Text started successfully")
            self.log_message(f"Current hotkey: {self.hotkey_var.get()}")
            
            if self.tesseract_available:
                self.log_message("✅ Tesseract OCR is available")
                self.log_message("Ready to capture screen regions")
            else:
                self.log_message("⚠️ Tesseract OCR not found")
                self.log_message("Click 'Install Tesseract' to enable OCR functionality")
                self.log_message("Screen capture will work, but text extraction requires Tesseract")
            
            # Handle window close
            self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
            
            self.root.mainloop()
            
        except KeyboardInterrupt:
            self.log_message("Application interrupted by user")
        except Exception as e:
            self.log_message(f"Application error: {str(e)}")
            messagebox.showerror("Application Error", str(e))
        finally:
            self.cleanup()
            
    def on_closing(self):
        """Handle application closing"""
        self.save_settings()
        self.cleanup()
        self.root.destroy()
        
    def cleanup(self):
        """Cleanup resources"""
        try:
            self.hotkey_manager.stop_monitoring()
        except:
            pass


def main():
    """Main entry point with command line argument support"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Capture2Text - Advanced OCR Screen Capture Tool")
    parser.add_argument("--test", action="store_true", help="Run installation test")
    parser.add_argument("--version", action="version", version="Capture2Text 1.0.0")
    parser.add_argument("--config", help="Path to custom config file")
    parser.add_argument("--language", help="Set OCR language (e.g., eng, deu, fra)")
    parser.add_argument("--hotkey", help="Set capture hotkey (e.g., ctrl+shift+c)")
    
    args = parser.parse_args()
    
    if args.test:
        # Run installation test
        import subprocess
        subprocess.run([sys.executable, "test_installation.py"])
        return
    
    try:
        app = Capture2TextApp()
        
        # Apply command line overrides
        if args.language:
            app.language_var.set(args.language)
            app.on_language_change()
            
        if args.hotkey:
            app.hotkey_var.set(args.hotkey)
            app.update_hotkey()
        
        app.run()
        
    except KeyboardInterrupt:
        print("\nApplication interrupted by user")
    except Exception as e:
        print(f"Application error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()