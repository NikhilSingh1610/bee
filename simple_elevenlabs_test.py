#!/usr/bin/env python3
"""
Simple ElevenLabs Test with Your API Key
"""

import sys
import os
sys.path.append(os.path.dirname(__file__))

def test_elevenlabs_simple():
    """Simple test of ElevenLabs with your API key"""
    
    print("🎤 Testing ElevenLabs with your API key...")
    
    try:
        # Import config
        from config import ELEVENLABS_API_KEY
        
        print(f"✅ API Key loaded: {ELEVENLABS_API_KEY[:20]}...")
        
        # Try to import and use ElevenLabs
        try:
            from elevenlabs.client import ElevenLabs
            
            # Initialize client with your API key
            client = ElevenLabs(api_key=ELEVENLABS_API_KEY)
            
            # Test message
            test_message = "Hello! I'm your humorous AI assistant with premium ElevenLabs voice!"
            
            print(f"🗣️ Generating speech: {test_message}")
            
            # Generate audio
            audio = client.generate(
                text=test_message,
                voice="Rachel",  # Using Rachel voice
                model="eleven_multilingual_v2"
            )
            
            # Save audio
            filename = "elevenlabs_test.mp3"
            with open(filename, "wb") as f:
                for chunk in audio:
                    if chunk:
                        f.write(chunk)
            
            print(f"✅ Success! Audio saved as: {filename}")
            print("🎧 Play the file to hear your AI assistant!")
            
        except ImportError:
            print("❌ Could not import ElevenLabs client")
            print("💡 Trying alternative import method...")
            
            # Try alternative method
            import elevenlabs
            
            # Generate with simpler method
            audio = elevenlabs.generate(
                text="Hello! Testing ElevenLabs voice!",
                voice="Rachel",
                api_key=ELEVENLABS_API_KEY
            )
            
            with open("elevenlabs_simple_test.mp3", "wb") as f:
                f.write(audio)
            
            print("✅ Alternative method worked! Check elevenlabs_simple_test.mp3")
            
    except Exception as e:
        print(f"❌ Error: {e}")
        print("🔧 Let me try a different approach...")
        
        # Try the direct approach
        try:
            import requests
            
            url = "https://api.elevenlabs.io/v1/text-to-speech/EXAVITQu4vr4xnSDxMaL"  # Sarah voice
            
            headers = {
                "Accept": "audio/mpeg",
                "Content-Type": "application/json",
                "xi-api-key": ELEVENLABS_API_KEY
            }
            
            data = {
                "text": "Hello! This is a direct API test of ElevenLabs with your humorous AI assistant!",
                "model_id": "eleven_monolingual_v1",
                "voice_settings": {
                    "stability": 0.5,
                    "similarity_boost": 0.5
                }
            }
            
            response = requests.post(url, json=data, headers=headers)
            
            if response.status_code == 200:
                with open("elevenlabs_direct_test.mp3", "wb") as f:
                    f.write(response.content)
                print("✅ Direct API method worked! Check elevenlabs_direct_test.mp3")
            else:
                print(f"❌ Direct API failed: {response.status_code} - {response.text}")
                
        except Exception as e2:
            print(f"❌ Direct method also failed: {e2}")

if __name__ == "__main__":
    test_elevenlabs_simple()
