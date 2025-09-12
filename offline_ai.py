"""
Simple AI Assistant - Works without OpenAI API
"""

import os
import json
import datetime
import logging
import pyttsx3
from pathlib import Path

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class SimpleAI:
    def __init__(self):
    self.base_dir = Path("c:/Users/Nikhil/OneDrive/Desktop/chhotu")
        self.conversation_history = []
        self.setup_tts()
        logger.info("Simple AI initialized without OpenAI API")
    
    def setup_tts(self):
        """Initialize text-to-speech"""
        try:
            self.tts_engine = pyttsx3.init()
            self.tts_engine.setProperty('rate', 150)
            self.tts_engine.setProperty('volume', 0.9)
            self.tts_available = True
        except Exception as e:
            logger.warning(f"TTS not available: {e}")
            self.tts_available = False
    
    def speak(self, text):
        """Speak the text"""
        if self.tts_available:
            try:
                self.tts_engine.say(text)
                self.tts_engine.runAndWait()
            except Exception as e:
                logger.error(f"TTS error: {e}")
                print(f"[VOICE]: {text}")
        else:
            print(f"[VOICE]: {text}")
    
    def chat_without_api(self, user_input: str) -> str:
        """Simple chat responses without API"""
        user_input = user_input.lower().strip()
        
        # Simple responses based on keywords
        if any(word in user_input for word in ['hello', 'hi', 'hey']):
            return "Hello! How can I help you today?"
        
        elif any(word in user_input for word in ['how are you', 'how do you do']):
            return "I'm doing well, thank you for asking! I'm here to help you."
        
        elif any(word in user_input for word in ['what can you do', 'help', 'capabilities']):
            return "I can chat with you, speak responses aloud, and help with basic questions. I'm currently running without OpenAI API to avoid quota issues."
        
        elif any(word in user_input for word in ['time', 'what time']):
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            return f"The current time is {current_time}."
        
        elif any(word in user_input for word in ['date', 'what date']):
            current_date = datetime.datetime.now().strftime("%A, %B %d, %Y")
            return f"Today is {current_date}."
        
        elif any(word in user_input for word in ['weather']):
            return "I don't have access to weather data right now, but you can check your local weather app or website!"
        
        elif any(word in user_input for word in ['thank you', 'thanks']):
            return "You're welcome! Is there anything else I can help you with?"
        
        elif any(word in user_input for word in ['bye', 'goodbye', 'see you']):
            return "Goodbye! Have a great day!"
        
        elif any(word in user_input for word in ['name']):
            return "I'm your AI assistant! You can call me whatever you'd like."
        
        elif any(word in user_input for word in ['joke', 'funny']):
            jokes = [
                "Why don't scientists trust atoms? Because they make up everything!",
                "Why did the computer go to the doctor? Because it had a virus!",
                "What do you call a robot that takes the long way around? R2-Detour!"
            ]
            import random
            return random.choice(jokes)
        
        else:
            # Generic responses
            generic_responses = [
                "That's interesting! Tell me more about that.",
                "I understand. Can you elaborate on that?",
                "Thanks for sharing that with me. What would you like to know?",
                "I'm here to help! What specific information are you looking for?",
                "That's a good point. Is there something specific I can assist you with?"
            ]
            import random
            return random.choice(generic_responses)
    
    def run_chat(self):
        """Run simple chat interface"""
        print("Simple AI Assistant - No API Required")
        print("Type 'exit' to quit, 'speak' to toggle voice")
        print("=" * 50)
        
        voice_enabled = True
        
        while True:
            try:
                user_input = input("\nYou: ").strip()
                
                if user_input.lower() in ['exit', 'quit', 'bye']:
                    response = "Goodbye! Have a great day!"
                    print(f"AI: {response}")
                    if voice_enabled:
                        self.speak(response)
                    break
                
                if user_input.lower() == 'speak':
                    voice_enabled = not voice_enabled
                    status = "enabled" if voice_enabled else "disabled"
                    print(f"Voice {status}")
                    continue
                
                if not user_input:
                    continue
                
                # Add to conversation history
                self.conversation_history.append({
                    "timestamp": datetime.datetime.now().isoformat(),
                    "user_input": user_input,
                    "type": "user"
                })
                
                # Get response
                response = self.chat_without_api(user_input)
                print(f"AI: {response}")
                
                # Speak if enabled
                if voice_enabled:
                    self.speak(response)
                
                # Add response to history
                self.conversation_history.append({
                    "timestamp": datetime.datetime.now().isoformat(),
                    "response": response,
                    "type": "assistant"
                })
                
            except KeyboardInterrupt:
                print("\nGoodbye!")
                if voice_enabled:
                    self.speak("Goodbye!")
                break
            except Exception as e:
                print(f"Error: {e}")
                logger.error(f"Chat loop error: {e}")

if __name__ == "__main__":
    ai = SimpleAI()
    ai.run_chat()
