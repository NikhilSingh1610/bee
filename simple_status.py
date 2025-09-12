"""
Simple AI Status Display
Lightweight, no-crash status display for your AI system
"""

import os
import time
import threading
from datetime import datetime

class SimpleAIStatus:
    """Simple status display that just works"""
    
    def __init__(self):
        self.status = {
            'ai_active': False,
            'listening': False,
            'speaking': False,
            'face_detected': False,
            'current_song': 'None',
            'last_action': 'AI ready'
        }
        self.running = False
        self.display_thread = None
    
    def update_title(self):
        """Update console window title with current status"""
        try:
            # Create status indicators
            ai_indicator = "🟢" if self.status['ai_active'] else "🔴"
            listen_indicator = "🎤" if self.status['listening'] else ""
            speak_indicator = "🔊" if self.status['speaking'] else ""
            face_indicator = "👁️" if self.status['face_detected'] else ""
            music_indicator = "🎵" if self.status['current_song'] != 'None' else ""
            
            # Build title
            title = f"AI Assistant {ai_indicator} {listen_indicator} {speak_indicator} {face_indicator} {music_indicator}"
            
            # Set window title
            os.system(f'title {title}')
        except:
            pass
    
    def show_status(self):
        """Show status in console"""
        try:
            os.system('cls')
            
            print("🤖 AI ASSISTANT STATUS")
            print("=" * 30)
            print(f"Time: {datetime.now().strftime('%H:%M:%S')}")
            print()
            
            # Status indicators
            ai_status = "🟢 ACTIVE" if self.status['ai_active'] else "🔴 INACTIVE"
            print(f"AI: {ai_status}")
            
            if self.status['listening']:
                print("🎤 LISTENING...")
            
            if self.status['speaking']:
                print("🔊 SPEAKING...")
            
            if self.status['face_detected']:
                print("👁️ FACE DETECTED")
            
            if self.status['current_song'] != 'None':
                print(f"🎵 PLAYING: {self.status['current_song']}")
            
            print()
            print(f"Last: {self.status['last_action']}")
            print()
            print("Press Ctrl+C to stop")
            
        except:
            pass
    
    def display_loop(self):
        """Simple display loop"""
        while self.running:
            try:
                self.update_title()
                self.show_status()
                time.sleep(2)  # Update every 2 seconds instead of 1
            except:
                time.sleep(2)
    
    def start(self):
        """Start the status display"""
        if not self.running:
            self.running = True
            self.display_thread = threading.Thread(target=self.display_loop)
            self.display_thread.daemon = True
            self.display_thread.start()
            return True
        return False
    
    def stop(self):
        """Stop the status display"""
        self.running = False
    
    # Simple update methods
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
ai_status = SimpleAIStatus()

# Convenience functions
def start_status_display():
    return ai_status.start()

def stop_status_display():
    ai_status.stop()

def set_ai_active(active=True):
    ai_status.set_ai_active(active)

def set_listening(listening=True):
    ai_status.set_listening(listening)

def set_speaking(speaking=True):
    ai_status.set_speaking(speaking)

def set_face_detected(detected=True):
    ai_status.set_face_detected(detected)

def set_current_song(song):
    ai_status.set_current_song(song)

def set_action(action):
    ai_status.set_action(action)

if __name__ == "__main__":
    print("🤖 Simple AI Status Display")
    print("Testing...")
    
    start_status_display()
    
    try:
        # Test sequence
        time.sleep(2)
        set_ai_active(True)
        
        time.sleep(2)
        set_listening(True)
        
        time.sleep(3)
        set_listening(False)
        set_speaking(True)
        
        time.sleep(3)
        set_speaking(False)
        set_current_song("Raha Hai Na Tu")
        
        time.sleep(3)
        set_face_detected(True)
        
        time.sleep(3)
        set_action("All systems working!")
        
        print("\nDemo running... Press Enter to stop")
        input()
        
    except KeyboardInterrupt:
        print("\nStopping...")
    
    stop_status_display()
    print("Done!")
