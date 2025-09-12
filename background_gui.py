"""
Background GUI Status - Non-blocking version
Runs in background without blocking the main AI
"""

import tkinter as tk
import threading
import time
from datetime import datetime
import subprocess
import sys
import os

def start_background_gui():
    """Start the GUI status window in a separate process"""
    try:
        script_path = os.path.join(os.path.dirname(__file__), "gui_status.py")
        subprocess.Popen([sys.executable, script_path], 
                        creationflags=subprocess.CREATE_NEW_CONSOLE if os.name == 'nt' else 0)
        print("✅ Background GUI status started!")
        return True
    except Exception as e:
        print(f"❌ Failed to start background GUI: {e}")
        return False

class SimpleStatusUpdater:
    """Simple status updater for the GUI"""
    
    def __init__(self):
        self.status_file = "ai_status_gui.txt"
    
    def update_status(self, **kwargs):
        """Update status via file"""
        try:
            status_data = {}
            
            # Read existing status
            if os.path.exists(self.status_file):
                with open(self.status_file, 'r') as f:
                    for line in f:
                        if '=' in line:
                            key, value = line.strip().split('=', 1)
                            status_data[key] = value
            
            # Update with new values
            status_data.update(kwargs)
            status_data['timestamp'] = str(time.time())
            
            # Write back
            with open(self.status_file, 'w') as f:
                for key, value in status_data.items():
                    f.write(f"{key}={value}\n")
            
            return True
        except Exception as e:
            print(f"Status update error: {e}")
            return False

# Global updater
status_updater = SimpleStatusUpdater()

# Simple functions that work without GUI complications
def set_ai_active(active=True):
    status_updater.update_status(ai_active=str(active))

def set_listening(listening=True):
    status_updater.update_status(listening=str(listening))
    if listening:
        status_updater.update_status(last_action="🎤 Listening for voice...")

def set_speaking(speaking=True):
    status_updater.update_status(speaking=str(speaking))
    if speaking:
        status_updater.update_status(last_action="🔊 AI speaking...")

def set_face_detected(detected=True):
    status_updater.update_status(face_detected=str(detected))

def set_current_song(song):
    status_updater.update_status(current_song=song if song else 'None')
    if song and song != 'None':
        status_updater.update_status(last_action=f"🎵 Playing: {song}")

def set_action(action):
    status_updater.update_status(last_action=action)

if __name__ == "__main__":
    print("🎮 Testing background GUI status...")
    
    if start_background_gui():
        print("✅ GUI started in background")
        
        # Test updates
        time.sleep(3)
        set_ai_active(True)
        set_action("🤖 Testing status updates...")
        
        time.sleep(2)
        set_listening(True)
        
        time.sleep(2)
        set_listening(False)
        set_speaking(True)
        
        time.sleep(3)
        set_speaking(False)
        set_current_song("Raha Hai Na Tu")
        
        print("✅ Test complete! Check the GUI window for updates.")
    else:
        print("❌ Failed to start GUI")
