"""
Hotkey Manager - Global hotkey registration and handling
"""

import keyboard
import threading
import time
import logging


class HotkeyManager:
    def __init__(self, callback):
        self.callback = callback
        self.current_hotkey = 'ctrl+shift+c'
        self.is_monitoring = False
        self.monitor_thread = None
        self._stop_event = threading.Event()
        
    def update_hotkey(self, new_hotkey):
        """Update the capture hotkey"""
        try:
            # Validate hotkey format
            self._validate_hotkey(new_hotkey)
            
            # Stop current monitoring
            self.stop_monitoring()
            
            # Update hotkey
            self.current_hotkey = new_hotkey
            
            # Restart monitoring
            self.start_monitoring()
            
            logging.info(f"Hotkey updated to: {new_hotkey}")
            
        except Exception as e:
            logging.error(f"Failed to update hotkey: {e}")
            raise
            
    def _validate_hotkey(self, hotkey):
        """Validate hotkey format"""
        if not hotkey or not isinstance(hotkey, str):
            raise ValueError("Hotkey must be a non-empty string")
            
        # Basic validation - check for common modifiers
        valid_modifiers = ['ctrl', 'alt', 'shift', 'win', 'cmd']
        parts = hotkey.lower().split('+')
        
        if len(parts) < 2:
            raise ValueError("Hotkey must include at least one modifier")
            
        # Check if at least one modifier is present
        has_modifier = any(part in valid_modifiers for part in parts[:-1])
        if not has_modifier:
            raise ValueError("Hotkey must include a valid modifier (ctrl, alt, shift, win)")
            
    def start_monitoring(self):
        """Start monitoring for hotkey presses"""
        if not self.is_monitoring:
            self.is_monitoring = True
            self._stop_event.clear()
            self.monitor_thread = threading.Thread(target=self._monitor_hotkeys, daemon=True)
            self.monitor_thread.start()
            logging.info(f"Started hotkey monitoring for: {self.current_hotkey}")
            
    def stop_monitoring(self):
        """Stop monitoring for hotkey presses"""
        if self.is_monitoring:
            self.is_monitoring = False
            self._stop_event.set()
            
            # Unhook all keyboard events
            try:
                keyboard.unhook_all()
            except:
                pass
                
            if self.monitor_thread and self.monitor_thread.is_alive():
                self.monitor_thread.join(timeout=1.0)
                
            logging.info("Stopped hotkey monitoring")
            
    def _monitor_hotkeys(self):
        """Monitor for hotkey presses in background thread"""
        try:
            # Register the hotkey
            keyboard.add_hotkey(self.current_hotkey, self._on_hotkey_pressed, suppress=True)
            
            # Keep monitoring until stopped
            while self.is_monitoring and not self._stop_event.is_set():
                time.sleep(0.1)
                
        except Exception as e:
            logging.error(f"Hotkey monitoring error: {e}")
        finally:
            # Clean up
            try:
                keyboard.unhook_all()
            except:
                pass
                
    def _on_hotkey_pressed(self):
        """Handle hotkey press"""
        try:
            if self.callback and self.is_monitoring:
                # Run callback in separate thread to avoid blocking
                callback_thread = threading.Thread(target=self.callback, daemon=True)
                callback_thread.start()
                
        except Exception as e:
            logging.error(f"Hotkey callback error: {e}")
            
    def is_hotkey_available(self, hotkey):
        """Check if a hotkey combination is available (not used by system)"""
        try:
            # This is a basic check - in practice, you might want more sophisticated detection
            test_pressed = False
            
            def test_callback():
                nonlocal test_pressed
                test_pressed = True
                
            # Temporarily register the hotkey
            keyboard.add_hotkey(hotkey, test_callback, suppress=False)
            
            # Wait a moment
            time.sleep(0.1)
            
            # Remove the test hotkey
            keyboard.remove_hotkey(hotkey)
            
            return True
            
        except Exception as e:
            logging.debug(f"Hotkey availability check failed for {hotkey}: {e}")
            return False
            
    def get_pressed_keys(self):
        """Get currently pressed keys (for hotkey configuration UI)"""
        try:
            pressed = []
            
            # Check common modifier keys
            if keyboard.is_pressed('ctrl'):
                pressed.append('ctrl')
            if keyboard.is_pressed('alt'):
                pressed.append('alt')
            if keyboard.is_pressed('shift'):
                pressed.append('shift')
            if keyboard.is_pressed('win'):
                pressed.append('win')
                
            return pressed
            
        except Exception as e:
            logging.debug(f"Failed to get pressed keys: {e}")
            return []
            
    def suggest_alternative_hotkeys(self):
        """Suggest alternative hotkey combinations"""
        suggestions = [
            'ctrl+shift+c',
            'ctrl+alt+c',
            'ctrl+shift+t',
            'ctrl+alt+t',
            'ctrl+shift+x',
            'ctrl+alt+x',
            'win+shift+c',
            'win+alt+c',
            'ctrl+shift+f12',
            'ctrl+alt+f12'
        ]
        
        available = []
        for hotkey in suggestions:
            if self.is_hotkey_available(hotkey):
                available.append(hotkey)
                
        return available[:5]  # Return top 5 suggestions