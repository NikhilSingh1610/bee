"""
Quick Test - Simple Spotify with Status
Just plays the song you want with simple status display
"""

import subprocess
import time
import os
from datetime import datetime

def play_raha_hai_na_tu():
    """Simple function to play your song with status"""
    
    print("🎵 Starting Spotify for 'Raha Hai Na Tu'...")
    
    # Update console title
    os.system('title 🎵 Playing Raha Hai Na Tu - AI Assistant')
    
    try:
        # PowerShell commands to control Spotify
        powershell_commands = [
            'Add-Type -AssemblyName Microsoft.VisualBasic',
            'Add-Type -AssemblyName System.Windows.Forms',
            '[Microsoft.VisualBasic.Interaction]::AppActivate("Spotify")',
            'Start-Sleep -Milliseconds 500',
            '[System.Windows.Forms.SendKeys]::SendWait("^l")',
            'Start-Sleep -Milliseconds 300',
            '[System.Windows.Forms.SendKeys]::SendWait("raha hai na tu")',
            'Start-Sleep -Milliseconds 500',
            '[System.Windows.Forms.SendKeys]::SendWait("{ENTER}")',
            'Start-Sleep -Milliseconds 1000',
            '[System.Windows.Forms.SendKeys]::SendWait("{ENTER}")'
        ]
        
        # Execute PowerShell commands
        full_command = "; ".join(powershell_commands)
        result = subprocess.run(['powershell', '-Command', full_command], 
                              capture_output=True, text=True, timeout=15)
        
        if result.returncode == 0:
            print("✅ Successfully started playing!")
            
            # Show simple status
            for i in range(10):
                os.system('cls')
                print("🎵 NOW PLAYING")
                print("=" * 20)
                print("Song: Raha Hai Na Tu")
                print(f"Time: {datetime.now().strftime('%H:%M:%S')}")
                print("Status: 🎵 Playing")
                print()
                print("🎮 Spotify Controls:")
                print("  Space = Pause/Play")
                print("  → = Next Song")
                print("  ← = Previous Song")
                print()
                print("Press Ctrl+C to stop monitoring...")
                
                time.sleep(2)
            
            return True
        else:
            print(f"❌ Failed to control Spotify: {result.stderr}")
            return False
            
    except subprocess.TimeoutExpired:
        print("⏰ Spotify command timed out")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    print("🎵 Quick Spotify Test - Raha Hai Na Tu")
    print("=" * 40)
    print("✨ This will:")
    print("  🎵 Play 'Raha Hai Na Tu' on Spotify")
    print("  📊 Show simple status display")
    print("  🎮 No crashes, no complexity")
    print()
    
    # Check if Spotify is running
    print("🔍 Checking Spotify...")
    
    try:
        # Try to activate Spotify window
        result = subprocess.run(['powershell', '-Command', 
                               'Get-Process -Name "Spotify" -ErrorAction SilentlyContinue'], 
                              capture_output=True, text=True)
        
        if "Spotify" in result.stdout:
            print("✅ Spotify is running")
        else:
            print("🚀 Starting Spotify...")
            subprocess.Popen("spotify.exe", shell=True)
            time.sleep(3)
    except:
        print("⚠️ Please make sure Spotify is installed")
    
    print()
    input("Press Enter to play 'Raha Hai Na Tu'...")
    
    success = play_raha_hai_na_tu()
    
    if success:
        print("\n🎉 Song is playing!")
        print("✅ Check Spotify - the song should be playing")
    else:
        print("\n❌ Something went wrong")
        print("💡 Make sure Spotify desktop app is installed and running")
    
    print("\n👋 Done!")
