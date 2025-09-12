"""
Minimal AI Visualizer Integration
Add this to your existing main.py - it won't break anything
"""

import os
import time
from datetime import datetime

class MinimalStatus:
    """Ultra-simple status that never crashes"""
    
    def __init__(self):
        self.current_status = "AI Ready"
        self.song_playing = None
    
    def update(self, status="", song=None):
        """Update status and console title"""
        try:
            if status:
                self.current_status = status
            if song:
                self.song_playing = song
            
            # Build simple title
            title_parts = ["AI"]
            if self.song_playing:
                title_parts.append(f"🎵 {self.song_playing}")
            if status:
                title_parts.append(status)
            
            title = " - ".join(title_parts)
            os.system(f'title {title}')
            
            # Simple console output
            print(f"[{datetime.now().strftime('%H:%M:%S')}] {self.current_status}")
            
        except:
            pass  # Never crash

# Global instance
status = MinimalStatus()

# Super simple functions to add to your main.py
def show_status(text):
    """Show status - never crashes"""
    try:
        status.update(text)
    except:
        pass

def show_song(song_name):
    """Show current song - never crashes"""
    try:
        status.update(f"🎵 Playing: {song_name}", song_name)
    except:
        pass

def show_listening():
    """Show listening status"""
    try:
        status.update("🎤 Listening...")
    except:
        pass

def show_speaking():
    """Show speaking status"""
    try:
        status.update("🔊 Speaking...")
    except:
        pass

def show_ready():
    """Show ready status"""
    try:
        status.update("✅ Ready")
    except:
        pass

# Example of how to integrate into your existing handle_spotify_control function
def spotify_integration_example():
    """Example of how to add to your existing Spotify function"""
    
    # At the start of your handle_spotify_control function, add:
    show_status("🎵 Processing Spotify command...")
    
    # When successfully playing a song, add:
    # show_song("Raha Hai Na Tu")  # or whatever song name you extracted
    
    # When done, add:
    # show_ready()

if __name__ == "__main__":
    print("🤖 Minimal AI Status Integration")
    print("=" * 40)
    print("✨ This is how to integrate into your main.py:")
    print()
    print("1. Copy the MinimalStatus class")
    print("2. Add these function calls in your existing code:")
    print("   - show_status('message') anywhere")
    print("   - show_song('song name') when playing music")
    print("   - show_listening() when listening")
    print("   - show_speaking() when speaking")
    print()
    print("🎮 Demo:")
    
    # Demo
    show_status("🤖 AI Starting...")
    time.sleep(2)
    
    show_listening()
    time.sleep(2)
    
    show_status("🎵 Playing music...")
    show_song("Raha Hai Na Tu")
    time.sleep(3)
    
    show_speaking()
    time.sleep(2)
    
    show_ready()
    
    print("\n✅ Integration complete!")
    print("💡 Just add these function calls to your existing main.py")
    print("🔥 No complex threading, no crashes, just simple status updates")
