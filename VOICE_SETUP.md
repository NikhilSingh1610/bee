# Voice Assistant - Setup Guide

## Current Status ✅
Your AI assistant is working with **system voices**! You have:
- Microsoft David Desktop (Male voice)
- Microsoft Zira Desktop (Female voice)

## Getting Natural AI Voices 🎤

To get more natural-sounding voices, you need an ElevenLabs API key:

### Step 1: Get ElevenLabs API Key
1. Go to [elevenlabs.io](https://elevenlabs.io)
2. Sign up for a free account
3. Go to your profile → API Keys
4. Generate a new API key
5. Copy the API key (starts with `sk-...`)

### Step 2: Update Your Config
Edit `config.py` and replace the current ElevenLabs key:
```python
ELEVENLABS_API_KEY = "sk-your-actual-api-key-here"
```

### Step 3: Test Natural Voices
Run the voice test:
```bash
python main_simple.py demo
```

You'll then have access to premium voices like:
- Rachel (Professional female)
- Adam (Deep male)
- Bella (Young female)
- Antoni (British male)
- And many more!

## Voice Commands 🗣️

Once natural voices are set up, you can say:
- "Use premium voice" - Switch to AI voices
- "Change voice to Rachel" - Specific voice
- "Use system voice" - Back to Windows voices

## Quick Test 🧪

Test your current setup:
```bash
# Test current voices
python main_simple.py

# Run voice demo
python main_simple.py demo
```

## Full AI Assistant 🤖

Your complete AI assistant (`main.py`) includes:
- ✅ Face recognition login
- ✅ Voice recognition 
- ✅ GPT conversation
- ✅ System commands
- ✅ Memory system
- ✅ Voice system (working with system voices)

Run the full assistant:
```bash
python main.py
```

## Notes 📝

- System voices work immediately (no API key needed)
- ElevenLabs gives you natural, human-like voices
- Free ElevenLabs account includes 10,000 characters/month
- The assistant automatically falls back to system voices if ElevenLabs fails

Enjoy your AI assistant! 🚀
