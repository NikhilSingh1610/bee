"""
External AI Visualizer - Stress-Resistant
Uses Windows native APIs for maximum stability
Completely separate from main AI system
"""

import subprocess
import time
import json
import os
import threading
from datetime import datetime
import sys

class ExternalAIVisualizer:
    """External visualizer using Windows PowerShell notifications"""
    
    def __init__(self):
        self.data_file = "ai_status.json"
        self.running = False
        self.last_status = {}
        
        # Initialize status file
        self.init_status_file()
        
    def init_status_file(self):
        """Initialize the status data file"""
        default_status = {
            'ai_active': False,
            'listening': False,
            'speaking': False,
            'face_detected': False,
            'current_song': 'None',
            'last_message': 'AI system ready...',
            'timestamp': time.time(),
            'messages': []
        }
        
        try:
            with open(self.data_file, 'w') as f:
                json.dump(default_status, f, indent=2)
            print(f"✅ Initialized status file: {self.data_file}")
        except Exception as e:
            print(f"❌ Failed to initialize status file: {e}")
    
    def read_status(self):
        """Read current status from file"""
        try:
            if os.path.exists(self.data_file):
                with open(self.data_file, 'r') as f:
                    return json.load(f)
        except Exception as e:
            print(f"Warning: Could not read status file: {e}")
        
        # Return default if file doesn't exist or is corrupted
        return {
            'ai_active': False,
            'listening': False,
            'speaking': False,
            'face_detected': False,
            'current_song': 'None',
            'last_message': 'AI system ready...',
            'timestamp': time.time(),
            'messages': []
        }
    
    def show_windows_notification(self, title, message, duration=3):
        """Show Windows 10/11 native notification"""
        try:
            # PowerShell command for Windows notifications
            ps_script = f'''
Add-Type -AssemblyName System.Windows.Forms
$notification = New-Object System.Windows.Forms.NotifyIcon
$notification.Icon = [System.Drawing.SystemIcons]::Information
$notification.BalloonTipIcon = [System.Windows.Forms.ToolTipIcon]::Info
$notification.BalloonTipText = "{message}"
$notification.BalloonTipTitle = "{title}"
$notification.Visible = $true
$notification.ShowBalloonTip({duration * 1000})
Start-Sleep -Seconds {duration}
$notification.Dispose()
'''
            
            # Run PowerShell script
            subprocess.run(['powershell', '-Command', ps_script], 
                         capture_output=True, text=True, timeout=10)
            
        except Exception as e:
            print(f"Notification error: {e}")
    
    def show_console_status(self, status):
        """Show status in console with colors"""
        os.system('cls')  # Clear screen
        
        print("=" * 60)
        print("🤖 EXTERNAL AI VISUALIZER - STRESS RESISTANT".center(60))
        print("=" * 60)
        
        # Current time
        current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        print(f"⏰ Time: {current_time}")
        print()
        
        # AI Status
        ai_status = "🟢 ACTIVE" if status['ai_active'] else "🔴 INACTIVE"
        print(f"🤖 AI Core: {ai_status}")
        
        # Voice status
        listen_status = "🎤 LISTENING" if status['listening'] else "⚫ READY"
        speak_status = "🔊 SPEAKING" if status['speaking'] else "⚫ SILENT"
        print(f"🎧 Voice Input: {listen_status}")
        print(f"🔊 Voice Output: {speak_status}")
        
        # Face detection
        face_status = "👁️ DETECTED" if status['face_detected'] else "👁️‍🗨️ SCANNING"
        print(f"📷 Face Camera: {face_status}")
        
        # Music
        if status['current_song'] and status['current_song'] != 'None':
            print(f"🎵 Music: PLAYING - {status['current_song']}")
        else:
            print(f"🎵 Music: NO MUSIC")
        
        print()
        print("💬 Current Status:")
        print(f"   {status['last_message']}")
        
        print()
        print("📝 Recent Messages:")
        recent_messages = status.get('messages', [])[-3:]
        if recent_messages:
            for msg in recent_messages:
                timestamp = msg.get('timestamp', time.time())
                time_str = datetime.fromtimestamp(timestamp).strftime('%H:%M:%S')
                msg_type = msg.get('type', 'system')
                text = msg.get('text', '')
                
                icon = {'user': '👤', 'ai': '🤖', 'system': '📢'}.get(msg_type, '📢')
                print(f"   [{time_str}] {icon} {text}")
        else:
            print("   No recent messages...")
        
        print()
        print("=" * 60)
        print("🔄 Updates every 2 seconds | Press Ctrl+C to stop")
        print("=" * 60)
    
    def check_for_changes(self, current_status):
        """Check for status changes and show notifications"""
        if not self.last_status:
            self.last_status = current_status.copy()
            return
        
        # Check for AI activation
        if current_status['ai_active'] != self.last_status['ai_active']:
            if current_status['ai_active']:
                self.show_windows_notification("🤖 AI Assistant", "AI system activated!")
            else:
                self.show_windows_notification("🤖 AI Assistant", "AI system deactivated")
        
        # Check for voice input
        if current_status['listening'] and not self.last_status['listening']:
            self.show_windows_notification("🎤 Voice Input", "Listening for voice commands...")
        
        # Check for voice output
        if current_status['speaking'] and not self.last_status['speaking']:
            self.show_windows_notification("🔊 AI Speaking", "AI is responding...")
        
        # Check for face detection
        if current_status['face_detected'] != self.last_status['face_detected']:
            if current_status['face_detected']:
                self.show_windows_notification("👁️ Face Detection", "Face detected and recognized!")
            else:
                self.show_windows_notification("👁️ Face Detection", "Face lost from view")
        
        # Check for music changes
        if current_status['current_song'] != self.last_status['current_song']:
            if current_status['current_song'] and current_status['current_song'] != 'None':
                self.show_windows_notification("🎵 Music Player", 
                    f"Now playing: {current_status['current_song']}")
            elif self.last_status['current_song'] and self.last_status['current_song'] != 'None':
                self.show_windows_notification("🎵 Music Player", "Music stopped")
        
        self.last_status = current_status.copy()
    
    def monitor_loop(self):
        """Main monitoring loop"""
        print("🚀 Starting external AI visualizer...")
        print("📊 This visualizer reads status from ai_status.json")
        print("🔔 Shows Windows notifications for changes")
        print("🖥️ Updates console display every 2 seconds")
        print()
        
        while self.running:
            try:
                # Read current status
                current_status = self.read_status()
                
                # Show in console
                self.show_console_status(current_status)
                
                # Check for changes and notify
                self.check_for_changes(current_status)
                
                # Wait before next update
                time.sleep(2)
                
            except KeyboardInterrupt:
                print("\n⏹️ Stopping visualizer...")
                break
            except Exception as e:
                print(f"❌ Monitor error: {e}")
                time.sleep(5)  # Wait longer on error
        
        self.running = False
    
    def start(self):
        """Start the visualizer"""
        if not self.running:
            self.running = True
            self.monitor_thread = threading.Thread(target=self.monitor_loop)
            self.monitor_thread.daemon = True
            self.monitor_thread.start()
            return True
        return False
    
    def stop(self):
        """Stop the visualizer"""
        self.running = False

