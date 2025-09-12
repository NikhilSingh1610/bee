#!/usr/bin/env python3
"""
Simple voice test without complex dependencies
"""
import pyttsx3
import time

def test_basic_voices():
    """Test basic system voices"""
    print("Testing Basic Voice System...")
    print("="*40)
    
    try:
        # Initialize TTS engine
        engine = pyttsx3.init()
        
        # Get available voices
        voices = engine.getProperty('voices')
        print(f"Found {len(voices)} system voices:")
        
        for i, voice in enumerate(voices):
            name = voice.name.split(' - ')[0] if ' - ' in voice.name else voice.name
            print(f"  {i+1}. {name}")
        
        # Test each voice
        test_text = "Hello! This is a test of the voice system."
        
        for i, voice in enumerate(voices[:3]):  # Test first 3 voices
            print(f"\nTesting voice {i+1}: {voice.name}")
            engine.setProperty('voice', voice.id)
            engine.setProperty('rate', 150)
            engine.setProperty('volume', 0.9)
            
            engine.say(test_text)
            engine.runAndWait()
            time.sleep(1)
        
        print("\n✅ Basic voice system working!")
        print("You can now run the main assistant with system voices.")
        
    except Exception as e:
        print(f"❌ Error testing voices: {e}")

if __name__ == "__main__":
    test_basic_voices()
