"""
Simple script to close the AI Visualizer GUI
"""
import tkinter as tk
import sys
import os

def close_visualizer():
    """Close any running visualizer windows"""
    try:
        # Try to import and stop the visualizer
        from desktop_visualizer import stop_desktop_overlay
        stop_desktop_overlay()
        print("✅ Visualizer closed successfully!")
    except Exception as e:
        print(f"⚠️ Could not close via module: {e}")
    
    # Force close any tkinter windows
    try:
        root = tk.Tk()
        root.withdraw()
        for widget in root.winfo_children():
            if isinstance(widget, tk.Toplevel):
                widget.destroy()
        root.quit()
        root.destroy()
        print("✅ Forced close of tkinter windows")
    except Exception as e:
        print(f"⚠️ Could not force close: {e}")

if __name__ == "__main__":
    print("🔴 Closing AI Visualizer...")
    close_visualizer()
    print("🔴 Close operation completed")