class AIStatusUpdater:
    """Helper class for updating AI status from main system"""
    
    def __init__(self, data_file="ai_status.json"):
        self.data_file = data_file
    
    def update_status(self, **kwargs):
        """Update AI status in the data file"""
        try:
            # Read current status
            if os.path.exists(self.data_file):
                with open(self.data_file, 'r') as f:
                    status = json.load(f)
            else:
                status = {
                    'ai_active': False,
                    'listening': False,
                    'speaking': False,
                    'face_detected': False,
                    'current_song': 'None',
                    'last_message': 'AI system ready...',
                    'timestamp': time.time(),
                    'messages': []
                }
            
            # Update with new values
            status.update(kwargs)
            status['timestamp'] = time.time()
            
            # Write back to file
            with open(self.data_file, 'w') as f:
                json.dump(status, f, indent=2)
            
            return True
        except Exception as e:
            print(f"Failed to update status: {e}")
            return False
    
    def add_message(self, text, msg_type='system'):
        """Add a message to the log"""
        try:
            # Read current status
            if os.path.exists(self.data_file):
                with open(self.data_file, 'r') as f:
                    status = json.load(f)
            else:
                status = {'messages': []}
            
            # Add new message
            message = {
                'text': text,
                'type': msg_type,
                'timestamp': time.time()
            }
            
            if 'messages' not in status:
                status['messages'] = []
            
            status['messages'].append(message)
            
            # Keep only last 10 messages
            if len(status['messages']) > 10:
                status['messages'] = status['messages'][-10:]
            
            status['timestamp'] = time.time()
            
            # Write back to file
            with open(self.data_file, 'w') as f:
                json.dump(status, f, indent=2)
            
            return True
        except Exception as e:
            print(f"Failed to add message: {e}")
            return False

