#!/usr/bin/env python3
"""Complete AI Assistant with Enhanced Voice System."""

import sys
import os
sys.path.append(os.path.dirname(__file__))

import pyttsx3
import threading
import time
from config import OPENAI_API_KEY, ELEVENLABS_API_KEY

class SimpleVoiceAssistant:
    def __init__(self):
        self.setup_voice_system()
        
    def setup_voice_system(self):
        """Setup voice system with system voices and optional ElevenLabs."""
        print("🎤 Initializing voice system...")
        
        # Setup system voices
        try:
            self.tts_engine = pyttsx3.init()
            voices = self.tts_engine.getProperty('voices')
            self.system_voices = {}
            
            if voices:
                for i, voice in enumerate(voices):
                    name = voice.name if hasattr(voice, 'name') else f"Voice {i+1}"
                    self.system_voices[name] = voice.id
                
                # Set better defaults for natural speech
                self.tts_engine.setProperty('rate', 160)  # Slower, more natural
                self.tts_engine.setProperty('volume', 0.9)
                
                # Use first available voice
                first_voice = list(self.system_voices.values())[0]
                self.tts_engine.setProperty('voice', first_voice)
                self.current_voice = list(self.system_voices.keys())[0]
                
                print(f"✓ System voices loaded: {len(self.system_voices)} available")
                print(f"  Current voice: {self.current_voice}")
            
        except Exception as e:
            print(f"❌ System voice error: {e}")
            self.tts_engine = None
        
        # Setup ElevenLabs (optional)
        self.elevenlabs_available = False
        self.elevenlabs_voices = {}
        
        if ELEVENLABS_API_KEY and ELEVENLABS_API_KEY.strip():
            try:
                from elevenlabs import ElevenLabs
                self.elevenlabs_client = ElevenLabs(api_key=ELEVENLABS_API_KEY)
                
                # Test API key
                voices_response = self.elevenlabs_client.voices.get_all()
                self.elevenlabs_voices = {voice.name: voice.voice_id for voice in voices_response.voices}
                self.elevenlabs_available = True
                
                print(f"✓ ElevenLabs connected: {len(self.elevenlabs_voices)} premium voices")
                print("  Say 'use premium voice' to switch to AI voices")
                
            except Exception as e:
                print(f"⚠️  ElevenLabs not available: {str(e)[:100]}...")
                print("  Using system voices only")
        else:
            print("ℹ️  No ElevenLabs API key - using system voices only")
    
    def speak(self, text: str):
        """Speak text using current voice system."""
        if not text:
            return
            
        print(f"🔊 Speaking: {text}")
        
        if self.elevenlabs_available and hasattr(self, 'use_elevenlabs') and self.use_elevenlabs:
            self._speak_elevenlabs(text)
        else:
            self._speak_system(text)
    
    def _speak_system(self, text: str):
        """Speak using system voice."""
        try:
            if self.tts_engine:
                self.tts_engine.say(text)
                self.tts_engine.runAndWait()
        except Exception as e:
            print(f"Speech error: {e}")
    
    def _speak_elevenlabs(self, text: str):
        """Speak using ElevenLabs voice."""
        try:
            if hasattr(self, 'current_elevenlabs_voice'):
                voice_id = self.current_elevenlabs_voice
            else:
                voice_id = list(self.elevenlabs_voices.values())[0]  # First voice
            
            # Generate audio
            audio_response = self.elevenlabs_client.text_to_speech.convert(
                voice_id=voice_id,
                text=text,
                model_id="eleven_monolingual_v1"
            )
            
            # Save and play
            audio_file = "temp_speech.mp3"
            with open(audio_file, "wb") as f:
                for chunk in audio_response:
                    f.write(chunk)
            
            # Play audio (you'd need pygame or similar)
            print(f"💾 ElevenLabs audio saved to {audio_file}")
            
        except Exception as e:
            print(f"ElevenLabs speech error: {e}")
            self._speak_system(text)  # Fallback to system voice
    
    def change_voice_command(self, voice_name: str):
        """Change voice based on user command."""
        voice_name_lower = voice_name.lower()
        
        # Check for premium voice activation
        if 'premium' in voice_name_lower or 'ai' in voice_name_lower or 'eleven' in voice_name_lower:
            if self.elevenlabs_available:
                self.use_elevenlabs = True
                if self.elevenlabs_voices:
                    # Use Rachel as default premium voice
                    self.current_elevenlabs_voice = self.elevenlabs_voices.get('Rachel', list(self.elevenlabs_voices.values())[0])
                self.speak("Switched to premium AI voice")
                return True
            else:
                self.speak("Premium voices not available. Please check your ElevenLabs API key.")
                return False
        
        # Check system voices
        for voice_name_sys, voice_id in self.system_voices.items():
            if voice_name_lower in voice_name_sys.lower():
                self.use_elevenlabs = False
                self.tts_engine.setProperty('voice', voice_id)
                self.current_voice = voice_name_sys
                self.speak(f"Voice changed to {voice_name_sys}")
                return True
        
        self.speak("Voice not found. Available voices: " + ", ".join(self.system_voices.keys()))
        return False
    
    def list_voices(self):
        """List all available voices."""
        print("\n🎵 Available Voices:")
        
        print("System voices:")
        for i, name in enumerate(self.system_voices.keys(), 1):
            marker = "→" if name == getattr(self, 'current_voice', '') else " "
            print(f"  {marker} {i}. {name}")
        
        if self.elevenlabs_available:
            print("\nPremium AI voices (ElevenLabs):")
            for i, name in enumerate(self.elevenlabs_voices.keys(), 1):
                print(f"    {i}. {name}")
            print("  Say 'use premium voice' to activate")
        
        print()
    
    def demo(self):
        """Run a voice demo."""
        print("\n🎙️  Voice Assistant Demo")
        print("=" * 40)
        
        # Test current voice
        self.speak("Hello! I am your AI assistant. Let me demonstrate the available voices.")
        time.sleep(1)
        
        # List voices
        self.list_voices()
        
        # Test voice changes
        print("\nTesting voice changes...")
        
        # Try different system voices
        for voice_name in list(self.system_voices.keys())[:2]:  # Test first 2
            print(f"\nTesting: {voice_name}")
            self.change_voice_command(voice_name)
            time.sleep(1)
        
        # Test premium voice if available
        if self.elevenlabs_available:
            print("\nTesting premium voice...")
            if self.change_voice_command("premium"):
                time.sleep(1)
        
        self.speak("Voice demonstration complete!")

if __name__ == "__main__":
    assistant = SimpleVoiceAssistant()
    
    if len(sys.argv) > 1 and sys.argv[1] == "demo":
        assistant.demo()
    else:
        print("\n🎤 Voice Assistant Ready!")
        print("Commands:")
        print("  python main_simple.py demo  - Run voice demo")
        print("  assistant.speak('text')     - Test speech")
        print("  assistant.list_voices()     - List voices")
        print("  assistant.change_voice_command('voice_name') - Change voice")
        print("\nType 'exit' to quit\n")
        
        while True:
            try:
                user_input = input("Enter text to speak (or 'list', 'demo', 'exit'): ").strip()
                
                if user_input.lower() in ['exit', 'quit']:
                    break
                elif user_input.lower() == 'list':
                    assistant.list_voices()
                elif user_input.lower() == 'demo':
                    assistant.demo()
                elif user_input.startswith('voice '):
                    voice_name = user_input[6:]
                    assistant.change_voice_command(voice_name)
                elif user_input:
                    assistant.speak(user_input)
                    
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except Exception as e:
                print(f"Error: {e}")
