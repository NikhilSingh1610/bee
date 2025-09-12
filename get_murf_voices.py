#!/usr/bin/env python3
"""Get available Murf voices."""

import sys
import os

try:
    from murf import Murf
    
    print("Fetching available Murf voices...")
    
    # Your API key
    api_key = "ap2_bff1e478-262b-458e-a52a-4239400f406d"
    
    # Initialize client
    client = Murf(api_key=api_key)
    
    # Get available voices
    try:
        voices_response = client.speech.get_voices()
        print(f"✅ Found {len(voices_response)} voices:")
        
        for voice in voices_response[:10]:  # Show first 10
            print(f"  • {voice.voice_id} - {voice.name} ({voice.language}, {voice.gender})")
            if hasattr(voice, 'styles'):
                print(f"    Styles: {', '.join(voice.styles)}")
    except Exception as api_error:
        print(f"Error getting voices: {api_error}")
        
        # Try manual test with known working voice
        print("\nTesting with known working voice (en-IN-rohan)...")
        response = client.text_to_speech.generate(
            text="This is a test with Rohan voice",
            voice_id="en-IN-rohan",
            style="Conversational"
        )
        print(f"✅ Rohan voice works: {response.audio_file}")
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
