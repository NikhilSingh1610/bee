#!/usr/bin/env python3
"""
Test script for improved Spotify autoplay functionality
This will test the enhanced Spotify integration with automatic song playback
"""

import subprocess
import time
import sys
import os

def test_spotify_automation():
    """Test the enhanced Spotify automation features"""
    print("🎵 Testing Enhanced Spotify Automation")
    print("=" * 50)
    
    try:
        # Test 1: Check if Spotify is installed
        print("1. Checking Spotify installation...")
        result = subprocess.run(["powershell", "-Command", "Get-Process spotify -ErrorAction SilentlyContinue"], 
                               capture_output=True, text=True)
        
        if "spotify" not in result.stdout.lower():
            print("   Starting Spotify...")
            subprocess.run(["powershell", "-Command", "Start-Process 'spotify.exe'"])
            time.sleep(4)
        else:
            print("   ✅ Spotify is already running")
        
        # Test 2: Focus Spotify window
        print("2. Focusing Spotify window...")
        subprocess.run(["powershell", "-Command", 
                       "Add-Type -AssemblyName Microsoft.VisualBasic; $spotify = Get-Process spotify -ErrorAction SilentlyContinue; if($spotify) { [Microsoft.VisualBasic.Interaction]::AppActivate($spotify.Id) }"], 
                      capture_output=True)
        time.sleep(1)
        print("   ✅ Spotify window focused")
        
        # Test 3: Test search functionality
        print("3. Testing search automation...")
        
        # Focus search bar with Ctrl+L
        subprocess.run(["powershell", "-Command", 
                       "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('^l')"], 
                      capture_output=True)
        time.sleep(0.5)
        
        # Clear and search for a popular song
        test_song = "Shape of You"
        subprocess.run(["powershell", "-Command", 
                       "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('^a')"], 
                      capture_output=True)
        time.sleep(0.2)
        
        subprocess.run(["powershell", "-Command", 
                       f"Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('{test_song}')"], 
                      capture_output=True)
        time.sleep(1)
        
        subprocess.run(["powershell", "-Command", 
                       "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('{ENTER}')"], 
                      capture_output=True)
        time.sleep(2)
        print(f"   ✅ Searched for '{test_song}'")
        
        # Test 4: Navigate to Songs section and play first result
        print("4. Navigating to Songs section and attempting to play...")
        
        # Wait for search results to load
        time.sleep(1)
        
        # Press Tab to get to the filter options, then navigate to Songs
        subprocess.run(["powershell", "-Command", 
                       "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('{TAB}')"], 
                      capture_output=True)
        time.sleep(0.3)
        
        # Press Right arrow to navigate to Songs tab (usually second option)
        subprocess.run(["powershell", "-Command", 
                       "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('{RIGHT}')"], 
                      capture_output=True)
        time.sleep(0.3)
        
        # Press Enter to select Songs filter
        subprocess.run(["powershell", "-Command", 
                       "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('{ENTER}')"], 
                      capture_output=True)
        time.sleep(1)
        
        # Now navigate to the first song result and play it
        subprocess.run(["powershell", "-Command", 
                       "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('{TAB}{ENTER}')"], 
                      capture_output=True)
        time.sleep(1)
        print("   ✅ Navigated to Songs section and sent play command")
        
        # Test 5: Test media key controls and volume
        print("5. Testing media key controls and volume...")
        
        # Play/Pause media key
        ps_command = """
        Add-Type -AssemblyName System.Windows.Forms
        Add-Type -TypeDefinition 'using System; using System.Runtime.InteropServices; public class Win32 { [DllImport("user32.dll")] public static extern void keybd_event(byte bVk, byte bScan, uint dwFlags, uint dwExtraInfo); }'
        [Win32]::keybd_event(0xB3, 0, 0, 0)
        Start-Sleep -Milliseconds 100
        [Win32]::keybd_event(0xB3, 0, 2, 0)
        """
        subprocess.run(["powershell", "-Command", ps_command], capture_output=True)
        print("   ✅ Media key play/pause tested")
        
        # Test volume controls
        print("6. Testing volume controls...")
        
        # Volume Up (using Ctrl+Up in Spotify)
        subprocess.run(["powershell", "-Command", 
                       "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('^{UP}')"], 
                      capture_output=True)
        time.sleep(0.5)
        print("   ✅ Volume up tested (Ctrl+Up)")
        
        # Volume Down (using Ctrl+Down in Spotify)
        subprocess.run(["powershell", "-Command", 
                       "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('^{DOWN}')"], 
                      capture_output=True)
        time.sleep(0.5)
        print("   ✅ Volume down tested (Ctrl+Down)")
        
        # System volume controls using media keys
        print("7. Testing system volume controls...")
        
        # Volume Up media key
        volume_up_command = """
        Add-Type -AssemblyName System.Windows.Forms
        Add-Type -TypeDefinition 'using System; using System.Runtime.InteropServices; public class Win32 { [DllImport("user32.dll")] public static extern void keybd_event(byte bVk, byte bScan, uint dwFlags, uint dwExtraInfo); }'
        [Win32]::keybd_event(0xAF, 0, 0, 0)
        Start-Sleep -Milliseconds 100
        [Win32]::keybd_event(0xAF, 0, 2, 0)
        """
        subprocess.run(["powershell", "-Command", volume_up_command], capture_output=True)
        time.sleep(0.3)
        print("   ✅ System volume up tested")
        
        # Volume Down media key
        volume_down_command = """
        Add-Type -AssemblyName System.Windows.Forms
        Add-Type -TypeDefinition 'using System; using System.Runtime.InteropServices; public class Win32 { [DllImport("user32.dll")] public static extern void keybd_event(byte bVk, byte bScan, uint dwFlags, uint dwExtraInfo); }'
        [Win32]::keybd_event(0xAE, 0, 0, 0)
        Start-Sleep -Milliseconds 100
        [Win32]::keybd_event(0xAE, 0, 2, 0)
        """
        subprocess.run(["powershell", "-Command", volume_down_command], capture_output=True)
        time.sleep(0.3)
        print("   ✅ System volume down tested")
        
        print("\n🎉 All Spotify automation tests completed!")
        print("If music started playing, the integration is working correctly!")
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        print("Some features might not work as expected.")

