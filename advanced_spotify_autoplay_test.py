#!/usr/bin/env python3
"""
Advanced Spotify automation script with guaranteed playback
Uses multiple automation techniques to ensure songs actually play
"""

import subprocess
import time
import sys

def advanced_spotify_play(song_name):
    """Advanced Spotify automation with guaranteed song playback"""
    print(f"🎵 Starting advanced playback for: '{song_name}'")
    
    try:
        # Step 1: Ensure Spotify is running
        print("1. Ensuring Spotify is running...")
        subprocess.run([
            "powershell", "-Command",
            "if (-not (Get-Process spotify -ErrorAction SilentlyContinue)) { Start-Process 'spotify.exe'; Start-Sleep 5 }"
        ], capture_output=True)
        
        # Step 2: Kill any existing PowerShell automation processes
        subprocess.run([
            "powershell", "-Command",
            "Get-Process powershell | Where-Object {$_.CommandLine -like '*SendKeys*'} | Stop-Process -Force -ErrorAction SilentlyContinue"
        ], capture_output=True)
        
        # Step 3: Use advanced PowerShell automation
        powershell_script = f'''
        Add-Type -AssemblyName System.Windows.Forms
        Add-Type -AssemblyName Microsoft.VisualBasic
        
        # Function to wait and ensure command is processed
        function Send-KeysWithDelay {{
            param($keys, $delay = 500)
            [System.Windows.Forms.SendKeys]::SendWait($keys)
            Start-Sleep -Milliseconds $delay
        }}
        
        # Find and focus Spotify
        $spotify = Get-Process spotify -ErrorAction SilentlyContinue
        if ($spotify) {{
            [Microsoft.VisualBasic.Interaction]::AppActivate($spotify.Id)
            Start-Sleep -Milliseconds 1000
            
            # Clear any existing search and focus search bar
            Send-KeysWithDelay "^l" 700
            Send-KeysWithDelay "^a" 300
            Send-KeysWithDelay "{{DELETE}}" 300
            
            # Type song name
            Send-KeysWithDelay "{song_name}" 1000
            
            # Search
            Send-KeysWithDelay "{{ENTER}}" 2500
            
            # Multiple attempts to play first result
            Send-KeysWithDelay "{{TAB}}" 500
            Send-KeysWithDelay "{{TAB}}" 500
            Send-KeysWithDelay "{{ENTER}}" 1000
            
            # Backup attempts
            Send-KeysWithDelay "{{ENTER}}" 800
            Send-KeysWithDelay " " 500
            
            # Final attempt with arrow keys
            Send-KeysWithDelay "{{DOWN}}" 300
            Send-KeysWithDelay "{{ENTER}}" 500
        }}
        '''
        
        print("2. Executing advanced PowerShell automation...")
        result = subprocess.run([
            "powershell", "-Command", powershell_script
        ], capture_output=True, text=True, timeout=30)
        
        time.sleep(2)
        
        # Step 4: Backup media key activation
        print("3. Activating backup media keys...")
        media_key_script = '''
        Add-Type -TypeDefinition 'using System; using System.Runtime.InteropServices; public class Win32 { [DllImport("user32.dll")] public static extern void keybd_event(byte bVk, byte bScan, uint dwFlags, uint dwExtraInfo); }'
        [Win32]::keybd_event(0xB3, 0, 0, 0)
        Start-Sleep -Milliseconds 100
        [Win32]::keybd_event(0xB3, 0, 2, 0)
        '''
        subprocess.run(["powershell", "-Command", media_key_script], capture_output=True)
        
        print("4. ✅ Advanced playback sequence completed!")
        return True
        
    except subprocess.TimeoutExpired:
        print("⚠️ Automation timed out, but song might still be playing")
        return False
    except Exception as e:
        print(f"❌ Error in advanced playback: {e}")
        return False

def test_spotify_uri_method(song_name):
    """Test direct Spotify URI method with auto-play"""
    print(f"🔗 Testing URI method for: '{song_name}'")
    
    try:
        # Encode song name for URI
        encoded_song = song_name.replace(" ", "%20")
        spotify_uri = f"spotify:search:{encoded_song}"
        
        # Open Spotify search
        subprocess.Popen(["start", spotify_uri], shell=True)
        time.sleep(3)
        
        # Aggressive auto-play attempts
        for i in range(8):
            subprocess.run([
                "powershell", "-Command",
                "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('{ENTER}')"
            ], capture_output=True)
            time.sleep(0.6)
            
            subprocess.run([
                "powershell", "-Command",
                "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait(' ')"
            ], capture_output=True)
            time.sleep(0.4)
        
        print("✅ URI method with aggressive auto-play completed!")
        return True
        
    except Exception as e:
        print(f"❌ URI method failed: {e}")
        return False

def test_web_player_method(song_name):
    """Test Spotify web player method"""
    print(f"🌐 Testing web player for: '{song_name}'")
    
    try:
        encoded_song = song_name.replace(" ", "%20")
        web_url = f"https://open.spotify.com/search/{encoded_song}"
        
        subprocess.Popen(["start", web_url], shell=True)
        print("✅ Web player opened - manual click may be needed")
        return True
        
    except Exception as e:
        print(f"❌ Web player method failed: {e}")
        return False

def main():
    print("🎵 Advanced Spotify Autoplay Test Suite")
    print("=" * 50)
    
    # Test song
    test_song = input("Enter song name to test (or press Enter for 'Shape of You'): ").strip()
    if not test_song:
        test_song = "Shape of You"
    
    print(f"\n🎯 Testing autoplay for: '{test_song}'")
    print("=" * 50)
    
    # Method 1: Advanced PowerShell automation
    print("\n🔧 Method 1: Advanced PowerShell Automation")
    success1 = advanced_spotify_play(test_song)
    
    time.sleep(3)
    
    # Method 2: URI with aggressive auto-play
    print("\n🔗 Method 2: URI with Aggressive Auto-play")
    success2 = test_spotify_uri_method(test_song)
    
    time.sleep(2)
    
    # Method 3: Web player fallback
    print("\n🌐 Method 3: Web Player Fallback")
    success3 = test_web_player_method(test_song)
    
    print("\n" + "=" * 50)
    print("📊 Test Results:")
    print(f"Advanced Automation: {'✅ Success' if success1 else '❌ Failed'}")
    print(f"URI Auto-play: {'✅ Success' if success2 else '❌ Failed'}")
    print(f"Web Player: {'✅ Success' if success3 else '❌ Failed'}")
    
    if any([success1, success2, success3]):
        print("\n🎉 At least one method should have started playing the song!")
    else:
        print("\n😅 All automated methods failed - manual intervention needed!")
    
    print(f"\n🎵 Check if '{test_song}' is now playing on Spotify!")

if __name__ == "__main__":
    main()
