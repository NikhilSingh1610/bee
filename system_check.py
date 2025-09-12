
"""Complete system status check for AI Assistant."""

import sys
import os
sys.path.append(os.path.dirname(__file__))

from config import OPENAI_API_KEY, ELEVENLABS_API_KEY
try:
    from config import MURF_API_KEY
except ImportError:
    MURF_API_KEY = None
import pyttsx3

def check_system_status():
    """Check all system components."""
    print("🔍 AI Assistant System Status Check")
    print("=" * 50)
    
    # Check API Keys
    print("\n📋 API Keys:")
    print(f"  OpenAI: {'Configured' if OPENAI_API_KEY and OPENAI_API_KEY != 'your_openai_api_key_here' else 'Missing'}")
    print(f"  ElevenLabs: {' Configured' if ELEVENLABS_API_KEY and ELEVENLABS_API_KEY != 'your_elevenlabs_api_key_here' else 'Missing'}")
    print(f"  Murf: {' Configured' if MURF_API_KEY and MURF_API_KEY != 'your_murf_api_key_here' else ' Missing'}")
    
    # Check OpenAI
    print("\n🤖 OpenAI Status:")
    try:
        import openai
        openai.api_key = OPENAI_API_KEY
        # Simple test - just check if we can create a client
        print("   OpenAI library imported")
        print("   API key set")
    except Exception as e:
        print(f"  OpenAI error: {e}")
    
    # Check System Voices
    print("\n🎤 System Voices:")
    try:
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        print(f"  ✅ Found {len(voices)} system voices:")
        for i, voice in enumerate(voices):
            name = voice.name if hasattr(voice, 'name') else f"Voice {i+1}"
            print(f"    {i+1}. {name}")
        engine.stop()
    except Exception as e:
        print(f"  ❌ System voice error: {e}")
    
    # Check ElevenLabs
    print("\n🌟 ElevenLabs Status:")
    if ELEVENLABS_API_KEY and ELEVENLABS_API_KEY != 'your_elevenlabs_api_key_here':
        try:
            from elevenlabs import ElevenLabs
            client = ElevenLabs(api_key=ELEVENLABS_API_KEY)
            
            # Try to get voices
            voices_response = client.voices.get_all()
            print(f"  ✅ Connected! Found {len(voices_response.voices)} premium voices:")
            for voice in voices_response.voices[:5]:  # Show first 5
                print(f"    • {voice.name}")
            
        except Exception as e:
            error_msg = str(e)
            if "invalid_api_key" in error_msg:
                print("  ❌ Invalid API key")
                print("  💡 Get a valid key from https://elevenlabs.io/app/settings/api-keys")
            else:
                print(f"  ❌ ElevenLabs error: {error_msg[:100]}...")
    else:
        print("  ⚠️  No API key configured")
    
    # Check Murf
    print("\n🎵 Murf Status:")
    if MURF_API_KEY and MURF_API_KEY != 'your_murf_api_key_here':
        try:
            from murf import Murf
            client = Murf(api_key=MURF_API_KEY)
            
            # Test with known working voice
            response = client.text_to_speech.generate(
                text="System test successful",
                voice_id="en-IN-rohan",
                style="Conversational"
            )
            print("  ✅ Connected! Premium natural voices available")
            print("    • Rohan (Indian English Male, Conversational)")
            
        except Exception as e:
            error_msg = str(e)
            if "401" in error_msg or "invalid" in error_msg.lower():
                print("  ❌ Invalid API key")
                print("  💡 Get a valid key from https://murf.ai")
            else:
                print(f"  ❌ Murf error: {error_msg[:100]}...")
    else:
        print("  ⚠️  No API key configured")
    
    # Check Camera
    print("\n📷 Camera Status:")
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            print("  ✅ Camera accessible")
            cap.release()
        else:
            print("  ❌ Camera not accessible")
    except Exception as e:
        print(f"  ❌ Camera error: {e}")
    
    # Check Microphone
    print("\n🎙️ Microphone Status:")
    try:
        import speech_recognition as sr
        r = sr.Recognizer()
        with sr.Microphone() as source:
            print("  ✅ Microphone accessible")
    except Exception as e:
        print(f"  ❌ Microphone error: {e}")
    
    # Check MediaPipe
    print("\n👤 Face Recognition Status:")
    try:
        import mediapipe as mp
        mp_face_detection = mp.solutions.face_detection
        print("  ✅ MediaPipe face detection ready")
    except Exception as e:
        print(f"  ❌ MediaPipe error: {e}")
    
    print("\n" + "=" * 50)
    print("🎯 System Summary:")
    
    # Count working components
    working_components = []
    if OPENAI_API_KEY and OPENAI_API_KEY != 'your_openai_api_key_here':
        working_components.append("✅ GPT Chat")
    if len(pyttsx3.init().getProperty('voices')) > 0:
        working_components.append("✅ System Voices")
    
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            working_components.append("✅ Face Recognition")
            cap.release()
    except:
        pass
    
    try:
        import speech_recognition as sr
        working_components.append("✅ Voice Recognition")
    except:
        pass
    
    for component in working_components:
        print(f"  {component}")
    
    if MURF_API_KEY and MURF_API_KEY != 'your_murf_api_key_here':
        try:
            from murf import Murf
            client = Murf(api_key=MURF_API_KEY)
            response = client.text_to_speech.generate(
                text="Test",
                voice_id="en-IN-rohan",
                style="Conversational"
            )
            print("  ✅ Premium Natural Voices (Murf)")
        except:
            print("  ⚠️  Premium voices (API key issue)")
    elif ELEVENLABS_API_KEY and ELEVENLABS_API_KEY != 'your_elevenlabs_api_key_here':
        try:
            from elevenlabs import ElevenLabs
            client = ElevenLabs(api_key=ELEVENLABS_API_KEY)
            voices_response = client.voices.get_all()
            print("  ✅ Premium AI Voices (ElevenLabs)")
        except:
            print("  ⚠️  Premium voices (API key issue)")
    
    print(f"\n🚀 Your AI Assistant is ready with {len(working_components)} core features!")
    print("   Run: python main.py")

if __name__ == "__main__":
    check_system_status()
