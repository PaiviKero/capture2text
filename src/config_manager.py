"""
Configuration Manager - Handle application settings and persistence
"""

import json
import os
from pathlib import Path
import logging


class ConfigManager:
    def __init__(self):
        self.config_dir = Path.home() / '.capture2text'
        self.config_file = self.config_dir / 'config.json'
        self.default_config = {
            'hotkey': 'ctrl+shift+c',
            'language': 'eng',
            'ocr_mode': 3,
            'enhance_contrast': True,
            'denoise': True,
            'sharpen': False,
            'auto_rotate': True,
            'tesseract_path': '',
            'auto_start': False,
            'minimize_to_tray': True,
            'window_geometry': '500x400',
            'theme': 'default',
            'save_history': True,
            'history_limit': 100,
            'auto_copy_to_clipboard': True,
            'show_notifications': True,
            'notification_duration': 3000,
            'image_preprocessing': {
                'resize_factor': 1.0,
                'blur_kernel_size': 3,
                'morphology_kernel_size': 1,
                'threshold_method': 'otsu'
            },
            'advanced_ocr': {
                'whitelist_chars': '',
                'blacklist_chars': '',
                'custom_config': '',
                'confidence_threshold': 0.0
            }
        }
        
        self._ensure_config_dir()
        self.config = self._load_config()
        
    def _ensure_config_dir(self):
        """Ensure configuration directory exists"""
        try:
            self.config_dir.mkdir(parents=True, exist_ok=True)
        except Exception as e:
            logging.error(f"Failed to create config directory: {e}")
            
    def _load_config(self):
        """Load configuration from file"""
        try:
            if self.config_file.exists():
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    loaded_config = json.load(f)
                    
                # Merge with defaults to ensure all keys exist
                config = self.default_config.copy()
                config.update(loaded_config)
                
                # Validate and fix any invalid values
                config = self._validate_config(config)
                
                return config
            else:
                # Create default config file
                self.save_config(self.default_config)
                return self.default_config.copy()
                
        except Exception as e:
            logging.error(f"Failed to load config: {e}")
            return self.default_config.copy()
            
    def _validate_config(self, config):
        """Validate and fix configuration values"""
        # Validate hotkey
        if not isinstance(config.get('hotkey'), str) or not config['hotkey']:
            config['hotkey'] = self.default_config['hotkey']
            
        # Validate language
        if not isinstance(config.get('language'), str) or not config['language']:
            config['language'] = self.default_config['language']
            
        # Validate OCR mode
        if not isinstance(config.get('ocr_mode'), int) or config['ocr_mode'] < 0 or config['ocr_mode'] > 13:
            config['ocr_mode'] = self.default_config['ocr_mode']
            
        # Validate boolean values
        bool_keys = ['enhance_contrast', 'denoise', 'sharpen', 'auto_rotate', 
                    'auto_start', 'minimize_to_tray', 'save_history', 
                    'auto_copy_to_clipboard', 'show_notifications']
        
        for key in bool_keys:
            if not isinstance(config.get(key), bool):
                config[key] = self.default_config[key]
                
        # Validate numeric values
        if not isinstance(config.get('history_limit'), int) or config['history_limit'] < 1:
            config['history_limit'] = self.default_config['history_limit']
            
        if not isinstance(config.get('notification_duration'), int) or config['notification_duration'] < 1000:
            config['notification_duration'] = self.default_config['notification_duration']
            
        # Validate nested dictionaries
        if not isinstance(config.get('image_preprocessing'), dict):
            config['image_preprocessing'] = self.default_config['image_preprocessing'].copy()
            
        if not isinstance(config.get('advanced_ocr'), dict):
            config['advanced_ocr'] = self.default_config['advanced_ocr'].copy()
            
        return config
        
    def save_config(self, config=None):
        """Save configuration to file"""
        try:
            if config is None:
                config = self.config
            else:
                self.config = config
                
            # Validate before saving
            config = self._validate_config(config)
            
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(config, f, indent=2, ensure_ascii=False)
                
            logging.info("Configuration saved successfully")
            
        except Exception as e:
            logging.error(f"Failed to save config: {e}")
            
    def get_config(self):
        """Get current configuration"""
        return self.config.copy()
        
    def get_value(self, key, default=None):
        """Get a specific configuration value"""
        return self.config.get(key, default)
        
    def set_value(self, key, value):
        """Set a specific configuration value"""
        self.config[key] = value
        
    def update_config(self, updates):
        """Update multiple configuration values"""
        self.config.update(updates)
        
    def reset_to_defaults(self):
        """Reset configuration to defaults"""
        self.config = self.default_config.copy()
        self.save_config()
        
    def export_config(self, file_path):
        """Export configuration to a file"""
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            logging.error(f"Failed to export config: {e}")
            return False
            
    def import_config(self, file_path):
        """Import configuration from a file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                imported_config = json.load(f)
                
            # Validate imported config
            imported_config = self._validate_config(imported_config)
            
            # Update current config
            self.config = imported_config
            self.save_config()
            
            return True
        except Exception as e:
            logging.error(f"Failed to import config: {e}")
            return False
            
    def get_history_file(self):
        """Get path to history file"""
        return self.config_dir / 'history.json'
        
    def get_log_file(self):
        """Get path to log file"""
        return self.config_dir / 'capture2text.log'
        
    def setup_logging(self):
        """Setup logging configuration"""
        log_file = self.get_log_file()
        
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file, encoding='utf-8'),
                logging.StreamHandler()
            ]
        )
        
    def cleanup_old_logs(self, max_age_days=30):
        """Clean up old log files"""
        try:
            log_file = self.get_log_file()
            if log_file.exists():
                # Get file age
                import time
                file_age = time.time() - log_file.stat().st_mtime
                age_days = file_age / (24 * 3600)
                
                if age_days > max_age_days:
                    # Archive old log
                    import shutil
                    archive_name = f"capture2text_{int(time.time())}.log"
                    archive_path = self.config_dir / archive_name
                    shutil.move(str(log_file), str(archive_path))
                    
        except Exception as e:
            logging.error(f"Failed to cleanup logs: {e}")