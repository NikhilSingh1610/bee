"""
Simple GUI AI Visualizer
Clean, stable GUI that shows AI status without crashing
"""

import tkinter as tk
from tkinter import ttk
import threading
import time
from datetime import datetime

class SimpleGUIVisualizer:
    """Simple GUI visualizer that stays stable"""
    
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
        self.status_labels = {}
        self.time_label = None
        self.song_label = None
        self.action_label = None
    
    def create_gui(self):
        """Create the GUI window"""
        self.root = tk.Tk()
        self.root.title("🤖 AI Assistant Status")
        self.root.geometry("400x300")
        self.root.configure(bg='#2b2b2b')
        
        # Make window stay on top
        self.root.attributes('-topmost', True)
        
        # Header
        header = tk.Label(self.root, text="🤖 AI ASSISTANT", 
                         font=("Arial", 16, "bold"), 
                         fg='white', bg='#2b2b2b')
        header.pack(pady=10)
        
        # Time display
        self.time_label = tk.Label(self.root, text="", 
                                  font=("Arial", 10), 
                                  fg='#cccccc', bg='#2b2b2b')
        self.time_label.pack()
        
        # Status frame
        status_frame = tk.Frame(self.root, bg='#2b2b2b')
        status_frame.pack(pady=20, padx=20, fill='both', expand=True)
        
        # AI Status
        ai_frame = tk.Frame(status_frame, bg='#2b2b2b')
        ai_frame.pack(fill='x', pady=5)
        tk.Label(ai_frame, text="AI Core:", font=("Arial", 10, "bold"), 
                fg='white', bg='#2b2b2b', width=12, anchor='w').pack(side='left')
        self.status_labels['ai'] = tk.Label(ai_frame, text="🔴 INACTIVE", 
                                           font=("Arial", 10), fg='#ff6b6b', bg='#2b2b2b')
        self.status_labels['ai'].pack(side='left')
        
        # Voice Input
        voice_frame = tk.Frame(status_frame, bg='#2b2b2b')
        voice_frame.pack(fill='x', pady=5)
        tk.Label(voice_frame, text="Voice Input:", font=("Arial", 10, "bold"), 
                fg='white', bg='#2b2b2b', width=12, anchor='w').pack(side='left')
        self.status_labels['listening'] = tk.Label(voice_frame, text="⚫ READY", 
                                                  font=("Arial", 10), fg='#888888', bg='#2b2b2b')
        self.status_labels['listening'].pack(side='left')
        
        # Voice Output
        speak_frame = tk.Frame(status_frame, bg='#2b2b2b')
        speak_frame.pack(fill='x', pady=5)
        tk.Label(speak_frame, text="Voice Output:", font=("Arial", 10, "bold"), 
                fg='white', bg='#2b2b2b', width=12, anchor='w').pack(side='left')
        self.status_labels['speaking'] = tk.Label(speak_frame, text="⚫ SILENT", 
                                                 font=("Arial", 10), fg='#888888', bg='#2b2b2b')
        self.status_labels['speaking'].pack(side='left')
        
        # Face Detection
        face_frame = tk.Frame(status_frame, bg='#2b2b2b')
        face_frame.pack(fill='x', pady=5)
        tk.Label(face_frame, text="Face Camera:", font=("Arial", 10, "bold"), 
                fg='white', bg='#2b2b2b', width=12, anchor='w').pack(side='left')
        self.status_labels['face'] = tk.Label(face_frame, text="👁️ SCANNING", 
                                             font=("Arial", 10), fg='#888888', bg='#2b2b2b')
        self.status_labels['face'].pack(side='left')
        
        # Music Player
        music_frame = tk.Frame(status_frame, bg='#2b2b2b')
        music_frame.pack(fill='x', pady=5)
        tk.Label(music_frame, text="Music:", font=("Arial", 10, "bold"), 
                fg='white', bg='#2b2b2b', width=12, anchor='w').pack(side='left')
        self.song_label = tk.Label(music_frame, text="🎵 NO MUSIC", 
                                  font=("Arial", 10), fg='#888888', bg='#2b2b2b')
        self.song_label.pack(side='left')
        
        # Separator
        separator = tk.Frame(self.root, height=2, bg='#555555')
        separator.pack(fill='x', pady=10)
        
        # Last Action
        tk.Label(self.root, text="Last Action:", font=("Arial", 10, "bold"), 
                fg='white', bg='#2b2b2b').pack()
        self.action_label = tk.Label(self.root, text="AI ready", 
                                    font=("Arial", 10), fg='#cccccc', bg='#2b2b2b',
                                    wraplength=350)
        self.action_label.pack(pady=5)
        
        # Control buttons
        button_frame = tk.Frame(self.root, bg='#2b2b2b')
        button_frame.pack(pady=10)
        
        # Always on top toggle
        self.topmost_var = tk.BooleanVar(value=True)
        topmost_check = tk.Checkbutton(button_frame, text="Always on top", 
                                      variable=self.topmost_var,
                                      command=self.toggle_topmost,
                                      fg='white', bg='#2b2b2b',
                                      selectcolor='#2b2b2b')
        topmost_check.pack(side='left', padx=5)
        
        # Close button
        close_btn = tk.Button(button_frame, text="Close", 
                             command=self.close_gui,
                             bg='#ff6b6b', fg='white',
                             font=("Arial", 9))
        close_btn.pack(side='right', padx=5)
    
    def toggle_topmost(self):
        """Toggle always on top"""
        if self.root:
            self.root.attributes('-topmost', self.topmost_var.get())
    
    def close_gui(self):
        """Close the GUI"""
        self.running = False
        if self.root:
            self.root.quit()
    
    def update_gui(self):
        """Update GUI elements with current status"""
        if not self.root:
            return
        
        try:
            # Update time
            current_time = datetime.now().strftime('%H:%M:%S')
            self.time_label.config(text=current_time)
            
            # Update AI status
            if self.status['ai_active']:
                self.status_labels['ai'].config(text="🟢 ACTIVE", fg='#51cf66')
            else:
                self.status_labels['ai'].config(text="🔴 INACTIVE", fg='#ff6b6b')
            
            # Update listening status
            if self.status['listening']:
                self.status_labels['listening'].config(text="🎤 LISTENING", fg='#51cf66')
            else:
                self.status_labels['listening'].config(text="⚫ READY", fg='#888888')
            
            # Update speaking status
            if self.status['speaking']:
                self.status_labels['speaking'].config(text="🔊 SPEAKING", fg='#ffd43b')
            else:
                self.status_labels['speaking'].config(text="⚫ SILENT", fg='#888888')
            
            # Update face detection
            if self.status['face_detected']:
                self.status_labels['face'].config(text="👁️ DETECTED", fg='#51cf66')
            else:
                self.status_labels['face'].config(text="👁️ SCANNING", fg='#888888')
            
            # Update song
            if self.status['current_song'] and self.status['current_song'] != 'None':
                song_text = f"🎵 {self.status['current_song']}"
                self.song_label.config(text=song_text, fg='#51cf66')
            else:
                self.song_label.config(text="🎵 NO MUSIC", fg='#888888')
            
            # Update last action
            self.action_label.config(text=self.status['last_action'])
            
        except Exception as e:
            print(f"GUI update error: {e}")
    
    def gui_loop(self):
        """Main GUI update loop"""
        while self.running:
            try:
                if self.root:
                    self.root.after(0, self.update_gui)
                time.sleep(0.5)  # Update every 0.5 seconds
            except Exception as e:
                print(f"GUI loop error: {e}")
                time.sleep(1)
    
    def start(self):
        """Start the GUI visualizer"""
        if not self.running:
            try:
                self.running = True
                
                # Create GUI in main thread
                self.create_gui()
                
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
        """Stop the GUI visualizer"""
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
            self.status['last_action'] = "Listening for voice input..."
    
    def set_speaking(self, speaking=True):
        self.status['speaking'] = speaking
        if speaking:
            self.status['last_action'] = "AI is speaking..."
    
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
gui_visualizer = SimpleGUIVisualizer()

# Convenience functions
def start_gui_visualizer():
    """Start the GUI visualizer"""
    return gui_visualizer.start()

def stop_gui_visualizer():
    """Stop the GUI visualizer"""
    gui_visualizer.stop()

def set_ai_active(active=True):
    gui_visualizer.set_ai_active(active)

def set_listening(listening=True):
    gui_visualizer.set_listening(listening)

def set_speaking(speaking=True):
    gui_visualizer.set_speaking(speaking)

def set_face_detected(detected=True):
    gui_visualizer.set_face_detected(detected)

def set_current_song(song):
    gui_visualizer.set_current_song(song)

def set_action(action):
    gui_visualizer.set_action(action)

if __name__ == "__main__":
    print("🤖 Simple GUI AI Visualizer")
    print("Starting GUI...")
    
    # Start demo in background
    def run_demo():
        time.sleep(3)
        print("Running demo sequence...")
        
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
        
        set_face_detected(True)
        time.sleep(2)
        
        set_action("All systems working perfectly!")
    
    # Start demo thread
    demo_thread = threading.Thread(target=run_demo)
    demo_thread.daemon = True
    demo_thread.start()
    
    # Start GUI (this will block until window is closed)
    start_gui_visualizer()
    
    print("GUI closed!")
