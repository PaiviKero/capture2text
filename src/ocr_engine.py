"""
OCR Engine - Advanced text recognition with multiple preprocessing techniques
"""

import cv2
import numpy as np
import pytesseract
from PIL import Image, ImageEnhance, ImageFilter
import os
import logging


class OCREngine:
    def __init__(self, config_manager):
        self.config_manager = config_manager
        self.language = 'eng'
        self.ocr_mode = 3  # PSM_AUTO
        
        # Image preprocessing settings - use gentler defaults
        self.enhance_contrast = False  # Often makes things worse
        self.denoise = False          # Can blur text
        self.sharpen = False
        self.auto_rotate = False      # Can fail and corrupt image
        
        # Initialize Tesseract
        self._setup_tesseract()
        
    def _setup_tesseract(self):
        """Setup Tesseract OCR engine"""
        config = self.config_manager.get_config()
        tesseract_path = config.get('tesseract_path', '')
        
        if tesseract_path and os.path.exists(tesseract_path):
            pytesseract.pytesseract.tesseract_cmd = tesseract_path
            logging.info(f"Using configured Tesseract path: {tesseract_path}")
        else:
            # Try common Windows installation paths
            common_paths = [
                r'C:\Program Files\Tesseract-OCR\tesseract.exe',
                r'C:\Program Files (x86)\Tesseract-OCR\tesseract.exe',
                r'C:\Users\{}\AppData\Local\Programs\Tesseract-OCR\tesseract.exe'.format(os.getenv('USERNAME', '')),
                r'C:\tesseract\tesseract.exe'
            ]
            
            tesseract_found = False
            for path in common_paths:
                if os.path.exists(path):
                    pytesseract.pytesseract.tesseract_cmd = path
                    tesseract_found = True
                    logging.info(f"Found Tesseract at: {path}")
                    break
            
            if not tesseract_found:
                logging.warning("Tesseract not found in common paths. OCR may not work.")
                    
    def set_tesseract_path(self, path):
        """Set custom Tesseract path"""
        if os.path.exists(path):
            pytesseract.pytesseract.tesseract_cmd = path
            
    def set_language(self, language):
        """Set OCR language"""
        self.language = language
        
    def set_ocr_mode(self, mode):
        """Set OCR page segmentation mode"""
        self.ocr_mode = mode
        
    def configure(self, enhance_contrast=True, denoise=True, sharpen=False, auto_rotate=True):
        """Configure image preprocessing options"""
        self.enhance_contrast = enhance_contrast
        self.denoise = denoise
        self.sharpen = sharpen
        self.auto_rotate = auto_rotate
        
    def preprocess_image(self, image):
        """Apply minimal preprocessing to improve OCR accuracy without corrupting text"""
        # Convert PIL Image to OpenCV format
        if isinstance(image, Image.Image):
            opencv_image = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
        else:
            opencv_image = image
            
        # Convert to grayscale
        if len(opencv_image.shape) == 3:
            gray = cv2.cvtColor(opencv_image, cv2.COLOR_BGR2GRAY)
        else:
            gray = opencv_image
            
        processed = gray.copy()
        
        # Auto-rotate text if enabled (be very careful with this)
        if self.auto_rotate:
            try:
                processed = self._auto_rotate_text(processed)
            except:
                # If auto-rotation fails, just use original
                processed = gray.copy()
            
        # Very gentle denoising if enabled
        if self.denoise:
            # Only use very light median blur to remove noise
            processed = cv2.medianBlur(processed, 3)
            
        # Gentle contrast enhancement if enabled
        if self.enhance_contrast:
            # Use simple contrast enhancement instead of CLAHE
            processed = cv2.convertScaleAbs(processed, alpha=1.2, beta=10)
            
        # Sharpen if enabled (very gentle)
        if self.sharpen:
            kernel = np.array([[0,-1,0],
                             [-1, 5,-1],
                             [0,-1,0]])
            processed = cv2.filter2D(processed, -1, kernel)
        
        # Only apply thresholding if any preprocessing was done
        # Otherwise, let Tesseract handle the original image
        if self.denoise or self.enhance_contrast or self.sharpen or self.auto_rotate:
            # Use adaptive thresholding for better results
            processed = cv2.adaptiveThreshold(processed, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
                                            cv2.THRESH_BINARY, 11, 2)
        
        # Convert back to PIL Image
        return Image.fromarray(processed)
        
    def _auto_rotate_text(self, image):
        """Automatically detect and correct text rotation"""
        try:
            # Use Tesseract's OSD (Orientation and Script Detection)
            temp_image = Image.fromarray(image)
            osd = pytesseract.image_to_osd(temp_image, output_type=pytesseract.Output.DICT)
            angle = osd.get('rotate', 0)
            
            if abs(angle) > 1:  # Only rotate if angle is significant
                # Rotate the image
                (h, w) = image.shape[:2]
                center = (w // 2, h // 2)
                M = cv2.getRotationMatrix2D(center, angle, 1.0)
                rotated = cv2.warpAffine(image, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
                return rotated
                
        except Exception as e:
            logging.debug(f"Auto-rotation failed: {e}")
            
        return image
        
    def extract_text(self, image):
        """Extract text from image using OCR"""
        try:
            # Only preprocess if any preprocessing options are enabled
            if self.enhance_contrast or self.denoise or self.sharpen or self.auto_rotate:
                processed_image = self.preprocess_image(image)
            else:
                # Use original image for best results when no preprocessing is needed
                processed_image = image
            
            # Configure Tesseract
            custom_config = f'--oem 3 --psm {self.ocr_mode} -l {self.language}'
            
            # Don't use character whitelist for multi-word text as it can cause issues
            # Only add whitelist for single character/word recognition (PSM 8, 10)
            if self.ocr_mode in [8, 10]:  # Single word or single character
                custom_config += ' -c tessedit_char_whitelist=0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz!@#$%^&*()_+-=[]{}|;:,.<>?/~` '
            
            # Extract text
            text = pytesseract.image_to_string(processed_image, config=custom_config)
            
            # Post-process text
            text = self._post_process_text(text)
            
            return text
            
        except Exception as e:
            logging.error(f"OCR extraction failed: {e}")
            raise Exception(f"OCR failed: {str(e)}")
            
    def _post_process_text(self, text):
        """Post-process extracted text to improve quality"""
        if not text:
            return ""
            
        # Remove excessive whitespace
        lines = text.split('\n')
        cleaned_lines = []
        
        for line in lines:
            line = line.strip()
            if line:  # Only keep non-empty lines
                # Fix common OCR errors
                line = self._fix_common_ocr_errors(line)
                cleaned_lines.append(line)
                
        # Join lines with single newlines
        result = '\n'.join(cleaned_lines)
        
        # Remove excessive spaces
        import re
        result = re.sub(r' +', ' ', result)
        
        return result.strip()
        
    def _fix_common_ocr_errors(self, text):
        """Fix common OCR recognition errors"""
        import re
        
        result = text
        
        # Only fix very obvious and safe replacements to avoid creating gibberish
        # Fix common punctuation errors
        result = result.replace(',,', ',')
        result = result.replace('..', '.')
        result = result.replace(';;', ';')
        
        # Fix obvious character substitutions only in specific contexts
        # Be very conservative to avoid making text worse
        
        # Fix pipe character that's clearly meant to be I (only at word boundaries)
        result = re.sub(r'\b\|\b', 'I', result)
        
        # Fix obvious l/1 confusion only when it's clearly wrong
        # Only replace 1 with l when it's between letters (not in numbers)
        result = re.sub(r'(?<=[a-zA-Z])1(?=[a-zA-Z])', 'l', result)
        
        return result
        
    def get_available_languages(self):
        """Get list of available Tesseract languages"""
        try:
            langs = pytesseract.get_languages(config='')
            return langs
        except Exception as e:
            logging.error(f"Failed to get available languages: {e}")
            return ['eng']  # Default fallback
            
    def test_tesseract_installation(self):
        """Test if Tesseract is properly installed and accessible"""
        try:
            # Create a simple test image
            test_image = Image.new('RGB', (200, 50), color='white')
            
            # Try to run OCR on it
            pytesseract.image_to_string(test_image)
            return True, "Tesseract is working correctly"
            
        except pytesseract.TesseractNotFoundError:
            return False, "Tesseract not found. Please install Tesseract OCR."
        except Exception as e:
            return False, f"Tesseract test failed: {str(e)}"
            
    def is_tesseract_available(self):
        """Check if Tesseract is available"""
        try:
            pytesseract.get_tesseract_version()
            return True
        except:
            return False