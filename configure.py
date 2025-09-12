#!/usr/bin/env python3
"""
Configuration helper for Advanced AI Assistant
Run this script to easily configure your API keys
"""

import os
from pathlib import Path

def setup_openai_key():
    """Setup OpenAI API key"""
    print("\n=== OpenAI API Key Setup ===")
    print("To use the GPT conversation features, you need an OpenAI API key.")
    print("Get your key from: https://platform.openai.com/api-keys")
    
    api_key = input("\nEnter your OpenAI API key (or press Enter to skip): ").strip()
    
    if api_key and api_key != "your_openai_api_key_here":
        return api_key
    else:
        print("Skipping OpenAI configuration...")
        return "your_openai_api_key_here"

def setup_elevenlabs_key():
    """Setup ElevenLabs API key (optional)"""
    print("\n=== ElevenLabs API Key Setup (Optional) ===")
    print("For natural-sounding speech, you can add an ElevenLabs API key.")
    print("Get your key from: https://elevenlabs.io/")
    print("Note: This is optional - the system will use built-in speech synthesis without it.")
    
    api_key = input("\nEnter your ElevenLabs API key (or press Enter to skip): ").strip()
    
    if api_key and api_key != "sk_f4dbedc1a6306b9f28be8f5032f1a1675a1176006a681af8":
        return api_key
    else:
        print("Skipping ElevenLabs configuration...")
        return "sk_f4dbedc1a6306b9f28be8f5032f1a1675a1176006a681af8"

def update_config_file(openai_key, elevenlabs_key):
    """Update the config.py file with API keys"""
    config_file = Path("config.py")
    
    if not config_file.exists():
        print("Error: config.py not found. Run setup.py first.")
        return False
    
    # Read current config
    with open(config_file, 'r') as f:
        content = f.read()
    
    # Update API keys
    content = content.replace(
        'OPENAI_API_KEY = "your_openai_api_key_here"',
        f'OPENAI_API_KEY = "{openai_key}"'
    )
    content = content.replace(
        'ELEVENLABS_API_KEY = "your_elevenlabs_api_key_here"',
        f'ELEVENLABS_API_KEY = "{elevenlabs_key}"'
    )
    
    # Write updated config
    with open(config_file, 'w') as f:
        f.write(content)
    
    print(f"\n✓ Configuration updated in {config_file}")
    return True

def main():
    """Main configuration setup"""
    print("Advanced AI Assistant - Configuration Helper")
    print("=" * 50)
    
    print("This helper will configure your API keys for the AI assistant.")
    print("You can always edit config.py manually later if needed.")
    
    # Get API keys
    openai_key = setup_openai_key()
    elevenlabs_key = setup_elevenlabs_key()
    
    # Update config file
    if update_config_file(openai_key, elevenlabs_key):
        print("\n" + "=" * 50)
        print("Configuration completed!")
        
        if openai_key != "your_openai_api_key_here":
            print("✓ OpenAI API key configured - GPT conversation ready!")
        else:
            print("⚠ OpenAI API key not configured - GPT features will not work")
        
        if elevenlabs_key != "your_elevenlabs_api_key_here":
            print("✓ ElevenLabs API key configured - Natural speech ready!")
        else:
            print("⚠ ElevenLabs not configured - Using built-in speech synthesis")
        
        print("\nNext steps:")
        print("1. Run: python main.py")
        print("2. Register your face and voice (option 1)")
        print("3. Login and start using the assistant!")
        
    else:
        print("\n✗ Configuration failed. Please check your setup.")

if __name__ == "__main__":
    main()
