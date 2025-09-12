# Configuration file for Advanced AI Assistant
# Copy this to config.py and add your API keys

# OpenAI API Configuration
OPENAI_API_KEY = "your_openai_api_key_here"

# ElevenLabs API Configuration (for natural speech)
ELEVENLABS_API_KEY = "your_elevenlabs_api_key_here"

# System Configuration
FACE_RECOGNITION_THRESHOLD = 0.1
VOICE_RECOGNITION_THRESHOLD = 0.7
SPEECH_TIMEOUT = 10
MAX_CONVERSATION_HISTORY = 100
MAX_COMMAND_HISTORY = 50

# Audio Configuration
MICROPHONE_DEVICE_INDEX = None  # None for default, or specify device index
SPEECH_RECOGNITION_LANGUAGE = "en-US"
TTS_RATE = 150
TTS_VOLUME = 0.9

# Security Configuration
ALLOWED_COMMANDS = [
    "dir", "ls", "pwd", "cd", "echo", "date", "time", 
    "whoami", "systeminfo", "tasklist", "netstat", "ipconfig"
]

BLOCKED_COMMANDS = [
    "rm -rf", "del /f", "format", "shutdown", "reboot", 
    "mkfs", "fdisk", "dd", "killall"
]

# Memory Configuration
MEMORY_SAVE_INTERVAL = 10  # Save memory every N conversations
AUTO_CLEANUP_DAYS = 30     # Clean up old data after N days

# Voice Recognition Configuration
VOICE_REGISTRATION_PHRASES = [
    "My voice is my passport, verify me",
    "I am speaking to register my voice",
    "This is my voice authentication sample",
    "Hello, this is me speaking for verification",
    "Voice recognition system, please register my voice"
]

WAKE_WORDS = ["hey assistant", "computer", "ai assistant"]
