#!/usr/bin/env python3
"""
Quick ElevenLabs Voice Test with Humor
"""

import sys
import os
sys.path.append(os.path.dirname(__file__))

from config import ELEVENLABS_API_KEY

def test_funny_voice():
    """Test ElevenLabs with funny messages"""
    
    print("🎭 Testing ElevenLabs AI Voice with Humor!")
    
    if not ELEVENLABS_API_KEY:
        print("❌ No ElevenLabs API key found!")
        return
    
    try:
        # Try the simpler import method
        from elevenlabs import generate, set_api_key
        
        # Set the API key
        set_api_key(ELEVENLABS_API_KEY)
        
        # Funny test messages
        funny_messages = [
            "Hello there, human! I'm your AI assistant with a sense of humor and a premium voice!",
            "I can control your PC like a digital wizard! Want me to open calculator for when math gets scary?",
            "Volume cranked up! Your neighbors might hate me, but your ears will thank me!",
            "I'm like Siri's cooler cousin who actually gets things done!",
            "Ready to make some tech magic happen - no wands required!"
        ]
        
        print("🎵 Choose a funny message to hear:")
        for i, msg in enumerate(funny_messages, 1):
            print(f"{i}. {msg}")
        
        choice = input("\nEnter number (1-5) or press Enter for all: ").strip()
        
        if choice.isdigit() and 1 <= int(choice) <= 5:
            message = funny_messages[int(choice) - 1]
            print(f"\n🗣️ Speaking: {message}")
            
            # Generate audio
            audio = generate(
                text=message,
                voice="Aria",
                model="eleven_monolingual_v1"
            )
            
            filename = "funny_test_output.mp3"
            with open(filename, "wb") as f:
                f.write(audio)
            
            print(f"✅ Audio saved as: {filename}")
            print("🎧 Play the file to hear your AI assistant's premium voice!")
            
        else:
            print("\n🎪 Playing all funny messages...")
            for i, message in enumerate(funny_messages, 1):
                print(f"\n🗣️ Message {i}: {message}")
                
                audio = generate(
                    text=message,
                    voice="Aria",
                    model="eleven_monolingual_v1"
                )
                
                filename = f"funny_message_{i}.mp3"
                with open(filename, "wb") as f:
                    f.write(audio)
                
                print(f"✅ Saved as: {filename}")
            
            print("\n🎉 All messages generated! Play the MP3 files to hear them!")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("💡 Trying alternative method...")
        
        try:
            # Try alternative import
            import elevenlabs
            elevenlabs.set_api_key(ELEVENLABS_API_KEY)
            
            message = "Hello! This is a test of ElevenLabs voice with your humorous AI assistant!"
            audio = elevenlabs.generate(text=message, voice="Aria")
            
            with open("simple_test.mp3", "wb") as f:
                f.write(audio)
            
            print("✅ Alternative method worked! Check simple_test.mp3")
            
        except Exception as e2:
            print(f"❌ Alternative also failed: {e2}")

if __name__ == "__main__":
    test_funny_voice()
