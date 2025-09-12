#!/usr/bin/env python3
"""
Quick Demo of Humorous AI Assistant with Music Control
"""

import sys
import os
sys.path.append(os.path.dirname(__file__))

def quick_demo():
    """Quick demonstration of the assistant"""
    
    print("🎭 Humorous AI Assistant with Music Control - Demo")
    print("=" * 55)
    print()
    print("🎤 Your assistant now supports:")
    print("   ✅ Wake words: 'Hi', 'Hey Bee', 'Hello Bee'")
    print("   ✅ Music control: 'play [song name]', 'play music'")
    print("   ✅ Spotify integration with search and playback")
    print("   ✅ Humorous responses and personality")
    print("   ✅ PC control with funny commentary")
    print("   ✅ ElevenLabs premium voice quality")
    print()
    print("🎵 Music Command Examples:")
    print("   • 'Hi' (wait for response) then 'play bohemian rhapsody'")
    print("   • 'Hey Bee' then 'play some music'")
    print("   • 'Hello Bee' then 'spotify play taylor swift'")
    print("   • 'Hi' then 'play despacito'")
    print("   • 'Hey Bee' then 'pause music'")
    print()
    print("💻 PC Control Examples:")
    print("   • 'Hi' then 'open calculator'")
    print("   • 'Hey Bee' then 'volume up'")
    print("   • 'Hello Bee' then 'take screenshot'")
    print()
    print("😄 Your assistant has humor! It will respond with:")
    print("   • Funny greetings and acknowledgments")
    print("   • Witty commentary on actions")
    print("   • Humorous error messages")
    print("   • Entertaining silence responses")
    print()
    
    choice = input("🚀 Want to start the full assistant now? (y/n): ").lower().strip()
    
    if choice.startswith('y'):
        print("\n🎪 Starting your humorous AI assistant...")
        print("Say 'Hi', 'Hey Bee', or 'Hello Bee' to activate!")
        print("Then try commands like 'play bohemian rhapsody' or 'open calculator'")
        print()
        
        try:
            # Import and run the assistant
            from main import AdvancedAIAssistant
            assistant = AdvancedAIAssistant()
            assistant.run()
            
        except KeyboardInterrupt:
            print("\n👋 Demo ended by user!")
        except Exception as e:
            print(f"❌ Error: {e}")
    else:
        print("\n👋 Demo complete! Run 'python main.py' when ready to use your assistant!")

if __name__ == "__main__":
    quick_demo()
