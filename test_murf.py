#!/usr/bin/env python3
"""Test Murf API integration."""

import sys
import os

try:
    from murf import Murf
    
    print("Testing Murf API integration...")
    
    # Your API key
    api_key = "ap2_bff1e478-262b-458e-a52a-4239400f406d"
    
    # Initialize client
    client = Murf(api_key=api_key)
    
    print("✅ Murf client initialized")
    
    # Test text-to-speech generation
    test_text = "Hello! This is a test of Murf natural voice synthesis. Your AI assistant is working perfectly!"
    
    print(f"Generating speech for: {test_text}")
    
    response = client.text_to_speech.generate(
        text=test_text,
        voice_id="en-IN-rohan",  # Indian English voice
        style="Conversational"
    )
    
    print(f"✅ Speech generated successfully!")
    print(f"Audio file: {response.audio_file}")
    
    # Save audio file
    if hasattr(response, 'audio_file') and response.audio_file:
        output_file = "murf_test_output.mp3"
        
        # If audio_file is a URL, download it
        if response.audio_file.startswith('http'):
            import httpx
            audio_response = httpx.get(response.audio_file)
            with open(output_file, 'wb') as f:
                f.write(audio_response.content)
            print(f"Audio downloaded and saved as: {output_file}")
        else:
            print(f"Audio file available at: {response.audio_file}")
    
    print("🎉 Murf integration successful!")
    
except Exception as e:
    print(f"❌ Murf error: {e}")
    import traceback
    traceback.print_exc()
