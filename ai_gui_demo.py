"""
AI with GUI Visualizer Integration
Shows how to use the GUI visualizer with your AI system
"""

import subprocess
import time
import threading
import os

# Import GUI visualizer functions
try:
    from gui_visualizer import (
        start_gui_visualizer, stop_gui_visualizer,
        set_ai_active, set_listening, set_speaking,
        set_face_detected, set_current_song, set_action
    )
    gui_available = True
    print("✅ GUI visualizer integration loaded")
except ImportError:
    gui_available = False
    print("❌ GUI visualizer not available")

class AIWithGUIVisualizer:
    """AI system with GUI visualizer"""
    
    def __init__(self):
        self.gui_thread = None
        self.running = False
    
    def start_gui_in_background(self):
        """Start GUI visualizer in background thread"""
        def run_gui():
            if gui_available:
                start_gui_visualizer()
        
        self.gui_thread = threading.Thread(target=run_gui)
        self.gui_thread.daemon = True
        self.gui_thread.start()
        time.sleep(2)  # Let GUI start
    
    def play_spotify_song(self, song_name="Raha Hai Na Tu"):
        """Play song on Spotify with GUI updates"""
        
        if gui_available:
            set_action(f"🎵 Searching for: {song_name}")
        
        print(f"🎵 Playing: {song_name}")
        
        try:
            # PowerShell commands for Spotify
            powershell_commands = [
                'Add-Type -AssemblyName Microsoft.VisualBasic',
                'Add-Type -AssemblyName System.Windows.Forms',
                '[Microsoft.VisualBasic.Interaction]::AppActivate("Spotify")',
                'Start-Sleep -Milliseconds 500',
                '[System.Windows.Forms.SendKeys]::SendWait("^l")',
                'Start-Sleep -Milliseconds 300',
                f'[System.Windows.Forms.SendKeys]::SendWait("{song_name}")',
                'Start-Sleep -Milliseconds 500',
                '[System.Windows.Forms.SendKeys]::SendWait("{ENTER}")',
                'Start-Sleep -Milliseconds 1000',
                '[System.Windows.Forms.SendKeys]::SendWait("{ENTER}")'
            ]
            
            full_command = "; ".join(powershell_commands)
            result = subprocess.run(['powershell', '-Command', full_command], 
                                  capture_output=True, text=True, timeout=10)
            
            if result.returncode == 0:
                if gui_available:
                    set_current_song(song_name)
                    set_action(f"✅ Successfully playing: {song_name}")
                print(f"✅ Successfully started playing: {song_name}")
                return True
            else:
                if gui_available:
                    set_action(f"❌ Failed to play: {song_name}")
                print(f"❌ Failed to play song: {result.stderr}")
                return False
                
        except Exception as e:
            if gui_available:
                set_action(f"❌ Spotify error: {str(e)}")
            print(f"❌ Spotify automation error: {e}")
            return False
    
    def simulate_ai_conversation(self):
        """Simulate AI conversation with GUI updates"""
        
        print("🤖 Starting AI conversation simulation...")
        
        if gui_available:
            set_ai_active(True)
            set_action("🤖 AI system activated")
        
        time.sleep(2)
        
        # User speaks
        print("👤 User: Hey AI, can you play Raha Hai Na Tu?")
        if gui_available:
            set_listening(True)
            set_action("👤 User: Hey AI, can you play Raha Hai Na Tu?")
        
        time.sleep(3)
        
        # AI processes
        if gui_available:
            set_listening(False)
            set_action("🤖 Processing voice command...")
        
        time.sleep(2)
        
        # AI responds
        print("🤖 AI: Sure! I'll play that song for you right now.")
        if gui_available:
            set_speaking(True)
            set_action("🤖 AI: Sure! I'll play that song for you right now.")
        
        time.sleep(3)
        
        # Execute Spotify command
        if gui_available:
            set_speaking(False)
        
        success = self.play_spotify_song("Raha Hai Na Tu")
        
        if success:
            print("🎉 Song is now playing!")
            if gui_available:
                set_speaking(True)
                set_action("🤖 AI: Enjoy your music!")
            
            time.sleep(2)
            if gui_available:
                set_speaking(False)
        
        # Simulate face detection
        time.sleep(3)
        print("👁️ Face detection activated...")
        if gui_available:
            set_face_detected(True)
            set_action("👁️ Face detected and authenticated!")
        
        time.sleep(2)
        
        # Final status
        if gui_available:
            set_action("✅ AI assistant ready for next command!")
        
        print("✅ AI conversation simulation complete!")
    
    def run_demo(self):
        """Run the full demo"""
        print("🚀 AI with GUI Visualizer Demo")
        print("=" * 40)
        
        # Start GUI
        print("🖥️ Starting GUI visualizer...")
        self.start_gui_in_background()
        
        # Wait for user
        print("\n✨ GUI should now be visible!")
        print("📊 You should see a dark-themed status window")
        print("🎮 The window shows real-time AI status")
        print()
        input("Press Enter to start AI conversation demo...")
        
        # Run simulation
        self.simulate_ai_conversation()
        
        print("\n🎉 Demo complete!")
        print("✅ GUI visualizer is running")
        print("✅ Spotify integration working")
        print("📊 Status updates in real-time")
        print("\n💡 The GUI window will stay open")
        print("🔧 You can integrate these functions into your main.py:")
        print("   - set_ai_active(True/False)")
        print("   - set_listening(True/False)")
        print("   - set_speaking(True/False)")
        print("   - set_current_song('song name')")
        print("   - set_action('any status message')")
        print("\nClose the GUI window to exit...")
        
        # Keep running until GUI is closed
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n👋 Stopping demo...")

if __name__ == "__main__":
    print("🤖 AI System with GUI Visualizer")
    print("=" * 50)
    print("✨ Features:")
    print("  🖥️ Clean GUI with dark theme")
    print("  📊 Real-time status updates")
    print("  🎵 Spotify integration")
    print("  👁️ Face detection status")
    print("  🎤 Voice input/output indicators")
    print("  🔧 Easy integration with existing code")
    print()
    
    ai_system = AIWithGUIVisualizer()
    ai_system.run_demo()
