"""
Simple GUI Status Window
A small, always-on-top status window for your AI
"""

import tkinter as tk
from tkinter import ttk
import threading
import time
from datetime import datetime

class SimpleStatusGUI:
    """Simple GUI status window that stays on top"""
    
    def __init__(self):
        self.root = None
        self.running = False
        self.status = {
            'ai_active': False,
            'listening': False,
            'speaking': False,
            'face_detected': False,
            'current_song': 'None',
            'last_action': 'AI ready'
        }
        
        # GUI elements
        self.ai_label = None
        self.voice_label = None
        self.music_label = None
        self.action_label = None
        self.time_label = None
    
    def create_window(self):
        """Create a small status window"""
        self.root = tk.Tk()
        self.root.title("AI Status")
        self.root.geometry("250x150")
        self.root.configure(bg='#1e1e1e')
        
        # Make window stay on top and not resizable
        self.root.attributes('-topmost', True)
        self.root.resizable(False, False)
        
        # Position in top-right corner
        self.root.geometry("+{}+{}".format(self.root.winfo_screenwidth() - 270, 20))
        
        # Time
        self.time_label = tk.Label(self.root, text="", 
                                  font=("Arial", 8), 
                                  fg='white', bg='#1e1e1e')
        self.time_label.pack(pady=2)
        
        # AI Status
        self.ai_label = tk.Label(self.root, text="🤖 AI: INACTIVE", 
                                font=("Arial", 9, "bold"), 
                                fg='#ff6b6b', bg='#1e1e1e')
        self.ai_label.pack(pady=1)
        
        # Voice Status
        self.voice_label = tk.Label(self.root, text="🎤 Ready", 
                                   font=("Arial", 8), 
                                   fg='#888888', bg='#1e1e1e')
        self.voice_label.pack(pady=1)
        
        # Music Status
        self.music_label = tk.Label(self.root, text="🎵 No Music", 
                                   font=("Arial", 8), 
                                   fg='#888888', bg='#1e1e1e')
        self.music_label.pack(pady=1)
        
        # Current Action
        self.action_label = tk.Label(self.root, text="AI ready", 
                                    font=("Arial", 7), 
                                    fg='#cccccc', bg='#1e1e1e',
                                    wraplength=220, justify='left')
        self.action_label.pack(pady=2)
        
        # Close button
        close_btn = tk.Button(self.root, text="×", 
                             command=self.close_window,
                             bg='#ff6b6b', fg='white',
                             font=("Arial", 8), width=3)
        close_btn.pack(side='bottom', pady=2)
    
    def update_display(self):
        """Update the GUI display"""
        if not self.root:
            return
        
        try:
            # Update time
            current_time = datetime.now().strftime('%H:%M:%S')
            self.time_label.config(text=current_time)
            
            # Update AI status
            if self.status['ai_active']:
                self.ai_label.config(text="🤖 AI: ACTIVE", fg='#51cf66')
            else:
                self.ai_label.config(text="🤖 AI: INACTIVE", fg='#ff6b6b')
            
            # Update voice status
            if self.status['listening']:
                self.voice_label.config(text="🎤 Listening...", fg='#51cf66')
            elif self.status['speaking']:
                self.voice_label.config(text="🔊 Speaking...", fg='#ffd43b')
            else:
                self.voice_label.config(text="🎤 Ready", fg='#888888')
            
            # Update music status
            if self.status['current_song'] and self.status['current_song'] != 'None':
                song_text = f"🎵 {self.status['current_song'][:20]}..." if len(self.status['current_song']) > 20 else f"🎵 {self.status['current_song']}"
                self.music_label.config(text=song_text, fg='#51cf66')
            else:
                self.music_label.config(text="🎵 No Music", fg='#888888')
            
            # Update action
            action_text = self.status['last_action'][:40] + "..." if len(self.status['last_action']) > 40 else self.status['last_action']
            self.action_label.config(text=action_text)
            
        except Exception as e:
            print(f"GUI update error: {e}")
    
    def gui_loop(self):
        """GUI update loop"""
        while self.running:
            try:
                if self.root:
                    self.root.after(0, self.update_display)
                time.sleep(1)
            except Exception as e:
                print(f"GUI loop error: {e}")
                time.sleep(1)
    
    def close_window(self):
        """Close the status window"""
        self.running = False
        if self.root:
            self.root.quit()
    
    def start(self):
        """Start the GUI status window"""
        if not self.running:
            try:
                self.running = True
                
                # Create window
                self.create_window()
                
                # Start update loop in separate thread
                self.update_thread = threading.Thread(target=self.gui_loop)
                self.update_thread.daemon = True
                self.update_thread.start()
                
                # Run GUI main loop
                self.root.mainloop()
                
                return True
            except Exception as e:
                print(f"Failed to start GUI: {e}")
                return False
        return False
    
    def stop(self):
        """Stop the GUI"""
        self.running = False
        if self.root:
            try:
                self.root.quit()
            except:
                pass
    
    # Status update methods
    def set_ai_active(self, active=True):
        self.status['ai_active'] = active
        self.status['last_action'] = "AI activated" if active else "AI deactivated"
    
    def set_listening(self, listening=True):
        self.status['listening'] = listening
        if listening:
            self.status['last_action'] = "Listening for voice..."
    
    def set_speaking(self, speaking=True):
        self.status['speaking'] = speaking
        if speaking:
            self.status['last_action'] = "AI speaking..."
    
    def set_face_detected(self, detected=True):
        self.status['face_detected'] = detected
        self.status['last_action'] = "Face detected" if detected else "Face lost"
    
    def set_current_song(self, song):
        self.status['current_song'] = song if song else 'None'
        if song and song != 'None':
            self.status['last_action'] = f"Playing: {song}"
        else:
            self.status['last_action'] = "Music stopped"
    
    def set_action(self, action):
        self.status['last_action'] = action

# Global instance
gui_status = SimpleStatusGUI()

# Convenience functions
def start_gui_status():
    return gui_status.start()

def stop_gui_status():
    gui_status.stop()

def set_ai_active(active=True):
    gui_status.set_ai_active(active)

def set_listening(listening=True):
    gui_status.set_listening(listening)

def set_speaking(speaking=True):
    gui_status.set_speaking(speaking)

def set_face_detected(detected=True):
    gui_status.set_face_detected(detected)

def set_current_song(song):
    gui_status.set_current_song(song)

def set_action(action):
    gui_status.set_action(action)

if __name__ == "__main__":
    print("🖥️ Starting Simple GUI Status Window...")
    
    # Start demo in background
    def run_demo():
        time.sleep(2)
        print("Running demo...")
        
        set_ai_active(True)
        time.sleep(2)
        
        set_listening(True)
        time.sleep(2)
        
        set_listening(False)
        set_speaking(True)
        time.sleep(3)
        
        set_speaking(False)
        set_current_song("Raha Hai Na Tu")
        time.sleep(3)
        
        set_action("All systems working!")
    
    # Start demo thread
    demo_thread = threading.Thread(target=run_demo)
    demo_thread.daemon = True
    demo_thread.start()
    
    # Start GUI
    start_gui_status()
    
    print("GUI closed!")
