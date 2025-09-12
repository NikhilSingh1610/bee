#!/usr/bin/env python3
"""Enhanced AI Assistant with Murf Integration."""

import sys
import os
sys.path.append(os.path.dirname(__file__))

import pyttsx3
import threading
import time
import tempfile
import pygame
from config import OPENAI_API_KEY, MURF_API_KEY

class EnhancedVoiceAssistant:
    def __init__(self):
        self.setup_voice_system()
        
    def setup_voice_system(self):
        """Setup voice system with system voices and Murf."""
        print("🎤 Initializing Enhanced Voice System...")
        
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
                
                print(f"✅ System voices loaded: {len(self.system_voices)} available")
                print(f"  Current voice: {self.current_voice}")
            
        except Exception as e:
            print(f"❌ System voice error: {e}")
            self.tts_engine = None
        
        # Setup Murf (premium natural voices)
        self.murf_available = False
        self.murf_voices = {}
        
        if MURF_API_KEY and MURF_API_KEY.strip():
            try:
                from murf import Murf
                self.murf_client = Murf(api_key=MURF_API_KEY)
                
                # Define available Murf voices
                self.murf_voices = {
                    "rohan": {
                        "id": "en-IN-rohan",
                        "name": "Rohan",
                        "language": "English (India)",
                        "gender": "Male",
                        "style": "Conversational"
                    },
                    "aditi": {
                        "id": "en-IN-aditi", 
                        "name": "Aditi",
                        "language": "English (India)",
                        "gender": "Female", 
                        "style": "Conversational"
                    },
                    "james": {
                        "id": "en-US-james",
                        "name": "James",
                        "language": "English (US)",
                        "gender": "Male",
                        "style": "Professional"
                    },
                    "sophia": {
                        "id": "en-US-sophia",
                        "name": "Sophia", 
                        "language": "English (US)",
                        "gender": "Female",
                        "style": "Friendly"
                    }
                }
                
                self.murf_available = True
                self.current_voice_type = "murf"  # Start with premium voices
                self.current_murf_voice = "rohan"  # Default voice
                
                print(f"✅ Murf connected: {len(self.murf_voices)} premium voices")
                print("  Premium natural AI voices ready!")
                
            except Exception as e:
                print(f"⚠️  Murf not available: {str(e)[:100]}...")
                print("  Using system voices only")
                self.current_voice_type = "system"
        else:
            print("ℹ️  No Murf API key - using system voices only")
            self.current_voice_type = "system"
        
        # Initialize pygame for audio playback
        try:
            pygame.mixer.init()
            print("✅ Audio playback system ready")
        except Exception as e:
            print(f"⚠️  Audio playback warning: {e}")
    
    def speak(self, text: str):
        """Speak text using current voice system."""
        if not text:
            return
            
        print(f"🔊 Speaking: {text}")
        
        if self.current_voice_type == "murf" and self.murf_available:
            self._speak_murf(text)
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
    
    def _speak_murf(self, text: str):
        """Speak using Murf voice."""
        try:
            voice_info = self.murf_voices[self.current_murf_voice]
            
            print(f"  Using Murf voice: {voice_info['name']} ({voice_info['language']})")
            
            # Generate audio
            response = self.murf_client.text_to_speech.generate(
                text=text,
                voice_id=voice_info["id"],
                style=voice_info["style"]
            )
            
            if response.audio_file:
                self._play_murf_audio(response.audio_file)
            
        except Exception as e:
            print(f"Murf speech error: {e}")
            print("  Falling back to system voice...")
            self._speak_system(text)  # Fallback to system voice
    
    def _play_murf_audio(self, audio_url: str):
        """Download and play Murf audio."""
        try:
            import httpx
            
            # Download audio
            audio_response = httpx.get(audio_url)
            
            # Save to temporary file
            with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as temp_file:
                temp_file.write(audio_response.content)
                temp_file_path = temp_file.name
            
            # Play audio
            pygame.mixer.music.load(temp_file_path)
            pygame.mixer.music.play()
            
            # Wait for playback to finish
            while pygame.mixer.music.get_busy():
                pygame.time.wait(100)
            
            # Clean up
            try:
                os.unlink(temp_file_path)
            except:
                pass
                
        except Exception as e:
            print(f"Audio playback error: {e}")
    
    def change_voice_command(self, voice_input: str):
        """Change voice based on user command."""
        voice_input = voice_input.lower()
        
        # Check for Murf voices
        if self.murf_available:
            murf_voice_keywords = {
                "rohan": "rohan",
                "aditi": "aditi", 
                "james": "james",
                "sophia": "sophia",
                "indian": "rohan",
                "american": "james",
                "premium": "rohan",
                "natural": "rohan",
                "male": "rohan",
                "female": "aditi"
            }
            
            for keyword, voice_key in murf_voice_keywords.items():
                if keyword in voice_input:
                    if voice_key in self.murf_voices:
                        self.current_voice_type = "murf"
                        self.current_murf_voice = voice_key
                        voice_info = self.murf_voices[voice_key]
                        self.speak(f"Voice changed to {voice_info['name']}, {voice_info['language']} {voice_info['gender']} voice")
                        return True
        
        # Check for system voice
        if "system" in voice_input or "windows" in voice_input or "basic" in voice_input:
            self.current_voice_type = "system"
            self.speak("Switched to system voice")
            return True
        
        # Check system voices by name
        for voice_name, voice_id in self.system_voices.items():
            if any(word in voice_name.lower() for word in voice_input.split()):
                self.current_voice_type = "system"
                self.tts_engine.setProperty('voice', voice_id)
                self.current_voice = voice_name
                self.speak(f"Voice changed to {voice_name}")
                return True
        
        # If no specific voice found, provide help
        self.speak("I can change to voices like Rohan, Aditi, James, Sophia for premium natural speech, or system voice. What would you prefer?")
        return False
    
    def list_voices(self):
        """List all available voices."""
        print("\n🎵 Available Voices:")
        
        if self.murf_available:
            print("Premium Natural AI voices (Murf):")
            for voice_key, voice_info in self.murf_voices.items():
                marker = "→" if (self.current_voice_type == "murf" and voice_key == self.current_murf_voice) else " "
                print(f"  {marker} {voice_info['name']} ({voice_info['language']}, {voice_info['gender']}) - {voice_info['style']}")
        
        print("\nSystem voices:")
        for i, name in enumerate(self.system_voices.keys(), 1):
            marker = "→" if (self.current_voice_type == "system" and name == getattr(self, 'current_voice', '')) else " "
            print(f"  {marker} {i}. {name}")
        
        print()
    
    def demo(self):
        """Run a comprehensive voice demo."""
        print("\n🎙️  Enhanced Voice Assistant Demo")
        print("=" * 50)
        
        # Test current voice
        self.speak("Hello! I am your enhanced AI assistant with premium natural voices.")
        time.sleep(1)
        
        # List voices
        self.list_voices()
        
        # Test voice changes
        print("\nTesting voice changes...")
        
        if self.murf_available:
            # Test Murf voices
            for voice_key, voice_info in self.murf_voices.items():
                print(f"\nTesting: {voice_info['name']} ({voice_info['language']})")
                self.current_voice_type = "murf"
                self.current_murf_voice = voice_key
                self.speak(f"Hello, this is {voice_info['name']}, your {voice_info['language']} {voice_info['gender']} assistant.")
                time.sleep(2)
        
        # Test system voices
        print("\nTesting system voices...")
        self.current_voice_type = "system"
        for voice_name in list(self.system_voices.keys())[:2]:  # Test first 2
            print(f"\nTesting: {voice_name}")
            voice_id = self.system_voices[voice_name]
            self.tts_engine.setProperty('voice', voice_id)
            self.speak(f"This is {voice_name}, your system voice assistant.")
            time.sleep(1)
        
        self.speak("Voice demonstration complete! All voice systems are working perfectly.")

if __name__ == "__main__":
    assistant = EnhancedVoiceAssistant()
    
    if len(sys.argv) > 1 and sys.argv[1] == "demo":
        assistant.demo()
    else:
        print("\n🎤 Enhanced Voice Assistant Ready!")
        print("Commands:")
        print("  python enhanced_voice.py demo  - Run voice demo")
        print("  assistant.speak('text')        - Test speech")
        print("  assistant.list_voices()        - List voices")
        print("  assistant.change_voice_command('voice_name') - Change voice")
        print("\nVoice Commands:")
        print("  'change voice to rohan'   - Indian male voice")
        print("  'change voice to sophia'  - American female voice")
        print("  'use system voice'        - Windows voices")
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
