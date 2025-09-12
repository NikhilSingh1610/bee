# Setup script for Advanced AI Assistant
import os
import sys
from pathlib import Path

def setup_environment():
    """Setup the environment for the AI Assistant"""
    
    print("Setting up Advanced AI Assistant...")
    
    # Create directory structure
    base_dir = Path("c:/Users/Nikhil/OneDrive/Desktop/chhotu")
    directories = [
        "data",
        "data/faces",
        "data/voices", 
        "data/memory",
        "data/logs",
        "data/conversations",
        "models"
    ]
    
    for directory in directories:
        dir_path = base_dir / directory
        dir_path.mkdir(exist_ok=True)
        print(f"Created directory: {dir_path}")
    
    # Create config file if it doesn't exist
    config_file = base_dir / "config.py"
    config_template = base_dir / "config_template.py"
    
    if not config_file.exists() and config_template.exists():
        import shutil
        shutil.copy(config_template, config_file)
        print(f"Created config file: {config_file}")
        print("Please edit config.py to add your API keys!")
    
    # Create environment variables file
    env_file = base_dir / ".env"
    if not env_file.exists():
        with open(env_file, 'w') as f:
            f.write("# Environment variables for AI Assistant\n")
            f.write("OPENAI_API_KEY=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\n")
            f.write("ELEVENLABS_API_KEY=sk_f4dbedc1a6306b9f28be8f5032f1a1675a1176006a681af8\n")
        print(f"Created .env file: {env_file}")
    
    print("\nSetup complete!")
    print("\nNext steps:")
    print("1. Edit config.py to add your OpenAI API key")
    print("2. (Optional) Add ElevenLabs API key for natural speech")
    print("3. Run: python main.py")
    print("\nFeatures available:")
    print("- Face recognition login")
    print("- Voice recognition login")
    print("- Voice conversation with GPT")
    print("- Natural speech responses")
    print("- System command execution")
    print("- Evolving memory system")

if __name__ == "__main__":
    setup_environment()
