"""
Screen Capture - Interactive screen region selection and capture
"""

import tkinter as tk
from PIL import Image, ImageTk
import pyautogui
import time
import threading


class ScreenCapture:
    def __init__(self):
        self.start_x = 0
        self.start_y = 0
        self.end_x = 0
        self.end_y = 0
        self.selection_active = False
        self.capture_window = None
        self.canvas = None
        self.screenshot = None
        self.photo = None
        self.rect_id = None
        
    def capture_region(self):
        """Capture a user-selected screen region"""
        try:
            # Take full screenshot
            self.screenshot = pyautogui.screenshot()
            
            # Create selection window
            self._create_selection_window()
            
            # Wait for selection to complete
            self.capture_window.wait_window()
            
            # Check if selection was made
            if (self.end_x > self.start_x and self.end_y > self.start_y):
                # Crop the selected region
                region = self.screenshot.crop((
                    min(self.start_x, self.end_x),
                    min(self.start_y, self.end_y),
                    max(self.start_x, self.end_x),
                    max(self.start_y, self.end_y)
                ))
                return region
            else:
                return None
                
        except Exception as e:
            print(f"Screen capture error: {e}")
            return None
            
    def _create_selection_window(self):
        """Create fullscreen selection overlay"""
        self.capture_window = tk.Toplevel()
        self.capture_window.title("Select Region")
        
        # Make window fullscreen and topmost
        self.capture_window.attributes('-fullscreen', True)
        self.capture_window.attributes('-topmost', True)
        self.capture_window.attributes('-alpha', 0.3)
        self.capture_window.configure(bg='black')
        
        # Get screen dimensions
        screen_width = self.capture_window.winfo_screenwidth()
        screen_height = self.capture_window.winfo_screenheight()
        
        # Create canvas for drawing selection
        self.canvas = tk.Canvas(
            self.capture_window,
            width=screen_width,
            height=screen_height,
            highlightthickness=0,
            bg='black'
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)
        
        # Display screenshot on canvas
        self.photo = ImageTk.PhotoImage(self.screenshot)
        self.canvas.create_image(0, 0, anchor=tk.NW, image=self.photo)
        
        # Bind mouse events
        self.canvas.bind('<Button-1>', self._on_mouse_down)
        self.canvas.bind('<B1-Motion>', self._on_mouse_drag)
        self.canvas.bind('<ButtonRelease-1>', self._on_mouse_up)
        
        # Bind keyboard events
        self.capture_window.bind('<Escape>', self._cancel_selection)
        self.capture_window.bind('<Return>', self._confirm_selection)
        
        # Focus the window
        self.capture_window.focus_set()
        
        # Add instructions
        instruction_text = "Click and drag to select region • ESC to cancel • ENTER to confirm"
        self.canvas.create_text(
            screen_width // 2, 30,
            text=instruction_text,
            fill='white',
            font=('Arial', 12, 'bold')
        )
        
    def _on_mouse_down(self, event):
        """Handle mouse button press"""
        self.start_x = event.x
        self.start_y = event.y
        self.selection_active = True
        
        # Remove previous rectangle if exists
        if self.rect_id:
            self.canvas.delete(self.rect_id)
            
    def _on_mouse_drag(self, event):
        """Handle mouse drag"""
        if self.selection_active:
            self.end_x = event.x
            self.end_y = event.y
            
            # Remove previous rectangle
            if self.rect_id:
                self.canvas.delete(self.rect_id)
                
            # Draw new selection rectangle
            self.rect_id = self.canvas.create_rectangle(
                self.start_x, self.start_y,
                self.end_x, self.end_y,
                outline='red',
                width=2,
                fill='',
                dash=(5, 5)
            )
            
            # Show selection dimensions
            width = abs(self.end_x - self.start_x)
            height = abs(self.end_y - self.start_y)
            
            # Remove previous dimension text
            self.canvas.delete('dimension_text')
            
            # Add dimension text
            center_x = (self.start_x + self.end_x) // 2
            center_y = (self.start_y + self.end_y) // 2
            
            self.canvas.create_text(
                center_x, center_y,
                text=f"{width} × {height}",
                fill='red',
                font=('Arial', 10, 'bold'),
                tags='dimension_text'
            )
            
    def _on_mouse_up(self, event):
        """Handle mouse button release"""
        if self.selection_active:
            self.end_x = event.x
            self.end_y = event.y
            self.selection_active = False
            
            # Auto-confirm if selection is reasonable
            width = abs(self.end_x - self.start_x)
            height = abs(self.end_y - self.start_y)
            
            if width > 10 and height > 10:
                # Small delay to show final selection
                self.capture_window.after(200, self._confirm_selection)
                
    def _cancel_selection(self, event=None):
        """Cancel the selection"""
        self.start_x = self.start_y = self.end_x = self.end_y = 0
        self.capture_window.destroy()
        
    def _confirm_selection(self, event=None):
        """Confirm the selection"""
        self.capture_window.destroy()
        
    def capture_full_screen(self):
        """Capture the entire screen"""
        try:
            return pyautogui.screenshot()
        except Exception as e:
            print(f"Full screen capture error: {e}")
            return None
            
    def capture_window(self, window_title=None):
        """Capture a specific window (Windows-specific implementation would go here)"""
        # This would require platform-specific code
        # For now, fall back to region selection
        return self.capture_region()
        
    def capture_coordinates(self, x1, y1, x2, y2):
        """Capture a specific coordinate region"""
        try:
            screenshot = pyautogui.screenshot()
            region = screenshot.crop((
                min(x1, x2),
                min(y1, y2),
                max(x1, x2),
                max(y1, y2)
            ))
            return region
        except Exception as e:
            print(f"Coordinate capture error: {e}")
            return None