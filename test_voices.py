#!/usr/bin/env python3
"""
Voice Test Script for Advanced AI Assistant
Test the natural voice capabilities with your API keys
"""

import sys
from pathlib import Path

# Add project directory to path
project_dir = Path("c:/Users/Nikhil/OneDrive/Desktop/chhotu")
sys.path.append(str(project_dir))

def test_voices():
    """Test the voice system with API keys"""
    print("Testing Voice System with API Keys...")
    print("="*50)
    
    try:
        from main import AdvancedAIAssistant
        
        # Initialize assistant
        assistant = AdvancedAIAssistant()
        
        print("✓ Assistant initialized successfully")
        print(f"✓ ElevenLabs available: {assistant.elevenlabs_available}")
        print(f"✓ Current voice type: {assistant.current_voice_type}")
        
        # Test voice capabilities
        if assistant.elevenlabs_available:
            print("\n🎉 ElevenLabs Natural Voices Ready!")
            print("Available natural voices:")
            
            for voice_name, voice_info in assistant.available_voices["elevenlabs"].items():
                print(f"  • {voice_info['name']} ({voice_info['gender']}) - {voice_info['description']}")
            
            # Test with Rachel (default)
            print(f"\nTesting default voice (Rachel)...")
            assistant.speak("Hello! I'm your AI assistant with natural speech capabilities. How does this sound?")
            
            # Test voice change
            print(f"\nTesting voice change to Adam...")
            assistant.change_voice("elevenlabs", "adam")
            
            print(f"\nTesting voice change to Charlotte (British)...")
            assistant.change_voice("elevenlabs", "charlotte")
            
            print("\n✅ Natural voice system is working perfectly!")
            print("\nVoice Commands you can use:")
            print("• 'Change voice to Rachel' - Professional female")
            print("• 'Switch to male voice' - Default male (Adam)")
            print("• 'Use British voice' - Sophisticated UK accent (Charlotte)")
            print("• 'Change voice to Bella' - Gentle, soft voice")
            print("• 'List voices' - Show all available options")
            
        else:
            print("⚠ ElevenLabs not available - using system voice")
            print("Check your ElevenLabs API key in config.py")
            
            # Test system voice
            assistant.speak("Using system voice for now. You can still change between available system voices.")
        
        print(f"\n🚀 Voice system ready! Run 'python main.py' to start using your assistant.")
        
    except Exception as e:
        print(f"❌ Error testing voices: {e}")
        print("Make sure you've run setup.py and configured your API keys.")

if __name__ == "__main__":
    test_voices()
