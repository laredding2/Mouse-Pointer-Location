import tkinter as tk
import ttkbootstrap as tb
from ttkbootstrap.constants import *
import pyautogui

class MouseTracker:
    def __init__(self, root):
        self.root = root
        self.root.title("Mouse Tracker")
        self.root.geometry("300x120")
        self.root.attributes("-topmost", True)  # Keeps the window on top

        # Main Container with padding
        self.main_frame = tb.Frame(root, padding=20)
        self.main_frame.pack(fill=BOTH, expand=YES)

        # Coordinates Label
        self.label = tb.Label(
            self.main_frame, 
            text="X: 0 | Y: 0", 
            font=("Helvetica", 24, "bold"),
            bootstyle="primary"
        )
        self.label.pack(expand=True)

        # Start the tracking loop
        self.update_coordinates()

    def update_coordinates(self):
        # Get current mouse position
        x, y = pyautogui.position()
        
        # Update the label text
        self.label.config(text=f"X: {x} | Y: {y}")
        
        # Schedule the next update (10ms delay)
        self.root.after(10, self.update_coordinates)

if __name__ == "__main__":
    # Initialize ttkbootstrap Window with a theme
    # Themes available: 'flatly', 'darkly', 'cosmo', 'superhero', etc.
    root = tb.Window(themename="darkly")
    app = MouseTracker(root)
    root.mainloop()