"""
Desktop AI Status Visualizer - Always visible overlay window
"""
import tkinter as tk
from tkinter import ttk
import threading
import time

class DesktopStatusOverlay:
    def __init__(self):
        self.root = None
        self.status_label = None
        self.song_label = None
        self.action_label = None
        self.running = False
        
        # Status variables
        self.ai_active = False
        self.listening = False
        self.speaking = False
        self.face_detected = False
        self.current_song = "No music playing"
        self.current_action = "Ready"
        
    def start_overlay(self):
        """Start the desktop overlay window"""
        if self.running:
            return True
            
        def run_gui():
            try:
                self.root = tk.Tk()
                self.root.title("AI Status")
                
                # Window configuration - small overlay in top-right corner
                window_width = 300
                window_height = 120
                screen_width = self.root.winfo_screenwidth()
                screen_height = self.root.winfo_screenheight()
                
                # Position in top-right corner
                x = screen_width - window_width - 20
                y = 20
                
                self.root.geometry(f"{window_width}x{window_height}+{x}+{y}")
                
                # Make window always on top and semi-transparent
                self.root.attributes('-topmost', True)
                self.root.attributes('-alpha', 0.9)
                self.root.resizable(False, False)
                
                # Dark theme
                self.root.configure(bg='#1a1a1a')
                
                # Create status display
                self.setup_widgets()
                
                # Start update loop
                self.running = True
                self.update_display()
                
                # Run the GUI
                self.root.mainloop()
                
            except Exception as e:
                print(f"Desktop overlay error: {e}")
                self.running = False
        
        # Start GUI in separate thread
        gui_thread = threading.Thread(target=run_gui, daemon=True)
        gui_thread.start()
        
        # Wait a moment for GUI to start
        time.sleep(1)
        return self.running
    
    def setup_widgets(self):
        """Setup the status display widgets"""
        # Title
        title_label = tk.Label(
            self.root, 
            text="🤖 AI Assistant",
            font=("Arial", 12, "bold"),
            fg='#00ff88',
            bg='#1a1a1a'
        )
        title_label.pack(pady=(5, 2))
        
        # Status indicator
        self.status_label = tk.Label(
            self.root,
            text="💤 Standby",
            font=("Arial", 10),
            fg='#ffffff',
            bg='#1a1a1a'
        )
        self.status_label.pack(pady=2)
        
        # Current action
        self.action_label = tk.Label(
            self.root,
            text="Ready",
            font=("Arial", 9),
            fg='#cccccc',
            bg='#1a1a1a'
        )
        self.action_label.pack(pady=2)
        
        # Song display
        self.song_label = tk.Label(
            self.root,
            text="♪ No music playing",
            font=("Arial", 8),
            fg='#88ccff',
            bg='#1a1a1a'
        )
        self.song_label.pack(pady=2)
    
    def update_display(self):
        """Update the display with current status"""
        if not self.running or not self.root:
            return
            
        try:
            # Update status indicator
            if self.speaking:
                status_text = "🗣️ Speaking"
                status_color = '#ff6666'
            elif self.listening:
                status_text = "🎤 Listening"
                status_color = '#66ff66'
            elif self.ai_active:
                status_text = "✅ Active"
                status_color = '#00ff88'
            else:
                status_text = "💤 Standby"
                status_color = '#888888'
            
            if self.status_label:
                self.status_label.config(text=status_text, fg=status_color)
            
            # Update action
            if self.action_label:
                self.action_label.config(text=self.current_action)
            
            # Update song
            if self.song_label:
                song_text = f"♪ {self.current_song}"
                if len(song_text) > 30:
                    song_text = song_text[:27] + "..."
                self.song_label.config(text=song_text)
            
            # Schedule next update
            if self.root:
                self.root.after(500, self.update_display)
                
        except Exception as e:
            print(f"Display update error: {e}")
    
    def stop_overlay(self):
        """Stop the overlay"""
        self.running = False
        if self.root:
            try:
                self.root.quit()
                self.root.destroy()
            except:
                pass
        self.root = None

# Global overlay instance
_overlay = None

def start_gui_status():
    """Start the desktop status overlay"""
    global _overlay
    try:
        if _overlay is None:
            _overlay = DesktopStatusOverlay()
        
        success = _overlay.start_overlay()
        if success:
            print("🖥️ Desktop AI Status Overlay started!")
            return True
        else:
            print("❌ Failed to start desktop overlay")
            return False
            
    except Exception as e:
        print(f"Desktop overlay startup error: {e}")
        return False

def stop_gui_status():
    """Stop the desktop status overlay"""
    global _overlay
    try:
        if _overlay:
            _overlay.stop_overlay()
            _overlay = None
        print("🛑 Desktop overlay stopped")
    except Exception as e:
        print(f"Stop overlay error: {e}")

def set_ai_active(active=True):
    """Set AI active status"""
    global _overlay
    if _overlay:
        _overlay.ai_active = active
        print(f"✅ AI Status: {'Active' if active else 'Inactive'}")

def set_listening(listening=True):
    """Set listening status"""
    global _overlay
    if _overlay:
        _overlay.listening = listening
        if not listening:
            _overlay.speaking = False
        print(f"🎤 Listening: {'ON' if listening else 'OFF'}")

def set_speaking(speaking=True):
    """Set speaking status"""
    global _overlay
    if _overlay:
        _overlay.speaking = speaking
        if speaking:
            _overlay.listening = False
        print(f"🗣️ Speaking: {'ON' if speaking else 'OFF'}")

def set_face_detected(detected=True):
    """Set face detection status"""
    global _overlay
    if _overlay:
        _overlay.face_detected = detected

def set_current_song(song):
    """Set current playing song"""
    global _overlay
    if _overlay and song:
        _overlay.current_song = song
        print(f"🎵 Now playing: {song}")

def set_action(action):
    """Set current action"""
    global _overlay
    if _overlay and action:
        _overlay.current_action = action
        print(f"🎯 Action: {action}")

# Demo function
def demo_overlay():
    """Demo the desktop overlay"""
    print("🎬 Starting desktop overlay demo...")
    
    if start_gui_status():
        time.sleep(2)
        
        set_ai_active(True)
        time.sleep(2)
        
        set_action("🎤 Calibrating microphone...")
        time.sleep(2)
        
        set_listening(True)
        set_action("🎤 Listening for commands...")
        time.sleep(3)
        
        set_listening(False)
        set_speaking(True)
        set_action("🗣️ Processing your request...")
        time.sleep(2)
        
        set_speaking(False)
        set_action("🎵 Playing music...")
        set_current_song("Raha Hai Na Tu")
        time.sleep(3)
        
        set_action("✅ Ready for next command")
        time.sleep(2)
        
        print("✅ Desktop overlay demo complete!")
        print("Press Ctrl+C to stop or the overlay will continue running...")
        
        # Keep demo running
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            stop_gui_status()
            print("Demo stopped!")
    else:
        print("❌ Failed to start overlay demo")

if __name__ == "__main__":
    demo_overlay()
