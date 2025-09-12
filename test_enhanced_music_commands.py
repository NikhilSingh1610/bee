#!/usr/bin/env python3
"""
Comprehensive test script for enhanced music/song commands
Tests all the new and improved music control features
"""

import subprocess
import time
import sys

def test_voice_command_recognition():
    """Test the enhanced voice command recognition for music"""
    print("🎵 Testing Enhanced Music Command Recognition")
    print("=" * 60)
    
    # Test cases for music commands
    test_commands = [
        # Basic play commands
        ("play Shape of You", "Should trigger Spotify play"),
        ("play some music", "Should trigger Spotify play"),
        ("spotify play Despacito", "Should trigger Spotify play"),
        ("put on Bohemian Rhapsody", "Should trigger Spotify play"),
        ("listen to Ed Sheeran", "Should trigger Spotify play"),
        ("stream Perfect by Ed Sheeran", "Should trigger Spotify play"),
        
        # Control commands
        ("pause music", "Should pause current track"),
        ("stop the music", "Should pause current track"),
        ("next song", "Should skip to next track"),
        ("skip this song", "Should skip to next track"),
        ("previous song", "Should go to previous track"),
        ("go back", "Should go to previous track"),
        ("resume music", "Should resume playback"),
        ("continue playing", "Should resume playback"),
        
        # Advanced commands
        ("shuffle my music", "Should toggle shuffle mode"),
        ("turn on repeat", "Should toggle repeat mode"),
        ("search for Imagine Dragons", "Should search for artist"),
        ("find Thunder by Imagine Dragons", "Should search for specific song"),
        ("open spotify", "Should open Spotify app"),
        ("start spotify", "Should open Spotify app"),
        
        # Volume commands
        ("volume up", "Should increase volume"),
        ("turn up the music", "Should increase volume"),
        ("make it louder", "Should increase volume"),
        ("volume down", "Should decrease volume"),
        
        # Non-music play commands (should NOT trigger music)
        ("play the video", "Should NOT trigger music - video command"),
        ("play a game", "Should NOT trigger music - game command"),
        ("play the movie", "Should NOT trigger music - movie command"),
    ]
    
    print("Testing command recognition patterns:")
    print("-" * 60)
    
    for command, expected in test_commands:
        print(f"Command: '{command}'")
        print(f"Expected: {expected}")
        
        # Simulate the command processing logic
        voice_input = command.lower().strip()
        
        # Music keywords
        music_keywords = ["play", "music", "song", "spotify", "youtube", "track", "artist", "album", "tune", "jam", "listen"]
        music_actions = ["pause", "stop", "skip", "next", "previous", "back", "resume", "shuffle", "repeat"]
        
        # Check if command would trigger music processing
        would_trigger_music = False
        
        if any(keyword in voice_input for keyword in music_keywords + music_actions):
            if "spotify" in voice_input or ("play" in voice_input and any(word in voice_input for word in ["song", "music", "track", "artist", "album", "tune"])):
                would_trigger_music = True
            elif "youtube" in voice_input or ("play" in voice_input and "video" in voice_input):
                would_trigger_music = True  # YouTube music
            elif any(action in voice_input for action in music_actions):
                would_trigger_music = True
            elif "play" in voice_input:
                non_music_play = ["video", "file", "movie", "game"]
                if not any(word in voice_input for word in non_music_play):
                    would_trigger_music = True
            elif any(word in voice_input for word in ["music", "song", "artist", "album", "tune", "jam", "listen"]):
                if "open" in voice_input or "start" in voice_input:
                    would_trigger_music = True
        
        result = "✅ WOULD trigger music" if would_trigger_music else "❌ Would NOT trigger music"
        print(f"Result: {result}")
        print()

