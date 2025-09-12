#!/usr/bin/env python3
"""
Demonstration of Humorous AI Assistant with ElevenLabs Voice
"""

import sys
import os
sys.path.append(os.path.dirname(__file__))

def demo_humorous_ai():
    """Demo the humorous AI assistant with ElevenLabs voice"""
    
    print("🎭 Demonstrating Your Humorous AI Assistant with ElevenLabs Voice!")
    print("=" * 60)
    
    try:
        from config import ELEVENLABS_API_KEY
        import requests
        
        # Funny demo messages from your assistant
        demo_messages = [
            "Hello there, human! I'm your AI assistant with a sense of humor and premium voice quality!",
            "I can control your PC like a digital wizard! Want me to open calculator for when math gets scary?",
            "Volume cranked up! Your neighbors might hate me, but your ears will thank me!",
            "I'm like Siri's cooler cousin who actually gets things done!",
            "Ready to make some tech magic happen - no wands required!",
            "Oops! Something went wrong in my digital brain, but hey, at least I'm honest about my failures!",
            "I'm more patient than a Windows update and more reliable than your WiFi connection!"
        ]
        
        print("🎵 Generating humorous voice samples...")
        
        # ElevenLabs API endpoint for Sarah voice (natural female voice)
        url = "https://api.elevenlabs.io/v1/text-to-speech/EXAVITQu4vr4xnSDxMaL"
        
        headers = {
            "Accept": "audio/mpeg",
            "Content-Type": "application/json",
            "xi-api-key": ELEVENLABS_API_KEY
        }
        
        for i, message in enumerate(demo_messages, 1):
            print(f"\n🗣️ Generating message {i}: {message[:50]}...")
            
            data = {
                "text": message,
                "model_id": "eleven_monolingual_v1",
                "voice_settings": {
                    "stability": 0.5,
                    "similarity_boost": 0.75,
                    "style": 0.2,
                    "use_speaker_boost": True
                }
            }
            
            try:
                response = requests.post(url, json=data, headers=headers)
                
                if response.status_code == 200:
                    filename = f"demo_message_{i}.mp3"
                    with open(filename, "wb") as f:
                        f.write(response.content)
                    print(f"✅ Saved as: {filename}")
                else:
                    print(f"❌ Failed: {response.status_code}")
                    
            except Exception as e:
                print(f"❌ Error generating message {i}: {e}")
        
        print("\n🎉 Demonstration complete!")
        print("\n🎧 Audio files generated:")
        print("   • demo_message_1.mp3 - Greeting")
        print("   • demo_message_2.mp3 - PC Control humor")
        print("   • demo_message_3.mp3 - Volume control humor")
        print("   • demo_message_4.mp3 - Comparison humor")
        print("   • demo_message_5.mp3 - Tech magic")
        print("   • demo_message_6.mp3 - Error handling humor")
        print("   • demo_message_7.mp3 - Patience humor")
        
        print("\n🎪 Play these files to hear your AI assistant's personality!")
        print("💡 Your assistant now has:")
        print("   ✅ Premium ElevenLabs voice quality")
        print("   ✅ Humorous personality and responses")
        print("   ✅ Natural conversation flow")
        print("   ✅ PC control capabilities")
        print("   ✅ Wake word activation ('Hi' or 'Hey Bee')")
        
    except Exception as e:
        print(f"❌ Demo failed: {e}")

if __name__ == "__main__":
    demo_humorous_ai()
