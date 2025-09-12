#!/usr/bin/env python3
"""Test ElevenLabs integration."""

import sys
import os
sys.path.append(os.path.dirname(__file__))

from config import ELEVENLABS_API_KEY

try:
    # Test new ElevenLabs client
    from elevenlabs import ElevenLabs
    
    print("Testing ElevenLabs integration...")
    
    if not ELEVENLABS_API_KEY:
        print("Error: No ElevenLabs API key found in config.py")
        sys.exit(1)
    
    # Initialize client
    client = ElevenLabs(api_key=ELEVENLABS_API_KEY)
    
    # Get voices
    print("Fetching voices...")
    voices_response = client.voices.get_all()
    
    print(f"Found {len(voices_response.voices)} voices:")
    for i, voice in enumerate(voices_response.voices[:5]):  # Show first 5
        print(f"{i+1}. {voice.name} - {voice.voice_id}")
    
    # Test text-to-speech with first voice
    if voices_response.voices:
        first_voice = voices_response.voices[0]
        print(f"\nTesting speech with voice: {first_voice.name}")
        
        audio_response = client.text_to_speech.convert(
            voice_id=first_voice.voice_id,
            text="Hello! This is a test of ElevenLabs voice synthesis.",
            model_id="eleven_monolingual_v1"
        )
        
        # Save audio to file
        output_file = "test_elevenlabs_output.mp3"
        with open(output_file, "wb") as f:
            for chunk in audio_response:
                f.write(chunk)
        
        print(f"Audio saved to: {output_file}")
        print("ElevenLabs integration successful!")
    
except Exception as e:
    print(f"ElevenLabs error: {e}")
    import traceback
    traceback.print_exc()
