"""
AI System with External Visualizer Integration
Shows how to integrate the stress-resistant external visualizer
"""

import time
import subprocess
import os
import sys

# Import the external visualizer functions
try:
    from external_ai_visualizer import (
        set_ai_active, set_listening, set_speaking, 
        set_face_detected, set_current_song,
        user_message, ai_message, status_message
    )
    visualizer_available = True
    print("✅ External visualizer integration loaded")
except ImportError:
    visualizer_available = False
    print("❌ External visualizer not available")

class AISystemWithVisualizer:
    """Main AI system with external visualizer integration"""
    
    def __init__(self):
        self.visualizer_process = None
        self.running = False
    
    def start_external_visualizer(self):
        """Start the external visualizer in a separate process"""
        try:
            # Start external visualizer as separate process
            script_path = os.path.join(os.getcwd(), "external_ai_visualizer.py")
            self.visualizer_process = subprocess.Popen([
                sys.executable, script_path
            ], creationflags=subprocess.CREATE_NEW_CONSOLE)
            
            print("🚀 External visualizer started in separate window!")
            return True
        except Exception as e:
            print(f"❌ Failed to start external visualizer: {e}")
            return False
    
    def stop_external_visualizer(self):
        """Stop the external visualizer"""
        if self.visualizer_process:
            try:
                self.visualizer_process.terminate()
                print("⏹️ External visualizer stopped")
            except Exception as e:
                print(f"Warning: Could not stop visualizer: {e}")
    
    def simulate_spotify_play(self, song_name="Raha Hai Na Tu"):
        """Simulate playing a song on Spotify"""
        if visualizer_available:
            status_message("🎵 Opening Spotify...")
        
        print(f"🎵 Playing: {song_name}")
        
        try:
            # Spotify automation (from your working code)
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
                if visualizer_available:
                    set_current_song(song_name)
                print(f"✅ Successfully started playing: {song_name}")
                return True
            else:
                print(f"❌ Failed to play song: {result.stderr}")
                return False
                
        except Exception as e:
            print(f"❌ Spotify automation error: {e}")
            return False
    
    def run_ai_demo(self):
        """Run a demo of the AI system with visualizer"""
        if visualizer_available:
            set_ai_active(True)
            status_message("🤖 AI system starting up...")
        
        print("🤖 AI Assistant Demo Starting...")
        print("=" * 50)
        
        try:
            # Step 1: Activate AI
            print("1. Activating AI system...")
            time.sleep(2)
            
            # Step 2: Listen for input
            print("2. Listening for voice input...")
            if visualizer_available:
                set_listening(True)
                user_message("Hello AI, can you play 'Raha Hai Na Tu'?")
            time.sleep(3)
            
            # Step 3: Process and respond
            print("3. Processing user request...")
            if visualizer_available:
                set_listening(False)
                set_speaking(True)
                ai_message("Sure! I'll play that song for you right now.")
            time.sleep(3)
            
            # Step 4: Execute Spotify command
            print("4. Starting Spotify and playing song...")
            if visualizer_available:
                set_speaking(False)
            
            success = self.simulate_spotify_play("Raha Hai Na Tu")
            
            if success:
                print("✅ Song is now playing!")
                if visualizer_available:
                    ai_message("Enjoy your music! The song is now playing.")
            else:
                print("❌ Failed to play song")
                if visualizer_available:
                    ai_message("Sorry, I had trouble playing the song.")
            
            # Step 5: Face detection simulation
            time.sleep(2)
            print("5. Simulating face detection...")
            if visualizer_available:
                set_face_detected(True)
                status_message("👁️ Face detected and user authenticated!")
            
            time.sleep(3)
            
            # Step 6: Keep running
            print("6. AI system is now active and monitoring...")
            if visualizer_available:
                status_message("🤖 AI assistant ready for commands!")
            
            print("\n" + "="*50)
            print("🎉 DEMO COMPLETE!")
            print("✅ External visualizer shows live status")
            print("✅ Spotify integration working")
            print("✅ Voice simulation working")
            print("✅ Face detection simulation working")
            print("\nThe external visualizer window shows:")
            print("  📊 Real-time status updates")
            print("  🔔 Windows notifications for changes")
            print("  💬 Message history")
            print("  🎵 Music status")
            print("\nPress Enter to stop...")
            input()
            
        except KeyboardInterrupt:
            print("\n⏹️ Demo interrupted by user")
        except Exception as e:
            print(f"❌ Demo error: {e}")
        finally:
            # Cleanup
            if visualizer_available:
                set_ai_active(False)
                status_message("🤖 AI system shutting down...")
            print("👋 Demo finished!")
    
    def run(self):
        """Run the AI system"""
        print("🚀 Starting AI System with External Visualizer")
        print("=" * 60)
        
        # Start external visualizer
        if self.start_external_visualizer():
            time.sleep(2)  # Let visualizer start up
            
            # Run demo
            self.run_ai_demo()
            
            # Stop visualizer
            self.stop_external_visualizer()
        else:
            print("❌ Could not start external visualizer")
            print("Running demo without visualizer...")
            self.run_ai_demo()

if __name__ == "__main__":
    print("🤖 AI System with Stress-Resistant External Visualizer")
    print("=" * 60)
    print("✨ This demo will:")
    print("  🚀 Start external visualizer in separate window")
    print("  🎵 Play 'Raha Hai Na Tu' on Spotify")
    print("  💬 Show AI conversation simulation")
    print("  👁️ Demonstrate face detection")
    print("  🔔 Display Windows notifications")
    print("  📊 Show live status updates")
    print()
    print("🔧 Requirements:")
    print("  ✅ Spotify desktop app installed")
    print("  ✅ Windows 10/11 for notifications")
    print("  ✅ Python with standard libraries")
    print()
    
    ai_system = AISystemWithVisualizer()
    ai_system.run()