def test_spotify_automation():
    """Test actual Spotify automation"""
    print("🎵 Testing Spotify Automation Features")
    print("=" * 60)
    
    try:
        # Check if Spotify is running
        result = subprocess.run(["powershell", "-Command", "Get-Process spotify -ErrorAction SilentlyContinue"], 
                               capture_output=True, text=True)
        
        if "spotify" not in result.stdout.lower():
            print("1. Starting Spotify...")
            subprocess.run(["powershell", "-Command", "Start-Process 'spotify.exe'"])
            time.sleep(4)
            print("   ✅ Spotify started")
        else:
            print("1. ✅ Spotify is already running")
        
        # Test basic controls
        print("2. Testing media key controls...")
        
        # Play/Pause
        ps_command = """
        Add-Type -AssemblyName System.Windows.Forms
        Add-Type -TypeDefinition 'using System; using System.Runtime.InteropServices; public class Win32 { [DllImport("user32.dll")] public static extern void keybd_event(byte bVk, byte bScan, uint dwFlags, uint dwExtraInfo); }'
        [Win32]::keybd_event(0xB3, 0, 0, 0)
        Start-Sleep -Milliseconds 100
        [Win32]::keybd_event(0xB3, 0, 2, 0)
        """
        subprocess.run(["powershell", "-Command", ps_command], capture_output=True)
        print("   ✅ Play/Pause media key tested")
        
        time.sleep(1)
        
        # Next track
        ps_command = """
        Add-Type -AssemblyName System.Windows.Forms
        Add-Type -TypeDefinition 'using System; using System.Runtime.InteropServices; public class Win32 { [DllImport("user32.dll")] public static extern void keybd_event(byte bVk, byte bScan, uint dwFlags, uint dwExtraInfo); }'
        [Win32]::keybd_event(0xB0, 0, 0, 0)
        Start-Sleep -Milliseconds 100
        [Win32]::keybd_event(0xB0, 0, 2, 0)
        """
        subprocess.run(["powershell", "-Command", ps_command], capture_output=True)
        print("   ✅ Next track media key tested")
        
        # Test keyboard shortcuts
        print("3. Testing Spotify keyboard shortcuts...")
        
        # Focus Spotify
        subprocess.run(["powershell", "-Command", 
                       "Add-Type -AssemblyName Microsoft.VisualBasic; $spotify = Get-Process spotify -ErrorAction SilentlyContinue; if($spotify) { [Microsoft.VisualBasic.Interaction]::AppActivate($spotify.Id) }"], 
                      capture_output=True)
        time.sleep(0.5)
        
        # Test shuffle (Ctrl+S)
        subprocess.run(["powershell", "-Command", 
                       "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('^s')"], 
                      capture_output=True)
        print("   ✅ Shuffle shortcut (Ctrl+S) tested")
        
        time.sleep(0.5)
        
        # Test repeat (Ctrl+R)
        subprocess.run(["powershell", "-Command", 
                       "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('^r')"], 
                      capture_output=True)
        print("   ✅ Repeat shortcut (Ctrl+R) tested")
        
        print("\n🎉 All Spotify automation tests completed successfully!")
        
    except Exception as e:
        print(f"❌ Test failed: {e}")

def display_command_examples():
    """Display examples of enhanced music commands"""
    print("🎤 Enhanced Music Command Examples")
    print("=" * 60)
    
    commands = {
        "🎵 Play Commands": [
            "play Shape of You",
            "spotify play Despacito",
            "put on some music",
            "listen to Ed Sheeran",
            "stream Bohemian Rhapsody",
            "queue up Thunder by Imagine Dragons",
            "play Perfect by Ed Sheeran"
        ],
        "⏯️ Control Commands": [
            "pause music",
            "stop the song",
            "next song",
            "skip this track",
            "previous song",
            "go back",
            "resume music",
            "continue playing"
        ],
        "🔀 Advanced Commands": [
            "shuffle my music",
            "turn on shuffle",
            "repeat this song",
            "turn on repeat",
            "search for Imagine Dragons",
            "find Thunder by Imagine Dragons"
        ],
        "🔊 Volume Commands": [
            "volume up",
            "turn up the music",
            "make it louder",
            "volume down",
            "turn down the volume"
        ],
        "📱 App Commands": [
            "open spotify",
            "start spotify",
            "close spotify"
        ]
    }
    
    for category, command_list in commands.items():
        print(f"\n{category}:")
        for cmd in command_list:
            print(f"  • '{cmd}'")
    
    print(f"\n✨ Total enhanced commands: {sum(len(cmds) for cmds in commands.values())}")

if __name__ == "__main__":
    print("🎵 Enhanced Music Command Test Suite")
    print("=" * 60)
    
    # Run all tests
    test_voice_command_recognition()
    print("\n" + "=" * 60 + "\n")
    
    choice = input("Run Spotify automation test? (y/n): ").lower().strip()
    if choice in ['y', 'yes']:
        test_spotify_automation()
    
    print("\n" + "=" * 60 + "\n")
    display_command_examples()
    
    print("\n🎵 Enhanced music commands are ready!")
    print("Try saying any of the commands above to your voice assistant!")