# Convenience functions for easy integration
status_updater = AIStatusUpdater()

def set_ai_active(active=True):
    status_updater.update_status(ai_active=active)
    if active:
        status_updater.add_message("🤖 AI system activated", "system")
    else:
        status_updater.add_message("🤖 AI system deactivated", "system")

def set_listening(listening=True):
    status_updater.update_status(listening=listening)
    if listening:
        status_updater.update_status(last_message="🎤 Listening for voice input...")
        status_updater.add_message("Started listening for voice", "system")
    else:
        status_updater.add_message("Stopped listening", "system")

def set_speaking(speaking=True):
    status_updater.update_status(speaking=speaking)
    if speaking:
        status_updater.update_status(last_message="🔊 AI is speaking...")
        status_updater.add_message("AI started speaking", "system")
    else:
        status_updater.add_message("AI finished speaking", "system")

def set_face_detected(detected=True):
    status_updater.update_status(face_detected=detected)
    if detected:
        status_updater.update_status(last_message="👁️ Face detected and recognized")
        status_updater.add_message("Face detected", "system")
    else:
        status_updater.update_status(last_message="👁️ Face lost from view")
        status_updater.add_message("Face lost", "system")

def set_current_song(song_name):
    status_updater.update_status(current_song=song_name)
    if song_name and song_name != "None":
        status_updater.update_status(last_message=f"🎵 Now playing: {song_name}")
        status_updater.add_message(f"Started playing: {song_name}", "system")
    else:
        status_updater.update_status(last_message="🎵 Music stopped")
        status_updater.add_message("Music playback stopped", "system")

def user_message(message):
    status_updater.update_status(last_message=f"👤 User: {message}")
    status_updater.add_message(message, "user")

def ai_message(message):
    status_updater.update_status(last_message=f"🤖 AI: {message}")
    status_updater.add_message(message, "ai")

def status_message(message):
    status_updater.update_status(last_message=message)
    status_updater.add_message(message, "system")

if __name__ == "__main__":
    print("🚀 External AI Visualizer - Stress Resistant")
    print("=" * 50)
    print("✨ Features:")
    print("  📊 File-based status reading (no threading conflicts)")
    print("  🔔 Windows native notifications")
    print("  🖥️ Console display with live updates")
    print("  💪 Stress-resistant design")
    print("  🔄 Automatic error recovery")
    print("  📁 Uses ai_status.json for communication")
    print()
    
    # Create visualizer
    visualizer = ExternalAIVisualizer()
    
    # Start monitoring
    if visualizer.start():
        try:
            # Demo sequence in background
            def run_demo():
                time.sleep(3)
                
                print("Starting demo sequence...")
                set_ai_active(True)
                
                time.sleep(2)
                set_listening(True)
                user_message("Hello AI, how are you today?")
                
                time.sleep(3)
                set_listening(False)
                set_speaking(True)
                ai_message("Hello! I'm doing great, thank you!")
                
                time.sleep(4)
                set_speaking(False)
                user_message("Can you play some music?")
                
                time.sleep(2)
                status_message("🎵 Starting Spotify...")
                
                time.sleep(3)
                set_current_song("Raha Hai Na Tu")
                ai_message("Playing your favorite song!")
                
                time.sleep(2)
                set_face_detected(True)
                status_message("👁️ Face authentication successful!")
            
            # Start demo in background
            demo_thread = threading.Thread(target=run_demo)
            demo_thread.daemon = True
            demo_thread.start()
            
            # Run main monitor
            visualizer.monitor_loop()
            
        except KeyboardInterrupt:
            print("\n👋 Stopping visualizer...")
            visualizer.stop()
    else:
        print("❌ Failed to start visualizer")
