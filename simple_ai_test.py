"""
Simple AI Test - Basic chat functionality without authentication
"""

import os
import json
import datetime
import logging
from pathlib import Path

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class SimpleAI:
    def __init__(self):
    self.base_dir = Path("c:/Users/Nikhil/OneDrive/Desktop/chhotu")
        self.conversation_history = []
        self.setup_api_keys()
        logger.info("Simple AI initialized")
    
    def setup_api_keys(self):
        """Setup API keys from environment or config"""
        try:
            # Try to load from config file first
            config_file = self.base_dir / "config.py"
            if config_file.exists():
                import importlib.util
                spec = importlib.util.spec_from_file_location("config", config_file)
                config = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(config)
                
                if hasattr(config, 'OPENAI_API_KEY') and config.OPENAI_API_KEY != "your_openai_api_key_here":
                    os.environ['OPENAI_API_KEY'] = config.OPENAI_API_KEY
                    logger.info("OpenAI API key loaded from config file")
                else:
                    logger.warning("OpenAI API key not found in config")
            else:
                logger.warning("Config file not found")
                
        except Exception as e:
            logger.error(f"Error loading API keys: {e}")
    
    def chat_with_gpt(self, user_input: str) -> str:
        """Simple chat with OpenAI API"""
        try:
            # Try new OpenAI client approach
            try:
                import openai
                client = openai.OpenAI()
                
                response = client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {"role": "system", "content": "You are a helpful AI assistant."},
                        {"role": "user", "content": user_input}
                    ],
                    max_tokens=500,
                    temperature=0.7
                )
                
                return response.choices[0].message.content
                
            except Exception as new_api_error:
                logger.warning(f"New API failed: {new_api_error}, trying old API")
                
                import openai
                openai.api_key = os.getenv('OPENAI_API_KEY')
                
                response = openai.ChatCompletion.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {"role": "system", "content": "You are a helpful AI assistant."},
                        {"role": "user", "content": user_input}
                    ],
                    max_tokens=500,
                    temperature=0.7
                )
                
                return response.choices[0].message.content
                
        except Exception as e:
            logger.error(f"Chat error: {e}")
            return f"Sorry, I'm having trouble connecting to my AI service. Error: {str(e)}"
    
    def run_chat(self):
        """Run simple chat interface"""
        print("Simple AI Chat - Type 'exit' to quit")
        print("=" * 40)
        
        while True:
            try:
                user_input = input("\nYou: ").strip()
                
                if user_input.lower() in ['exit', 'quit', 'bye']:
                    print("Goodbye!")
                    break
                
                if not user_input:
                    continue
                
                print("AI: Thinking...")
                response = self.chat_with_gpt(user_input)
                print(f"AI: {response}")
                
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except Exception as e:
                print(f"Error: {e}")
                logger.error(f"Chat loop error: {e}")

if __name__ == "__main__":
    ai = SimpleAI()
    ai.run_chat()