def test_volume_controls():
    """Test volume control functions"""
    print("\n🔊 Testing Volume Control Functions")
    print("=" * 50)
    
    # Focus Spotify first
    subprocess.run(["powershell", "-Command", 
                   "Add-Type -AssemblyName Microsoft.VisualBasic; $spotify = Get-Process spotify -ErrorAction SilentlyContinue; if($spotify) { [Microsoft.VisualBasic.Interaction]::AppActivate($spotify.Id) }"], 
                  capture_output=True)
    time.sleep(0.5)
    
    # Spotify volume controls
    print("1. Testing Spotify app volume controls...")
    
    # Volume up in Spotify (Ctrl+Up)
    subprocess.run(["powershell", "-Command", 
                   "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('^{UP}')"], 
                  capture_output=True)
    print("   ✅ Spotify volume up (Ctrl+Up)")
    time.sleep(0.5)
    
    # Volume down in Spotify (Ctrl+Down)
    subprocess.run(["powershell", "-Command", 
                   "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('^{DOWN}')"], 
                  capture_output=True)
    print("   ✅ Spotify volume down (Ctrl+Down)")
    time.sleep(0.5)
    
    # System volume controls
    print("2. Testing system volume controls...")
    
    # System volume up
    volume_up_cmd = """
    Add-Type -TypeDefinition 'using System; using System.Runtime.InteropServices; public class Win32 { [DllImport("user32.dll")] public static extern void keybd_event(byte bVk, byte bScan, uint dwFlags, uint dwExtraInfo); }'
    [Win32]::keybd_event(0xAF, 0, 0, 0); Start-Sleep -Milliseconds 50; [Win32]::keybd_event(0xAF, 0, 2, 0)
    """
    subprocess.run(["powershell", "-Command", volume_up_cmd], capture_output=True)
    print("   ✅ System volume up")
    time.sleep(0.5)
    
    # System volume down  
    volume_down_cmd = """
    Add-Type -TypeDefinition 'using System; using System.Runtime.InteropServices; public class Win32 { [DllImport("user32.dll")] public static extern void keybd_event(byte bVk, byte bScan, uint dwFlags, uint dwExtraInfo); }'
    [Win32]::keybd_event(0xAE, 0, 0, 0); Start-Sleep -Milliseconds 50; [Win32]::keybd_event(0xAE, 0, 2, 0)
    """
    subprocess.run(["powershell", "-Command", volume_down_cmd], capture_output=True)
    print("   ✅ System volume down")
    
    print("\n🎉 Volume control tests completed!")

def test_voice_integration():
    """Test how the voice command would work"""
    print("\n🎤 Testing Voice Integration Simulation")
    print("=" * 50)
    
    # Simulate the voice command processing
    test_commands = [
        "play Shape of You",
        "play Bohemian Rhapsody", 
        "spotify play Despacito",
        "play some music",
        "volume up",
        "turn up the volume",
        "volume down", 
        "lower the volume",
        "mute spotify"
    ]
    
    for cmd in test_commands:
        print(f"Voice Command: '{cmd}'")
        
        # Extract song name (simulating the voice processing)
        song_query = cmd.replace("spotify", "").replace("play", "").replace("song", "").replace("on spotify", "").strip()
        
        if "volume up" in cmd.lower() or "turn up" in cmd.lower() or "louder" in cmd.lower():
            print("   → Would increase Spotify volume (Ctrl+Up)")
        elif "volume down" in cmd.lower() or "lower" in cmd.lower() or "quieter" in cmd.lower():
            print("   → Would decrease Spotify volume (Ctrl+Down)")
        elif "mute" in cmd.lower():
            print("   → Would toggle mute/pause")
        elif song_query:
            print(f"   → Extracted song: '{song_query}'")
            print(f"   → Would search for: '{song_query}'")
            print(f"   → Would navigate to Songs section")
            print(f"   → Would play first song result")
        else:
            print("   → Would toggle current playback")
        print()

if __name__ == "__main__":
    print("🎵 Enhanced Spotify Automation Test Suite")
    print("=" * 50)
    print("This script will test the new Spotify integration features.")
    print("Make sure Spotify is installed and you're logged in.")
    print()
    
    print("Test options:")
    print("1. Full automation test (y)")
    print("2. Volume controls only (v)")
    print("3. Voice simulation only (n)")
    
    choice = input("Choose test type (y/v/n): ").lower().strip()
    
    if choice in ['y', 'yes']:
        test_spotify_automation()
        test_volume_controls()
        test_voice_integration()
    elif choice in ['v', 'vol', 'volume']:
        test_volume_controls()
    else:
        print("Test cancelled. Running voice simulation only...")
        test_voice_integration()  # Still show the simulation
    
    print("\n🎵 Test complete! Try the voice commands now!")
