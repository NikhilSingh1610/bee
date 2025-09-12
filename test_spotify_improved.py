        
    
 #!/usr/bin/env python3
"""
Test Improved Spotify Functionality
"""

import sys
import os
sys.path.append(os.path.dirname(__file__))

def test_spotify_commands():
    """Test various Spotify voice commands"""
    
    print("🎵 Testing Improved Spotify Voice Commands")
    print("=" * 50)
    
    try:
        # Import the main assistant class
        from main import AdvancedAIAssistant
        
        # Create assistant instance
        assistant = AdvancedAIAssistant()
        
        # Test commands
        test_commands = [
            "play bohemian rhapsody",
            "play some music on spotify",
            "spotify play despacito",
            "play taylor swift",
            "play",
            "pause spotify",
            "spotify next song",
            "play the weeknd"
        ]
        
        print("🎤 Testing various play commands:")
        print("Note: These will attempt to control actual Spotify")
        print()
        
        for i, command in enumerate(test_commands, 1):
            print(f"Test {i}: '{command}'")
            
            try:
                # Test Spotify control directly
                result = assistant.handle_spotify_control(command)
                print(f"✅ Result: {result}")
                
            except Exception as e:
                print(f"❌ Error: {e}")
            
            print("-" * 40)
            
            # Ask user if they want to continue
            if i < len(test_commands):
                choice = input("Continue to next test? (y/n): ").lower().strip()
                if choice.startswith('n'):
                    break
        
        print("\n🎉 Spotify testing complete!")
        print("\n💡 Tips for best results:")
        print("   • Make sure Spotify is installed")
        print("   • Try commands like: 'play [song name]', 'play music', 'spotify play [artist]'")
        print("   • Use wake words: 'Hi' or 'Hey Bee' then give your command")
        
    except Exception as e:
        print(f"❌ Test failed: {e}")

if __name__ == "__main__":
    test_spotify_commands()
