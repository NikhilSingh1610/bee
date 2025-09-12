# Demo script for Advanced AI Assistant
# This script demonstrates basic functionality without requiring full authentication

import os
import sys
from pathlib import Path

# Add the project directory to Python path
project_dir = Path("c:/Users/Nikhil/OneDrive/Desktop/chhotu")
sys.path.append(str(project_dir))

def demo_voice_features():
    """Demo the voice processing features"""
    print("=== Voice Processing Demo ===")
    
    try:
        from enhanced_modules import AdvancedVoiceProcessor
        processor = AdvancedVoiceProcessor()
        print("✓ Voice processor initialized successfully")
        
        # Create dummy audio data for testing
        import numpy as np
        dummy_audio = np.random.random(16000) * 0.1  # 1 second of audio
        
        features = processor.extract_voice_features(dummy_audio)
        print(f"✓ Extracted {len(features)} voice features")
        print("  Sample features:", list(features.keys())[:5])
        
    except Exception as e:
        print(f"✗ Voice processing demo failed: {e}")

def demo_memory_system():
    """Demo the memory system"""
    print("\n=== Memory System Demo ===")
    
    try:
        from enhanced_modules import EnhancedMemorySystem
        memory_dir = project_dir / "data" / "memory"
        memory = EnhancedMemorySystem(memory_dir)
        print("✓ Memory system initialized successfully")
        
        # Add some test memories
        test_interaction = {
            'content': 'I like pizza and machine learning',
            'type': 'conversation',
            'timestamp': 1234567890,
            'user': 'demo_user'
        }
        
        memory.learn_from_interaction(test_interaction)
        print("✓ Added test interaction to memory")
        
        # Retrieve relevant memories
        relevant = memory.retrieve_relevant_memories("pizza")
        print(f"✓ Retrieved {len(relevant)} relevant memories for 'pizza'")
        
    except Exception as e:
        print(f"✗ Memory system demo failed: {e}")

def demo_face_detection():
    """Demo face detection (without registration)"""
    print("\n=== Face Detection Demo ===")
    
    try:
        import cv2
        import mediapipe as mp
        
        mp_face_detection = mp.solutions.face_detection
        face_detection = mp_face_detection.FaceDetection(model_selection=1, min_detection_confidence=0.7)
        print("✓ MediaPipe face detection initialized")
        
        # Test with camera (brief test)
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            print("✓ Camera detected and accessible")
            cap.release()
        else:
            print("✗ Camera not accessible")
            
    except Exception as e:
        print(f"✗ Face detection demo failed: {e}")

def demo_speech_recognition():
    """Demo speech recognition"""
    print("\n=== Speech Recognition Demo ===")
    
    try:
        import speech_recognition as sr
        recognizer = sr.Recognizer()
        
        # Test microphone
        mic = sr.Microphone()
        print("✓ Speech recognition initialized")
        print("✓ Microphone detected")
        
        with mic as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
        print("✓ Ambient noise adjustment completed")
        
    except Exception as e:
        print(f"✗ Speech recognition demo failed: {e}")

def demo_text_to_speech():
    """Demo text-to-speech"""
    print("\n=== Text-to-Speech Demo ===")
    
    try:
        import pyttsx3
        engine = pyttsx3.init()
        print("✓ Text-to-speech engine initialized")
        
        # Test speech (brief)
        test_text = "Hello! This is a test of the text to speech system."
        engine.say(test_text)
        engine.runAndWait()
        print("✓ Speech synthesis test completed")
        
    except Exception as e:
        print(f"✗ Text-to-speech demo failed: {e}")

def check_api_configuration():
    """Check API configuration"""
    print("\n=== API Configuration Check ===")
    
    config_file = project_dir / "config.py"
    if config_file.exists():
        print("✓ Configuration file exists")
        
        try:
            import config
            
            if hasattr(config, 'OPENAI_API_KEY') and config.OPENAI_API_KEY != "your_openai_api_key_here":
                print("✓ OpenAI API key configured")
            else:
                print("⚠ OpenAI API key not configured - edit config.py")
                
            if hasattr(config, 'ELEVENLABS_API_KEY') and config.ELEVENLABS_API_KEY != "your_elevenlabs_api_key_here":
                print("✓ ElevenLabs API key configured")
            else:
                print("⚠ ElevenLabs API key not configured (optional)")
                
        except Exception as e:
            print(f"✗ Error reading configuration: {e}")
    else:
        print("✗ Configuration file not found - run setup.py first")

def main():
    """Run all demos"""
    print("Advanced AI Assistant - System Demo")
    print("="*50)
    
    # Check basic system requirements
    print(f"Python version: {sys.version}")
    print(f"Project directory: {project_dir}")
    print(f"Working directory: {os.getcwd()}")
    
    # Run demos
    check_api_configuration()
    demo_memory_system()
    demo_voice_features()
    demo_face_detection()
    demo_speech_recognition()
    demo_text_to_speech()
    
    print("\n" + "="*50)
    print("Demo completed!")
    print("\nNext steps:")
    print("1. Edit config.py to add your OpenAI API key")
    print("2. Run: python main.py")
    print("3. Register your face and voice (option 1)")
    print("4. Login and start chatting!")

if __name__ == "__main__":
    main()
