"""
Title Bar Status - Always Visible
Updates the console window title with AI status
"""

import os
import time
from datetime import datetime

class TitleBarStatus:
    """Simple status display in window title"""
    
    def __init__(self):
        self.status = {
            'ai_active': False,
            'listening': False,
            'speaking': False,
            'current_song': 'None',
            'last_action': 'AI ready'
        }
    
    def update_title(self):
        """Update window title with current status"""
        try:
            # Build status indicators
            indicators = []
            
            if self.status['ai_active']:
                indicators.append("🟢AI")
            else:
                indicators.append("🔴AI")
            
            if self.status['listening']:
                indicators.append("🎤")
            
            if self.status['speaking']:
                indicators.append("🔊")
            
            if self.status['current_song'] != 'None':
                song = self.status['current_song'][:15] + "..." if len(self.status['current_song']) > 15 else self.status['current_song']
                indicators.append(f"🎵{song}")
            
            # Add time
            current_time = datetime.now().strftime('%H:%M:%S')
            
            # Build title
            title = f"AI Assistant [{current_time}] " + " ".join(indicators)
            
            # Set window title
            os.system(f'title {title}')
            
        except Exception as e:
            print(f"Title update error: {e}")
    
    def print_status(self):
        """Print status to console occasionally"""
        try:
            print(f"\n📊 AI Status: {self.status['last_action']}")
        except:
            pass
    
    # Status update methods
    def set_ai_active(self, active=True):
        self.status['ai_active'] = active
        self.status['last_action'] = "AI activated" if active else "AI deactivated"
        self.update_title()
        if active:
            print("✅ AI system activated")
    
    def set_listening(self, listening=True):
        self.status['listening'] = listening
        if listening:
            self.status['last_action'] = "Listening for voice..."
        self.update_title()
    
    def set_speaking(self, speaking=True):
        self.status['speaking'] = speaking
        if speaking:
            self.status['last_action'] = "AI speaking..."
        self.update_title()
    
    def set_face_detected(self, detected=True):
        self.status['face_detected'] = detected
        self.status['last_action'] = "Face detected" if detected else "Face lost"
        self.update_title()
    
    def set_current_song(self, song):
        self.status['current_song'] = song if song else 'None'
        if song and song != 'None':
            self.status['last_action'] = f"Playing: {song}"
            print(f"🎵 Now playing: {song}")
        else:
            self.status['last_action'] = "Music stopped"
        self.update_title()
    
    def set_action(self, action):
        self.status['last_action'] = action
        self.update_title()

# Global instance
title_status = TitleBarStatus()

# Convenience functions
def set_ai_active(active=True):
    title_status.set_ai_active(active)

def set_listening(listening=True):
    title_status.set_listening(listening)

def set_speaking(speaking=True):
    title_status.set_speaking(speaking)

def set_face_detected(detected=True):
    title_status.set_face_detected(detected)

def set_current_song(song):
    title_status.set_current_song(song)

def set_action(action):
    title_status.set_action(action)

# Dummy functions for compatibility
def start_gui_status():
    print("📊 Title bar status activated!")
    title_status.update_title()
    return True

def stop_gui_status():
    print("📊 Title bar status stopped")

if __name__ == "__main__":
    print("📊 Testing title bar status...")
    
    start_gui_status()
    
    # Test sequence
    time.sleep(1)
    set_ai_active(True)
    
    time.sleep(2)
    set_listening(True)
    
    time.sleep(2)
    set_listening(False)
    set_speaking(True)
    
    time.sleep(3)
    set_speaking(False)
    set_current_song("Raha Hai Na Tu")
    
    time.sleep(2)
    set_action("All systems working!")
    
    print("✅ Title bar status test complete!")
