import os
import cv2
import numpy as np
import mediapipe as mp
import speech_recognition as sr
import pyttsx3
import pickle
import time
import json
import datetime
import logging
import importlib.util
import random
import subprocess
try:
    from elevenlabs.client import ElevenLabs
    from elevenlabs import Voice, VoiceSettings
    ELEVENLABS_AVAILABLE = True
except ImportError:
    try:
        from elevenlabs import generate, Voice, VoiceSettings, set_api_key
        ELEVENLABS_AVAILABLE = True
    except ImportError:
        ELEVENLABS_AVAILABLE = False

try:
    from murf import Murf
    MURF_AVAILABLE = True
except ImportError:
    MURF_AVAILABLE = False
import openai
import json
import datetime
import hashlib
import pickle
import threading
import queue
import time
try:
    import psutil
except ImportError:
    psutil = None
import subprocess
from pathlib import Path
import tempfile
try:
    import pygame
except ImportError:
    pygame = None
try:
    import httpx
except ImportError:
    httpx = None
import sounddevice as sd
import soundfile as sf
from typing import Dict, List, Optional, Any
import logging
import importlib.util
import tempfile
import httpx
import pygame
import io

# AI Status Visualizer Integration
try:
    from desktop_visualizer import (
        start_gui_status, stop_gui_status,
        set_ai_active, set_listening, set_speaking,
        set_face_detected, set_current_song, set_action
    )
    VISUALIZER_AVAILABLE = True
    print(" AI Desktop Status Visualizer integrated successfully!")
except ImportError:
    VISUALIZER_AVAILABLE = False
    print(" AI Status Visualizer not available")
    def start_gui_status(): return False
    def stop_gui_status(): pass
    def set_ai_active(active=True): pass
    def set_listening(listening=True): pass
    def set_speaking(speaking=True): pass
    def set_face_detected(detected=True): pass
    def set_current_song(song): pass
    def set_action(action): pass


logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class AdvancedAIAssistant:
    def __init__(self):
        if VISUALIZER_AVAILABLE:
            if start_gui_status():
                set_action("AI system initializing...")
            else:
                pass
        self.setup_directories()
        self.setup_face_recognition()
        self.setup_basic_voice_recognition()
        self.setup_tts()
        self.setup_memory_system()
        self.setup_api_keys()
        self.authenticated = True
        self.current_user = "boss"
        self.conversation_active = False
        self.listening = False
        self.memory = self.load_memory()
        if VISUALIZER_AVAILABLE:
            set_ai_active(True)
            set_action("AI system ready for commands!")
        logger.info("Advanced AI Assistant initialized successfully")
        self.performance_stats = {
            "commands_processed": 0,
            "avg_response_time": 0,
            "successful_commands": 0,
            "failed_commands": 0,
            "voice_recognition_errors": 0
        }
        self.last_command_time = None
    
    
    def setup_directories(self):
        """Create necessary directories for the assistant"""
        self.base_dir = Path("c:/Users/Nikhil/OneDrive/Desktop/chhotu")
        self.base_dir.mkdir(parents=True, exist_ok=True)
        self.data_dir = self.base_dir / "data"
        self.faces_dir = self.data_dir / "faces"
        self.voices_dir = self.data_dir / "voices"
        self.memory_dir = self.data_dir / "memory"
        self.logs_dir = self.data_dir / "logs"
        for directory in [self.data_dir, self.faces_dir, self.voices_dir, self.memory_dir, self.logs_dir]:
            directory.mkdir(parents=True, exist_ok=True)
    
    def setup_face_recognition(self):
        """Initialize MediaPipe face recognition"""
        self.mp_face_detection = mp.solutions.face_detection
        self.mp_face_mesh = mp.solutions.face_mesh
        self.mp_drawing = mp.solutions.drawing_utils
        
        # Improved face detection with higher confidence for more accurate detection
        self.face_detection = self.mp_face_detection.FaceDetection(
            model_selection=1, min_detection_confidence=0.7
        )
        
        # Enhanced face mesh with refined landmarks for better feature extraction
        self.face_mesh = self.mp_face_mesh.FaceMesh(
            static_image_mode=False,
            max_num_faces=1,
            refine_landmarks=True,
            min_detection_confidence=0.6,
            min_tracking_confidence=0.6
        )
        
        # Pre-define the essential landmarks for facial features
        # These are specific points that are most distinctive for recognition
        self.essential_landmarks = [1, 33, 61, 199, 263, 291, 362, 398, 
                                   4, 5, 195, 197, 6, 168, 8, 9, 151, 10, 
                                   109, 108, 67, 69, 103, 104, 54, 68, 338, 
                                   337, 297, 299, 332, 333, 284, 298, 130, 243]
        
        # Load registered faces
        self.registered_faces = self.load_registered_faces()
    
    def setup_basic_voice_recognition(self):
        """Initialize basic speech recognition for conversation only"""
        try:
            self.recognizer = sr.Recognizer()
            self.microphone = sr.Microphone()
            
            # Optimize recognition settings for better performance
            self.recognizer.energy_threshold = 300  # Lower for more sensitivity
            self.recognizer.dynamic_energy_threshold = True
            self.recognizer.dynamic_energy_adjustment_damping = 0.15
            self.recognizer.dynamic_energy_ratio = 1.5
            self.recognizer.pause_threshold = 0.5  # Shorter pause for faster response
            self.recognizer.operation_timeout = None
            self.recognizer.phrase_threshold = 0.3
            self.recognizer.non_speaking_duration = 0.3
            
            # Adjust for ambient noise with timeout
            with self.microphone as source:
                print("📡 Calibrating microphone... (please be quiet for a moment)")
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
            
            logger.info("Basic voice recognition initialized for conversation with optimized settings")
        except Exception as e:
            logger.warning(f"Voice recognition initialization failed: {e}")
            self.recognizer = None
            self.microphone = None
    
    def setup_voice_recognition(self):
        """Initialize speech recognition"""
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source)
        
        
        self.registered_voices = self.load_registered_voices()
    
    def setup_tts(self):
        """Initialize text-to-speech systems"""
       
        self.tts_engine = pyttsx3.init()
        self.tts_engine.setProperty('rate', 150)
        self.tts_engine.setProperty('volume', 0.9)
        
        
        self.setup_natural_voices()
        
        
        self.current_voice_type = "elevenlabs"  
        self.current_voice_id = "21m00Tcm4TlvDq8ikWAM"  
        
        # Try to setup ElevenLabs for natural speech
        self.elevenlabs_available = False
        self.elevenlabs_client = None
        
        # Try to setup Murf for premium natural speech
        self.murf_available = False
        self.murf_client = None
        
        try:
            # Load API key from config
            self.load_voice_config()
            
            # Initialize ElevenLabs as primary voice if available
            if hasattr(self, 'elevenlabs_api_key') and self.elevenlabs_api_key != "your_elevenlabs_api_key_here":
                if ELEVENLABS_AVAILABLE:
                    try:
                        # Try new client-based approach
                        self.elevenlabs_client = ElevenLabs(api_key=self.elevenlabs_api_key)
                        self.elevenlabs_available = True
                        self.current_voice_type = "elevenlabs"
                        self.current_voice_id = "21m00Tcm4TlvDq8ikWAM"  # Rachel voice
                        logger.info("ElevenLabs TTS initialized successfully as primary voice (Rachel)")
                    except Exception as elevenlabs_error:
                        logger.warning(f"ElevenLabs client initialization failed: {elevenlabs_error}")
                        try:
                            # Try legacy approach
                            set_api_key(self.elevenlabs_api_key)
                            self.elevenlabs_available = True
                            self.current_voice_type = "elevenlabs"
                            self.current_voice_id = "21m00Tcm4TlvDq8ikWAM"  # Rachel voice
                            logger.info("ElevenLabs TTS initialized successfully as primary voice (legacy mode)")
                        except Exception as legacy_error:
                            logger.warning(f"ElevenLabs legacy initialization failed: {legacy_error}")
                            # Fallback to other voices
                            self.current_voice_type = "pyttsx3"
                            self.current_voice_id = None
                else:
                    logger.warning("ElevenLabs library not properly installed")
                    # Fallback to other voices
                    self.current_voice_type = "pyttsx3"
                    self.current_voice_id = None
            
            # Initialize Murf as secondary option if ElevenLabs is not available
            if not self.elevenlabs_available and hasattr(self, 'murf_api_key') and self.murf_api_key != "your_murf_api_key_here" and MURF_AVAILABLE:
                try:
                    self.murf_client = Murf(api_key=self.murf_api_key)
                    self.murf_available = True
                    self.current_voice_type = "murf"
                    self.current_voice_id = "en-IN-rohan"  # Set Rohan as default Murf voice
                    logger.info("Murf TTS initialized successfully as fallback voice (Rohan)")
                except Exception as murf_error:
                    logger.warning(f"Murf initialization failed: {murf_error}")
                    # Final fallback to pyttsx3
                    self.current_voice_type = "pyttsx3"
                    self.current_voice_id = None
        except Exception as e:
            logger.warning(f"Premium voice services not available: {e}")
    
    def load_voice_config(self):
        """Load voice configuration from config file"""
        try:
            config_file = self.base_dir / "config.py"
            if config_file.exists():
                # Import config dynamically
                import importlib.util
                spec = importlib.util.spec_from_file_location("config", config_file)
                config = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(config)
                
                if hasattr(config, 'ELEVENLABS_API_KEY'):
                    self.elevenlabs_api_key = config.ELEVENLABS_API_KEY
                else:
                    self.elevenlabs_api_key = "your_elevenlabs_api_key_here"
                
                if hasattr(config, 'MURF_API_KEY'):
                    self.murf_api_key = config.MURF_API_KEY
                else:
                    self.murf_api_key = "your_murf_api_key_here"
        except Exception as e:
            logger.warning(f"Could not load voice config: {e}")
            self.elevenlabs_api_key = "your_elevenlabs_api_key_here"
            self.murf_api_key = "your_murf_api_key_here"
    
    def setup_natural_voices(self):
        """Setup different natural voice options"""
        # Configure pyttsx3 voices
        voices = self.tts_engine.getProperty('voices')
        self.available_voices = {
            "pyttsx3": {}
        }
        
        # Add available system voices
        for i, voice in enumerate(voices):
            name = voice.name.split(' - ')[0] if ' - ' in voice.name else voice.name
            gender = "female" if "female" in voice.name.lower() else "male"
            self.available_voices["pyttsx3"][f"voice_{i}"] = {
                "name": name,
                "id": voice.id,
                "gender": gender,
                "description": voice.name
            }
        
        # Murf voice options (working premium natural voices)
        self.available_voices["murf"] = {
            "rohan": {
                "name": "Rohan",
                "id": "en-IN-rohan",
                "gender": "male",
                "language": "English (India)",
                "style": "Conversational",
                "description": "Natural Indian English male voice"
            }
        }
        
        # ElevenLabs voice options (popular natural voices) 
        self.available_voices["elevenlabs"] = {
            "rachel": {
                "name": "Rachel",
                "id": "21m00Tcm4TlvDq8ikWAM",
                "gender": "female",
                "description": "Calm, professional female voice"
            },
            "adam": {
                "name": "Adam", 
                "id": "pNInz6obpgDQGcFmaJgB",
                "gender": "male",
                "description": "Deep, confident male voice"
            },
            "domi": {
                "name": "Domi",
                "id": "AZnzlk1XvdvUeBnXmlld", 
                "gender": "female",
                "description": "Young, energetic female voice"
            },
            "bella": {
                "name": "Bella",
                "id": "EXAVITQu4vr4xnSDxMaL",
                "gender": "female", 
                "description": "Soft, gentle female voice"
            },
            "antoni": {
                "name": "Antoni",
                "id": "ErXwobaYiN019PkySvjV",
                "gender": "male",
                "description": "Warm, friendly male voice"
            },
            "elli": {
                "name": "Elli",
                "id": "MF3mGyEYCl7XYWbV9V6O",
                "gender": "female",
                "description": "Emotional, expressive female voice"
            },
            "josh": {
                "name": "Josh",
                "id": "TxGEqnHWrfWFTfGW9XjX",
                "gender": "male",
                "description": "Professional, clear male voice"
            },
            "arnold": {
                "name": "Arnold",
                "id": "VR6AewLTigWG4xSOukaG",
                "gender": "male",
                "description": "Strong, authoritative male voice"
            },
            "charlotte": {
                "name": "Charlotte",
                "id": "XB0fDUnXU5powFXDhCwa",
                "gender": "female",
                "description": "British accent, sophisticated female voice"
            },
            "matilda": {
                "name": "Matilda", 
                "id": "XrExE9yKIg1WjnnlVkGX",
                "gender": "female",
                "description": "Warm, nurturing female voice"
            }
        }
    
    def setup_memory_system(self):
        """Initialize the evolving memory system"""
        self.memory_file = self.memory_dir / "assistant_memory.json"
        self.conversation_history = []
        self.user_preferences = {}
        self.learned_patterns = {}
        self.command_history = []
    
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
                    openai.api_key = config.OPENAI_API_KEY
                    logger.info("OpenAI API key loaded from config file")
                else:
                    # Fallback to environment variable
                    openai.api_key = os.getenv('OPENAI_API_KEY')
                    if openai.api_key:
                        logger.info("OpenAI API key loaded from environment")
                    else:
                        logger.warning("OpenAI API key not found in config or environment")
            else:
                # Fallback to environment variable
                openai.api_key = os.getenv('OPENAI_API_KEY')
                if openai.api_key:
                    logger.info("OpenAI API key loaded from environment")
                else:
                    logger.warning("OpenAI API key not found. Set in config.py or environment variable.")
        except Exception as e:
            logger.error(f"Error loading API keys: {e}")
            # Final fallback to environment
            openai.api_key = os.getenv('OPENAI_API_KEY')
            if not openai.api_key:
                logger.warning("OpenAI API key not found. GPT features will not work.")
    
    def load_memory(self) -> Dict[str, Any]:
        """Load persistent memory from file"""
        try:
            if self.memory_file.exists():
                with open(self.memory_file, 'r') as f:
                    return json.load(f)
        except Exception as e:
            logger.error(f"Error loading memory: {e}")
        
        return {
            "conversations": [],
            "user_preferences": {},
            "learned_patterns": {},
            "command_history": [],
            "user_profiles": {}
        }
  
    
    
    def save_memory(self):
        """Save current memory state to file"""
        try:
            memory_data = {
                "conversations": self.conversation_history[-100:],  # Keep last 100 conversations
                "user_preferences": self.user_preferences,
                "learned_patterns": self.learned_patterns,
                "command_history": self.command_history[-50:],  # Keep last 50 commands
                "user_profiles": getattr(self, 'user_profiles', {}),
                "last_updated": datetime.datetime.now().isoformat()
            }
            
            with open(self.memory_file, 'w') as f:
                json.dump(memory_data, f, indent=2)
            
            logger.info("Memory saved successfully")
        except Exception as e:
            logger.error(f"Error saving memory: {e}")
    
    def register_face(self, username: str):
        """Register a new user's face with improved quality control"""
        logger.info(f"Starting face registration for user: {username}")
        
        # Initialize camera
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            print("Error: Could not open camera")
            logger.error("Camera could not be opened")
            return False
        
        # Set camera properties for better quality
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        cap.set(cv2.CAP_PROP_FPS, 30)
        
        face_encodings = []
        face_quality_scores = []  # Track quality of face captures
        
        print(f"Look at the camera to register your face, {username}")
        print("Press SPACE to capture (capture 5 photos), ESC to cancel")
        print("Make sure your face is clearly visible and well-lit")
        print("Try different angles slightly for better recognition")
        
        captures = 0
        capture_cooldown = 0
        last_encoding = None
        face_too_similar = False
        
        while captures < 5:
            ret, frame = cap.read()
            if not ret:
                print("Failed to read frame from camera")
                continue
            
            # Flip frame horizontally for mirror effect (more natural)
            frame = cv2.flip(frame, 1)
            
            # Convert BGR to RGB for MediaPipe
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            
            # Detect faces
            results = self.face_detection.process(rgb_frame)
            
            # Draw face detection and provide feedback
            face_detected = False
            quality_score = 0
            face_too_similar = False
            current_encoding = None
            
            if results.detections:
                for detection in results.detections:
                    # Calculate face detection confidence
                    confidence = detection.score[0]
                    
                    # Draw detection box
                    self.mp_drawing.draw_detection(frame, detection)
                    face_detected = True
                    
                    # Get bounding box for quality assessment
                    bbox = detection.location_data.relative_bounding_box
                    face_width = bbox.width
                    
                    # Basic quality assessment (0-1 scale)
                    # Higher score for larger faces (closer to camera)
                    # Higher score for more confident detections
                    quality_score = min(1.0, (face_width * 2 + confidence) / 2)
                    
                    # Get face landmarks for encoding
                    mesh_results = self.face_mesh.process(rgb_frame)
                    if mesh_results.multi_face_landmarks:
                        face_landmarks = mesh_results.multi_face_landmarks[0]
                        current_encoding = self.extract_face_encoding(face_landmarks)
                        
                        # Check if this face is too similar to previous captures
                        if last_encoding is not None:
                            similarity = np.linalg.norm(current_encoding - last_encoding)
                            # If too similar to the last capture, encourage movement
                            if similarity < 0.05:
                                face_too_similar = True
                        
                        # Draw face mesh for better visual feedback
                        self.mp_drawing.draw_landmarks(
                            frame, 
                            face_landmarks,
                            self.mp_face_mesh.FACEMESH_CONTOURS,
                            None,
                            self.mp_drawing.DrawingSpec(color=(0,255,0), thickness=1, circle_radius=1)
                        )
            
            # Add text instructions on frame
            cv2.putText(frame, f"Captures: {captures}/5", (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
            if face_detected:
                if face_too_similar:
                    cv2.putText(frame, "Move slightly for varied samples", (10, 70), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 165, 255), 2)
                else:
                    quality_color = (0, int(255 * quality_score), int(255 * (1-quality_score)))
                    cv2.putText(frame, f"Face quality: {quality_score:.2f}", (10, 70), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.7, quality_color, 2)
                    cv2.putText(frame, "Press SPACE to capture", (10, 100), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            else:
                cv2.putText(frame, "No face detected - Position yourself in frame", (10, 70), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
            
            cv2.putText(frame, "Press ESC to cancel", (10, frame.shape[0] - 10), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            
            # Show the frame
            cv2.imshow('Face Registration', frame)
            
            # Handle key presses
            key = cv2.waitKey(1) & 0xFF
            
            # Reduce capture cooldown
            if capture_cooldown > 0:
                capture_cooldown -= 1
            
            # Capture face when SPACE is pressed, face is detected, cooldown is 0, quality is good, and not too similar
            if key == ord(' ') and face_detected and capture_cooldown == 0 and current_encoding is not None:
                if quality_score < 0.5:
                    # Visual feedback for poor quality
                    cv2.putText(frame, "POOR QUALITY - Move closer or improve lighting", (frame.shape[1]//2 - 200, frame.shape[0]//2), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
                    cv2.imshow('Face Registration', frame)
                    cv2.waitKey(1000)  # Show warning for 1 second
                elif face_too_similar and captures > 0:
                    # Visual feedback for too similar
                    cv2.putText(frame, "TOO SIMILAR - Change angle slightly", (frame.shape[1]//2 - 180, frame.shape[0]//2), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 165, 255), 2)
                    cv2.imshow('Face Registration', frame)
                    cv2.waitKey(1000)  # Show warning for 1 second
                else:
                    # Good capture - proceed
                    face_encodings.append(current_encoding)
                    face_quality_scores.append(quality_score)
                    last_encoding = current_encoding
                    captures += 1
                    capture_cooldown = 30  # 30 frames cooldown (~1 second at 30fps)
                    print(f"Captured {captures}/5 (Quality: {quality_score:.2f})")
                    
                    # Visual feedback for successful capture
                    cv2.putText(frame, "CAPTURED!", (frame.shape[1]//2 - 80, frame.shape[0]//2), 
                               cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 0), 3)
                    cv2.imshow('Face Registration', frame)
                    cv2.waitKey(500)  # Show capture feedback for 500ms
                    
            elif key == 27:  # ESC to cancel
                print("Registration cancelled by user")
                break
        
        # Cleanup
        cap.release()
        cv2.destroyAllWindows()
        
        # Check if we got enough captures
        if len(face_encodings) == 5:
            try:
                # Calculate average quality
                avg_quality = np.mean(face_quality_scores)
                logger.info(f"Average face capture quality: {avg_quality:.2f}")
                
                # Save face encodings
                user_face_file = self.faces_dir / f"{username}_face.pkl"
                with open(user_face_file, 'wb') as f:
                    pickle.dump(face_encodings, f)
                
                self.registered_faces[username] = face_encodings
                logger.info(f"Face registration completed for {username}")
                print(f"✓ Face registration successful for {username}!")
                print(f"  Average capture quality: {avg_quality:.2f}")
                return True
            except Exception as e:
                logger.error(f"Error saving face data: {e}")
                print(f"Error saving face registration data: {e}")
                return False
        else:
            logger.warning(f"Face registration failed for {username} - only {len(face_encodings)} captures")
            print(f"Registration incomplete - only captured {len(face_encodings)}/5 photos")
            return False
    
    def extract_face_encoding(self, face_landmarks):
        """Extract face encoding from MediaPipe landmarks with normalization and alignment"""
        # Get all landmarks
        landmarks = []
        all_points = []
        
        # First collect all points to compute the face center for normalization
        for i, landmark in enumerate(face_landmarks.landmark):
            point = [landmark.x, landmark.y, landmark.z]
            all_points.append(point)
            
            # Only use essential landmarks for the actual encoding
            if i in self.essential_landmarks:
                landmarks.extend(point)
        
        # Convert to numpy array
        all_points = np.array(all_points)
        
        # Compute face center for normalization
        face_center = np.mean(all_points, axis=0)
        
        # Create normalized encoding
        normalized_landmarks = np.array(landmarks)
        
        # Reshape to process in sets of 3 (x,y,z)
        points_count = len(normalized_landmarks) // 3
        reshaped = normalized_landmarks.reshape(points_count, 3)
        
        # Center the points by subtracting the face center
        centered = reshaped - face_center
        
        # Normalize by the maximum distance to make the encoding scale-invariant
        max_distance = np.max(np.linalg.norm(centered, axis=1))
        if max_distance > 0:  # Avoid division by zero
            normalized = centered / max_distance
        else:
            normalized = centered
            
        # Flatten back to 1D array
        normalized_flat = normalized.flatten()
        
        return normalized_flat
    
    def authenticate_face(self, threshold=0.09):
        """Authenticate user using face recognition with liveness detection"""
        if not self.registered_faces:
            logger.warning("No registered faces found")
            print("No registered faces found. Please register first.")
            return None
        
        logger.info("Starting face authentication...")
        print("Starting face authentication... Look at the camera")
        
        # Initialize camera
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            print("Error: Could not open camera")
            logger.error("Camera could not be opened")
            return None
        
        # Set camera properties
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        cap.set(cv2.CAP_PROP_FPS, 30)
        
        start_time = time.time()
        timeout = 15  # 15 seconds timeout
        
        # Variables for liveness detection
        face_movements = []
        last_landmark_positions = None
        movement_threshold = 0.002  # Threshold for detecting movement
        liveness_score = 0
        liveness_verified = False
        min_consecutive_matches = 3  # Require multiple consecutive matches for security
        consecutive_matches = 0
        match_history = {}  # Track matches per user for more reliable authentication
        
        while time.time() - start_time < timeout:
            ret, frame = cap.read()
            if not ret:
                continue
            
            # Flip frame for mirror effect
            frame = cv2.flip(frame, 1)
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            
            # Detect faces
            results = self.face_detection.process(rgb_frame)
            
            face_detected = False
            if results.detections:
                mesh_results = self.face_mesh.process(rgb_frame)
                if mesh_results.multi_face_landmarks:
                    face_detected = True
                    current_landmarks = mesh_results.multi_face_landmarks[0]
                    current_encoding = self.extract_face_encoding(current_landmarks)
                    
                    # Liveness detection based on natural facial movements
                    if last_landmark_positions is not None:
                        # Calculate movement between frames
                        nose_tip = np.array([current_landmarks.landmark[4].x, 
                                            current_landmarks.landmark[4].y])
                        last_nose_tip = last_landmark_positions
                        movement = np.linalg.norm(nose_tip - last_nose_tip)
                        face_movements.append(movement)
                        
                        # Analyze movements for liveness
                        if len(face_movements) > 10:
                            movements_var = np.var(face_movements[-10:])
                            if movements_var > movement_threshold and movements_var < 0.01:
                                liveness_score += 0.1
                                if liveness_score >= 1.0 and not liveness_verified:
                                    liveness_verified = True
                                    print("Liveness verified!")
                    
                    # Update last landmark positions (using nose tip as reference)
                    last_landmark_positions = np.array([current_landmarks.landmark[4].x, 
                                                      current_landmarks.landmark[4].y])
                    
                    # Compare with registered faces
                    best_match = None
                    best_distance = float('inf')
                    match_confidence = 0
                    
                    # For each registered user
                    for username, registered_encodings in self.registered_faces.items():
                        user_distances = []
                        
                        # Calculate distances to all templates
                        for registered_encoding in registered_encodings:
                            distance = np.linalg.norm(current_encoding - registered_encoding)
                            user_distances.append(distance)
                        
                        # Get the average of the 3 best matches
                        user_distances.sort()
                        avg_distance = np.mean(user_distances[:3]) if len(user_distances) >= 3 else np.mean(user_distances)
                        
                        # Track this match in history
                        if username not in match_history:
                            match_history[username] = []
                        match_history[username].append(avg_distance)
                        
                        # Keep history at most 5 frames
                        if len(match_history[username]) > 5:
                            match_history[username] = match_history[username][-5:]
                        
                        # Calculate average distance over recent history
                        avg_historical_distance = np.mean(match_history[username])
                        
                        if avg_historical_distance < threshold and avg_historical_distance < best_distance:
                            best_match = username
                            best_distance = avg_historical_distance
                            # Calculate confidence (0-100%)
                            match_confidence = max(0, min(100, 100 * (1 - (avg_historical_distance / threshold))))
                    
                    # Increment consecutive matches if we have a consistent result
                    if best_match:
                        if consecutive_matches == 0 or best_match == last_best_match:
                            consecutive_matches += 1
                        else:
                            consecutive_matches = 1
                        last_best_match = best_match
                    else:
                        consecutive_matches = 0
                    
                    # If we have enough consecutive matches and liveness is verified
                    if consecutive_matches >= min_consecutive_matches and (liveness_verified or liveness_score >= 0.5):
                        # Draw success feedback
                        cv2.putText(frame, f"Welcome {best_match}!", (10, 30), 
                                  cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                        cv2.putText(frame, f"Confidence: {match_confidence:.1f}%", (10, 70), 
                                  cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
                        cv2.putText(frame, "Authentication Successful!", (10, 110), 
                                  cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
                        cv2.imshow('Face Authentication', frame)
                        cv2.waitKey(1000)  # Show success message for 1 second
                        
                        cap.release()
                        cv2.destroyAllWindows()
                        logger.info(f"Face authentication successful for {best_match} with confidence {match_confidence:.1f}%")
                        print(f"✓ Authentication successful! Welcome, {best_match} (Confidence: {match_confidence:.1f}%)")
                        return best_match
                
                # Draw detection for feedback
                for detection in results.detections:
                    self.mp_drawing.draw_detection(frame, detection)
                    
                # Draw face mesh
                if mesh_results.multi_face_landmarks:
                    self.mp_drawing.draw_landmarks(
                        frame, 
                        mesh_results.multi_face_landmarks[0],
                        self.mp_face_mesh.FACEMESH_CONTOURS,
                        None,
                        self.mp_drawing.DrawingSpec(color=(0,255,0), thickness=1, circle_radius=1)
                    )
                    
                    # Display match info if a potential match exists but we're waiting for consecutive matches
                    if best_match and consecutive_matches > 0:
                        cv2.putText(frame, f"Potential match: {best_match}", (10, 150), 
                                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)
                        cv2.putText(frame, f"Confidence: {match_confidence:.1f}%, Matches: {consecutive_matches}/{min_consecutive_matches}", 
                                   (10, 180), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)
            
            # Add status text
            remaining_time = int(timeout - (time.time() - start_time))
            cv2.putText(frame, f"Authenticating... Time left: {remaining_time}s", (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
            
            if face_detected:
                cv2.putText(frame, "Face detected - Analyzing...", (10, 70), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                # Show liveness status
                liveness_text = f"Liveness score: {liveness_score:.1f}"
                liveness_color = (0, 255, 0) if liveness_verified else (0, 165, 255)
                cv2.putText(frame, liveness_text, (10, 100), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, liveness_color, 2)
            else:
                cv2.putText(frame, "No face detected - Position yourself", (10, 70), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
            
            cv2.putText(frame, "Press ESC to cancel", (10, frame.shape[0] - 10), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
                       
            cv2.imshow('Face Authentication', frame)
            
            if cv2.waitKey(1) & 0xFF == 27:  # ESC to cancel
                print("Authentication cancelled by user")
                break
        
        cap.release()
        cv2.destroyAllWindows()
        logger.warning("Face authentication failed or timed out")
        print("Authentication failed or timed out")
        return None
    
    def register_voice(self, username: str):
        """Register a new user's voice"""
        logger.info(f"Starting voice registration for user: {username}")
        
        phrases = [
            "My voice is my passport, verify me",
            "I am speaking to register my voice",
            "This is my voice authentication sample",
            "Hello, this is me speaking for verification",
            "Voice recognition system, please register my voice"
        ]
        
        voice_samples = []
        
        for i, phrase in enumerate(phrases):
            print(f"\nPhrase {i+1}/5: Say '{phrase}'")
            print("Press Enter when ready, then speak clearly...")
            input()
            
            try:
                with self.microphone as source:
                    print("Listening...")
                    audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
                    
                    # Save raw audio data for voice recognition
                    audio_data = audio.get_raw_data()
                    voice_samples.append(audio_data)
                    
                    # Verify the speech was captured
                    try:
                        text = self.recognizer.recognize_google(audio)
                        print(f"Captured: {text}")
                    except sr.UnknownValueError:
                        print("Audio captured (speech not recognized, but that's okay)")
                    
            except sr.WaitTimeoutError:
                print("Timeout - please try again")
                return False
        
        # Save voice samples
        user_voice_file = self.voices_dir / f"{username}_voice.pkl"
        with open(user_voice_file, 'wb') as f:
            pickle.dump(voice_samples, f)
        
        self.registered_voices[username] = voice_samples
        logger.info(f"Voice registration completed for {username}")
        return True
    
    def authenticate_voice(self):
        """Authenticate user using voice recognition"""
        if not self.registered_voices:
            logger.warning("No registered voices found")
            return None
        
        logger.info("Starting voice authentication...")
        print("Say: 'My voice is my passport, verify me'")
        
        try:
            with self.microphone as source:
                print("Listening for authentication...")
                audio = self.recognizer.listen(source, timeout=10, phrase_time_limit=10)
                
                current_voice = audio.get_raw_data()
                
                # Simple voice comparison (in a real system, you'd use more sophisticated methods)
                for username, registered_samples in self.registered_voices.items():
                    for sample in registered_samples:
                        # Basic comparison - in practice, use MFCC or other audio features
                        if len(current_voice) > 0 and len(sample) > 0:
                            similarity = self.calculate_audio_similarity(current_voice, sample)
                            if similarity > 0.7:  # Threshold for voice match
                                logger.info(f"Voice authentication successful for {username}")
                                return username
                
        except sr.WaitTimeoutError:
            logger.warning("Voice authentication timeout")
        except Exception as e:
            logger.error(f"Voice authentication error: {e}")
        
        logger.warning("Voice authentication failed")
        return None
    
    def calculate_audio_similarity(self, audio1, audio2):
        """Calculate similarity between two audio samples (basic implementation)"""
        # Convert to numpy arrays
        arr1 = np.frombuffer(audio1, dtype=np.int16)
        arr2 = np.frombuffer(audio2, dtype=np.int16)
        
        # Normalize lengths
        min_len = min(len(arr1), len(arr2))
        arr1 = arr1[:min_len]
        arr2 = arr2[:min_len]
        
        # Calculate correlation coefficient
        if len(arr1) > 0 and len(arr2) > 0:
            correlation = np.corrcoef(arr1, arr2)[0, 1]
            return correlation if not np.isnan(correlation) else 0
        
        return 0
    
    def load_registered_faces(self):
        """Load registered face encodings"""
        faces = {}
        for face_file in self.faces_dir.glob("*_face.pkl"):
            username = face_file.stem.replace("_face", "")
            try:
                with open(face_file, 'rb') as f:
                    faces[username] = pickle.load(f)
            except Exception as e:
                logger.error(f"Error loading face data for {username}: {e}")
        
        return faces
    
    def load_registered_voices(self):
        """Load registered voice samples"""
        voices = {}
        for voice_file in self.voices_dir.glob("*_voice.pkl"):
            username = voice_file.stem.replace("_voice", "")
            try:
                with open(voice_file, 'rb') as f:
                    voices[username] = pickle.load(f)
            except Exception as e:
                logger.error(f"Error loading voice data for {username}: {e}")
        
        return voices
    
    def view_camera_feed(self, duration=None, show_recognition=True):
        """Display live camera feed with face detection and mesh visualization
        
        Args:
            duration (int, optional): How long to show the camera feed in seconds.
                                     If None, will show until ESC key is pressed.
            show_recognition (bool): Whether to show face recognition results.
        """
        logger.info("Starting camera feed view")
        print("Opening camera feed. Press ESC to close.")
        
        # Initialize camera
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            print("Error: Could not open camera")
            logger.error("Camera could not be opened")
            return False
        
        # Set camera properties
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        cap.set(cv2.CAP_PROP_FPS, 30)
        
        # If duration is set, calculate end time
        start_time = time.time()
        end_time = start_time + duration if duration else None
        
        # Setup display window
        cv2.namedWindow('Camera Feed', cv2.WINDOW_NORMAL)
        
        # For recognition tracking
        last_best_match = None
        confidence_history = []
        recognition_cooldown = 0
        
        while True:
            # Check if duration has elapsed
            if end_time and time.time() > end_time:
                break
                
            # Read frame
            ret, frame = cap.read()
            if not ret:
                print("Failed to read frame from camera")
                continue
            
            # Flip frame horizontally for mirror effect
            frame = cv2.flip(frame, 1)
            
            # Convert BGR to RGB for MediaPipe
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            
            # Process with face detection
            detection_results = self.face_detection.process(rgb_frame)
            
            # Create a duplicate frame for side-by-side view if doing recognition
            if show_recognition and self.registered_faces:
                recognition_frame = frame.copy()
                display_frame = np.zeros((frame.shape[0], frame.shape[1]*2, frame.shape[2]), dtype=np.uint8)
            else:
                display_frame = frame.copy()
            
            # Display metrics and face detection
            cv2.putText(frame, "Live Camera Feed", (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
            
            face_detected = False
            
            # Draw detection results
            if detection_results.detections:
                for detection in detection_results.detections:
                    # Draw detection box
                    self.mp_drawing.draw_detection(frame, detection)
                    face_detected = True
                    
                    # Calculate and display face detection confidence
                    confidence = detection.score[0]
                    cv2.putText(frame, f"Confidence: {confidence:.2f}", 
                              (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
                    
                    # Get bounding box for quality assessment
                    bbox = detection.location_data.relative_bounding_box
                    face_width = bbox.width
                    
                    # Basic quality assessment (0-1 scale)
                    quality_score = min(1.0, (face_width * 2 + confidence) / 2)
                    quality_color = (0, int(255 * quality_score), int(255 * (1-quality_score)))
                    cv2.putText(frame, f"Quality: {quality_score:.2f}", 
                              (10, 100), cv2.FONT_HERSHEY_SIMPLEX, 0.6, quality_color, 2)
            
            # Add face mesh if detected
            mesh_results = self.face_mesh.process(rgb_frame)
            if mesh_results.multi_face_landmarks:
                for face_landmarks in mesh_results.multi_face_landmarks:
                    # Draw face mesh
                    self.mp_drawing.draw_landmarks(
                        frame,
                        face_landmarks,
                        self.mp_face_mesh.FACEMESH_CONTOURS,
                        self.mp_drawing.DrawingSpec(color=(0,255,0), thickness=1, circle_radius=1),
                        self.mp_drawing.DrawingSpec(color=(0,150,0), thickness=1, circle_radius=1)
                    )
                    
                    # Draw some key landmarks with labels for reference
                    landmark_indices = {4: "Nose Tip", 61: "Mouth", 33: "Nose Bridge", 
                                       130: "Left Eye", 359: "Right Eye"}
                    
                    for idx, name in landmark_indices.items():
                        if idx < len(face_landmarks.landmark):
                            lm = face_landmarks.landmark[idx]
                            h, w, c = frame.shape
                            x, y = int(lm.x * w), int(lm.y * h)
                            
                            # Draw landmark point
                            cv2.circle(frame, (x, y), 3, (255, 0, 0), -1)
                            
                            # Draw label slightly offset
                            cv2.putText(frame, name, (x+5, y+5), 
                                       cv2.FONT_HERSHEY_SIMPLEX, 0.3, (255, 0, 0), 1)
                    
                    # Do face recognition if requested and we have registered faces
                    if show_recognition and self.registered_faces and recognition_cooldown == 0:
                        # Extract face encoding
                        current_encoding = self.extract_face_encoding(face_landmarks)
                        
                        # Compare with registered faces
                        best_match = None
                        best_distance = float('inf')
                        match_confidence = 0
                        threshold = 0.09  # Same as authenticate_face
                        
                        # For each registered user
                        for username, registered_encodings in self.registered_faces.items():
                            user_distances = []
                            
                            # Calculate distances to all templates
                            for registered_encoding in registered_encodings:
                                distance = np.linalg.norm(current_encoding - registered_encoding)
                                user_distances.append(distance)
                            
                            # Get the average of the 3 best matches
                            user_distances.sort()
                            avg_distance = np.mean(user_distances[:3]) if len(user_distances) >= 3 else np.mean(user_distances)
                            
                            if avg_distance < threshold and avg_distance < best_distance:
                                best_match = username
                                best_distance = avg_distance
                                # Calculate confidence (0-100%)
                                match_confidence = max(0, min(100, 100 * (1 - (avg_distance / threshold))))
                        
                        # Track confidence history
                        confidence_history.append(match_confidence if best_match else 0)
                        if len(confidence_history) > 10:
                            confidence_history.pop(0)
                        
                        # Update recognition frame
                        if best_match:
                            # Draw recognition results
                            avg_confidence = np.mean(confidence_history)
                            
                            # Background rectangle for text
                            cv2.rectangle(recognition_frame, (10, 10), (300, 120), (0, 0, 0), -1)
                            
                            # Show match information
                            cv2.putText(recognition_frame, f"Recognized: {best_match}", 
                                      (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                            
                            # Color-coded confidence
                            confidence_color = (0, 255, 0) if avg_confidence > 80 else \
                                            (0, 165, 255) if avg_confidence > 50 else \
                                            (0, 0, 255)
                                            
                            cv2.putText(recognition_frame, f"Confidence: {avg_confidence:.1f}%", 
                                      (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.7, confidence_color, 2)
                            
                            # Show some guidance
                            if avg_confidence < 50:
                                cv2.putText(recognition_frame, "Low confidence - Try better lighting", 
                                          (20, 110), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 1)
                            
                            # Draw bounding box around face with color based on confidence
                            bbox = detection.location_data.relative_bounding_box
                            h, w, c = recognition_frame.shape
                            x, y, width, height = int(bbox.xmin * w), int(bbox.ymin * h), \
                                               int(bbox.width * w), int(bbox.height * h)
                            
                            cv2.rectangle(recognition_frame, (x, y), (x + width, y + height), 
                                        confidence_color, 2)
                            
                            last_best_match = best_match
                        else:
                            # No match found
                            cv2.rectangle(recognition_frame, (10, 10), (300, 80), (0, 0, 0), -1)
                            cv2.putText(recognition_frame, "No match found", 
                                      (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
                            
                            if self.registered_faces:
                                cv2.putText(recognition_frame, "Registered users not recognized", 
                                          (20, 70), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 165, 255), 1)
                            
                            last_best_match = None
                        
                        # Set cooldown to avoid processing every frame
                        recognition_cooldown = 5
            
            # Reduce recognition cooldown
            if recognition_cooldown > 0:
                recognition_cooldown -= 1
            
            if not face_detected:
                cv2.putText(frame, "No face detected", (10, 70), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
                
            # Show instructions
            cv2.putText(frame, "Press ESC to close", (10, frame.shape[0] - 10), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            
            # Prepare final display
            if show_recognition and self.registered_faces:
                # Side-by-side view: original + recognition
                display_frame[:, :frame.shape[1]] = frame
                display_frame[:, frame.shape[1]:] = recognition_frame
                
                # Add titles
                cv2.putText(display_frame, "Camera Feed", (frame.shape[1]//2 - 60, 20), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
                           
                cv2.putText(display_frame, "Recognition Results", (frame.shape[1] + frame.shape[1]//2 - 100, 20), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
            else:
                # Just show the camera feed
                display_frame = frame
            
            # Display the frame
            cv2.imshow('Camera Feed', display_frame)
            
            # Exit on ESC
            if cv2.waitKey(1) & 0xFF == 27:
                break
        
        # Cleanup
        cap.release()
        cv2.destroyAllWindows()
        logger.info("Camera feed closed")
        return True
    
    def speak(self, text: str):
        """Convert text to speech with optimized performance"""
        if not text or len(text.strip()) == 0:
            return
            
        # Trim text for performance and log
        text = text.strip()
        if len(text) > 500:
            text = text[:500] + "..."
            
        logger.info(f"Speaking: {text[:100]}...")
        
        # Update visualizer status
        if VISUALIZER_AVAILABLE:
            set_speaking(True)
            set_action(f"🔊 AI: {text[:50]}...")
        
        # Quick response for short phrases using system voice
        if len(text) < 50:
            self.speak_with_pyttsx3(text)
            # Update visualizer when done speaking
            if VISUALIZER_AVAILABLE:
                set_speaking(False)
                set_action("✅ Ready for next command")
            return
        
        # Use natural voices for longer responses
        if self.current_voice_type == "murf" and self.murf_available:
            try:
                self._speak_murf(text)
                if VISUALIZER_AVAILABLE:
                    set_speaking(False)
                    set_action("✅ Ready for next command")
                return
            except Exception as e:
                logger.error(f"Murf TTS error: {e}")
        
        if self.current_voice_type == "elevenlabs" and self.elevenlabs_available:
            try:
                voice_id = self.current_voice_id or "21m00Tcm4TlvDq8ikWAM"
                if self.elevenlabs_client:
                    audio = self.elevenlabs_client.generate(
                        text=text,
                        voice=Voice(voice_id=voice_id),
                        voice_settings=VoiceSettings(
                            stability=0.65,
                            similarity_boost=0.75,
                            style=0.0,
                            use_speaker_boost=True
                        )
                    )
                    self.play_audio_file(audio, text)
                    if VISUALIZER_AVAILABLE:
                        set_speaking(False)
                        set_action("✅ Ready for next command")
                    return
            except Exception as e:
                logger.error(f"ElevenLabs TTS error: {e}")
        
        # Fast fallback to system voice
        self.speak_with_pyttsx3(text)
    
    def speak_with_pyttsx3(self, text: str):
        """Speak using optimized pyttsx3 engine for fast response"""
        try:
            # Optimize engine settings for speed
            self.tts_engine.setProperty('rate', 200)  # Faster speech rate
            self.tts_engine.setProperty('volume', 1.0)  # Full volume
            
            # Set voice if specified
            if self.current_voice_type == "pyttsx3" and self.current_voice_id:
                self.tts_engine.setProperty('voice', self.current_voice_id)
            
            # Use non-blocking approach for better responsiveness
            self.tts_engine.say(text)
            self.tts_engine.runAndWait()
            
        except Exception as e:
            logger.error(f"pyttsx3 TTS error: {e}")
            # Final fallback - print text if speech fails
            print(f"🔊 {text}")
    
    def _speak_murf(self, text: str):
        """Speak using Murf voice."""
        try:
            # Use Rohan voice (the working one)
            voice_id = "en-IN-rohan"
            style = "Conversational"
            
            logger.info(f"Using Murf voice: Rohan (Indian English)")
            
            # Generate audio
            response = self.murf_client.text_to_speech.generate(
                text=text,
                voice_id=voice_id,
                style=style
            )
            
            if response.audio_file:
                self._play_murf_audio(response.audio_file)
            
        except Exception as e:
            logger.error(f"Murf speech error: {e}")
            raise  # Re-raise to trigger fallback
    
    def _play_murf_audio(self, audio_url: str):
        """Download and play Murf audio."""
        try:
            import httpx
            import tempfile
            import pygame
            
            # Download audio
            audio_response = httpx.get(audio_url)
            
            # Save to temporary file
            with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as temp_file:
                temp_file.write(audio_response.content)
                temp_file_path = temp_file.name
            
            # Initialize pygame if not already done
            try:
                pygame.mixer.init()
            except:
                pass  # Already initialized
            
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
            logger.error(f"Murf audio playback error: {e}")
            raise  # Re-raise to trigger fallback
    
    def play_audio_file(self, audio_data: bytes, text: str):
        """Play audio data by saving to file and using system player"""
        try:
            import tempfile
            
            # Save audio to temporary file
            with tempfile.NamedTemporaryFile(suffix='.mp3', delete=False) as temp_file:
                temp_file.write(audio_data)
                temp_file_path = temp_file.name
            
            # Play using system command
            import os
            if os.name == 'nt':  # Windows
                os.system(f'start "" "{temp_file_path}"')
            else:  # macOS/Linux
                os.system(f'afplay "{temp_file_path}" || mpg123 "{temp_file_path}"')
            
            # Clean up after a delay
            import threading
            def cleanup():
                time.sleep(10)  # Wait for playback
                try:
                    os.unlink(temp_file_path)
                except:
                    pass
            
            threading.Thread(target=cleanup, daemon=True).start()
            
        except Exception as e:
            logger.error(f"Audio file playback error: {e}")
            # Final fallback
            self.speak_with_pyttsx3(text)
    
    def change_voice(self, voice_type: str = None, voice_name: str = None):
        """Change the current voice"""
        if voice_type and voice_type in self.available_voices:
            if voice_type == "elevenlabs" and not self.elevenlabs_available:
                self.speak("ElevenLabs is not available. Please check your API key configuration.")
                return False
            
            self.current_voice_type = voice_type
            
            if voice_name and voice_name in self.available_voices[voice_type]:
                voice_info = self.available_voices[voice_type][voice_name]
                self.current_voice_id = voice_info["id"]
                
                # Test the new voice
                test_message = f"Hello! I'm now using {voice_info['name']}, {voice_info['description']}"
                self.speak(test_message)
                
                logger.info(f"Voice changed to {voice_type}:{voice_name}")
                return True
            else:
                # List available voices for the type
                available = list(self.available_voices[voice_type].keys())
                self.speak(f"Available {voice_type} voices are: {', '.join(available)}")
                return False
        else:
            available_types = list(self.available_voices.keys())
            self.speak(f"Available voice types are: {', '.join(available_types)}")
            return False
    
    def list_available_voices(self):
        """List all available voices"""
        print("\n" + "="*50)
        print("AVAILABLE VOICES")
        print("="*50)
        
        for voice_type, voices in self.available_voices.items():
            print(f"\n{voice_type.upper()} Voices:")
            print("-" * 30)
            
            for voice_key, voice_info in voices.items():
                status = ""
                if voice_type == "elevenlabs" and not self.elevenlabs_available:
                    status = " (Requires API key)"
                elif (voice_type == self.current_voice_type and 
                      voice_info["id"] == self.current_voice_id):
                    status = " (CURRENT)"
                
                print(f"  {voice_key}: {voice_info['name']} - {voice_info['description']}{status}")
        
        print(f"\nCurrent voice: {self.current_voice_type}")
        if self.current_voice_id:
            current_voice_name = "Unknown"
            for voice_key, voice_info in self.available_voices[self.current_voice_type].items():
                if voice_info["id"] == self.current_voice_id:
                    current_voice_name = voice_info["name"]
                    break
            print(f"Current voice name: {current_voice_name}")
    
    def listen_for_speech(self, timeout=10):
        """Listen for user speech input with improved error handling"""
        if not self.microphone or not self.recognizer:
            logger.error("Microphone or recognizer not available")
            return None
            
        try:
            # Update visualizer status
            if VISUALIZER_AVAILABLE:
                set_listening(True)
                set_action("🎤 Listening for voice input...")
            
            with self.microphone as source:
                # Adaptive timeout based on conversation flow
                effective_timeout = min(timeout, 15)  # Cap at 15 seconds
                
                logger.info("Listening for speech...")
                
                # Listen with optimized settings
                audio = self.recognizer.listen(
                    source, 
                    timeout=effective_timeout, 
                    phrase_time_limit=12  # Allow longer phrases
                )
                
                # Try multiple recognition services for better accuracy
                text = None
                
                # Primary: Google (most accurate)
                try:
                    text = self.recognizer.recognize_google(audio, language='en-US')
                    logger.info(f"Recognized speech (Google): {text}")
                except sr.UnknownValueError:
                    # Fallback: Sphinx (offline)
                    try:
                        text = self.recognizer.recognize_sphinx(audio)
                        logger.info(f"Recognized speech (Sphinx): {text}")
                    except:
                        pass
                except sr.RequestError:
                    # Fallback: Sphinx (offline)
                    try:
                        text = self.recognizer.recognize_sphinx(audio)
                        logger.info(f"Recognized speech (Sphinx fallback): {text}")
                    except:
                        pass
                
                # Update visualizer status
                if VISUALIZER_AVAILABLE:
                    set_listening(False)
                    if text:
                        set_action(f"👤 User said: {text[:50]}...")
                    else:
                        set_action("❌ Could not understand speech")
                
                return text.lower().strip() if text else None
                
        except sr.WaitTimeoutError:
            logger.debug("Speech recognition timeout - no speech detected")
            if VISUALIZER_AVAILABLE:
                set_listening(False)
                set_action("⏰ Listening timeout - no speech detected")
            return None
        except sr.UnknownValueError:
            logger.warning("Could not understand audio - speech unclear")
            if VISUALIZER_AVAILABLE:
                set_listening(False)
                set_action("❌ Could not understand audio")
            return None
        except sr.RequestError as e:
            logger.error(f"Speech recognition service error: {e}")
            if VISUALIZER_AVAILABLE:
                set_listening(False)
                set_action(f"❌ Speech service error: {e}")
            return None
        except Exception as e:
            logger.error(f"Unexpected speech recognition error: {e}")
            return None
    
    def chat_with_gpt(self, user_input: str) -> str:
        """Send user input to GPT and get response"""
        try:
            # Add to conversation history
            self.conversation_history.append({
                "timestamp": datetime.datetime.now().isoformat(),
                "user": self.current_user,
                "input": user_input,
                "type": "user"
            })
            
            # Prepare context with memory
            context = self.build_context_from_memory()
            
            # Create system message with context
            system_message = f"""You are an advanced AI assistant with access to system commands and evolving memory. 
            Current user: {self.current_user}
            Context from memory: {context}
            
            You can execute system commands when requested. Be helpful, remember previous conversations, 
            and adapt to the user's preferences."""
            
            # Try new OpenAI API first
            try:
                import openai
                
                # Get API key from environment or config
                api_key = openai.api_key or os.getenv('OPENAI_API_KEY')
                if not api_key:
                    raise Exception("OpenAI API key not found")
                
                # Check if it's a Horizon Beta key and set appropriate base URL
                if api_key.startswith("sk-or-v1-"):
                    # Horizon Beta API endpoint
                    client = openai.OpenAI(
                        api_key=api_key,
                        base_url="https://openrouter.ai/api/v1"
                    )
                else:
                    # Standard OpenAI API
                    client = openai.OpenAI(api_key=api_key)
                
                response = client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {"role": "system", "content": system_message},
                        {"role": "user", "content": user_input}
                    ],
                    max_tokens=500,
                    temperature=0.7
                )
                
                gpt_response = response.choices[0].message.content
                
            except Exception as new_api_error:
                logger.warning(f"OpenAI API failed: {new_api_error}")
                # Fallback to offline responses
                return self.chat_without_api(user_input)
            
            # Add response to conversation history
            self.conversation_history.append({
                "timestamp": datetime.datetime.now().isoformat(),
                "user": self.current_user,
                "response": gpt_response,
                "type": "assistant"
            })
            
            # Update memory based on interaction
            self.update_memory(user_input, gpt_response)
            
            return gpt_response
            
        except Exception as e:
            logger.error(f"GPT chat error: {e}")
            return self.chat_without_api(user_input)
    
    def chat_without_api(self, user_input: str) -> str:
        """Fallback chat responses when API is not available"""
        user_input = user_input.lower().strip()
        
        # Simple responses based on keywords
        if any(word in user_input for word in ['hello', 'hi', 'hey']):
            return "Hello! How can I help you today? (Note: Running in offline mode)"
        
        elif any(word in user_input for word in ['how are you', 'how do you do']):
            return "I'm doing well, thank you for asking! I'm here to help you. Currently running in offline mode due to API limitations."
        
        elif any(word in user_input for word in ['what can you do', 'help', 'capabilities']):
            return "I can chat with you, speak responses aloud, and help with basic questions. I'm currently running in offline mode."
        
        elif any(word in user_input for word in ['time', 'what time']):
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            return f"The current time is {current_time}."
        
        elif any(word in user_input for word in ['date', 'what date']):
            current_date = datetime.datetime.now().strftime("%A, %B %d, %Y")
            return f"Today is {current_date}."
        
        else:
            return "I understand. I'm currently running in offline mode due to API quota limits. You can still chat with me using basic responses!"
    
    def build_context_from_memory(self) -> str:
        """Build context string from memory for GPT"""
        context_parts = []
        
        # Add user preferences
        if self.current_user in self.user_preferences:
            prefs = self.user_preferences[self.current_user]
            context_parts.append(f"User preferences: {prefs}")
        
        # Add recent conversation snippets
        recent_conversations = self.conversation_history[-5:]
        if recent_conversations:
            context_parts.append("Recent conversation context:")
            for conv in recent_conversations:
                if conv.get("type") == "user":
                    context_parts.append(f"User said: {conv.get('input', '')}")
                elif conv.get("type") == "assistant":
                    context_parts.append(f"Assistant said: {conv.get('response', '')}")
        
        return " | ".join(context_parts)
    
    def update_memory(self, user_input: str, assistant_response: str):
        """Update the evolving memory system"""
        # Update user preferences based on patterns
        if self.current_user not in self.user_preferences:
            self.user_preferences[self.current_user] = {}
        
        # Simple pattern recognition for preferences
        if "i like" in user_input.lower():
            preference = user_input.lower().replace("i like", "").strip()
            if "likes" not in self.user_preferences[self.current_user]:
                self.user_preferences[self.current_user]["likes"] = []
            self.user_preferences[self.current_user]["likes"].append(preference)
        
        if "i don't like" in user_input.lower() or "i hate" in user_input.lower():
            dislike = user_input.lower().replace("i don't like", "").replace("i hate", "").strip()
            if "dislikes" not in self.user_preferences[self.current_user]:
                self.user_preferences[self.current_user]["dislikes"] = []
            self.user_preferences[self.current_user]["dislikes"].append(dislike)
        
        # Learn command patterns
        if any(cmd in user_input.lower() for cmd in ["run", "execute", "command", "system"]):
            if "command_patterns" not in self.learned_patterns:
                self.learned_patterns["command_patterns"] = []
            self.learned_patterns["command_patterns"].append(user_input)
        
        # Save memory periodically
        if len(self.conversation_history) % 10 == 0:
            self.save_memory()
    
    def execute_pc_control_command(self, voice_input: str) -> str:
        """Execute PC control commands based on voice input"""
        voice_input = voice_input.lower().strip()
        logger.info(f"Processing PC control command: {voice_input}")
        
        try:
            # Volume Control with humor
            if "volume" in voice_input:
                if "up" in voice_input or "increase" in voice_input:
                    try:
                        # Method 1: Direct Windows API approach (most reliable)
                        try:
                            import win32api, win32con
                            # Send VK_VOLUME_UP key
                            win32api.keybd_event(0xAF, 0, 0, 0)  # Key down
                            win32api.keybd_event(0xAF, 0, win32con.KEYEVENTF_KEYUP, 0)  # Key up
                            
                            funny_volume_up = [
                                "Volume cranked up! Your neighbors might hate me, but your ears will thank me!",
                                "Volume boosted! Now you can ignore people even more effectively!",
                                "Turning it up to 11! Well, technically just a bit louder, but who's counting?",
                                "Volume increased! Because sometimes you need to drown out the sound of your own thoughts!",
                                "Louder it is! Perfect for pretending you can't hear household chores being mentioned!"
                            ]
                            return random.choice(funny_volume_up)
                        except:
                            # Method 2: nircmd fallback
                            try:
                                subprocess.run("nircmd.exe changesysvolume 5000", shell=True, capture_output=True, timeout=3)
                                return "Volume turned up! 🔊"
                            except:
                                # Method 3: PowerShell alternative using direct key codes
                                ps_cmd = """
                                Add-Type -TypeDefinition '
                                using System;
                                using System.Runtime.InteropServices;
                                public class VolumeControl {
                                    [DllImport("user32.dll")] 
                                    public static extern void keybd_event(byte bVk, byte bScan, uint dwFlags, uint dwExtraInfo);
                                    public static void VolumeUp() { 
                                        keybd_event(0xAF, 0, 0, 0); 
                                        keybd_event(0xAF, 0, 2, 0); 
                                    }
                                }'
                                [VolumeControl]::VolumeUp()
                                """
                                subprocess.run(["powershell", "-Command", ps_cmd], capture_output=True, timeout=5)
                                return "Volume turned up! 🔊"
                    except:
                        return "Volume control not available - please adjust manually with volume keys 🔊"
                        
                elif "down" in voice_input or "decrease" in voice_input:
                    try:
                        # Method 1: Direct Windows API approach (most reliable)
                        try:
                            import win32api, win32con
                            # Send VK_VOLUME_DOWN key
                            win32api.keybd_event(0xAE, 0, 0, 0)  # Key down
                            win32api.keybd_event(0xAE, 0, win32con.KEYEVENTF_KEYUP, 0)  # Key up
                            
                            funny_volume_down = [
                                "Volume lowered! Your ears and your neighbors thank me!",
                                "Turning it down! Because sometimes we need to hear our own thoughts... unfortunately.",
                                "Volume decreased! Perfect for when you want to eavesdrop on conversations!",
                                "Quieter now! Ideal for pretending to pay attention to important calls!",
                                "Volume down! Your pets will stop giving you judgmental looks now!"
                            ]
                            return random.choice(funny_volume_down)
                        except:
                            # Method 2: nircmd fallback
                            try:
                                subprocess.run("nircmd.exe changesysvolume -5000", shell=True, capture_output=True, timeout=3)
                                return "Volume turned down! 🔉"
                            except:
                                # Method 3: PowerShell alternative using direct key codes
                                ps_cmd = """
                                Add-Type -TypeDefinition '
                                using System;
                                using System.Runtime.InteropServices;
                                public class VolumeControl {
                                    [DllImport("user32.dll")] 
                                    public static extern void keybd_event(byte bVk, byte bScan, uint dwFlags, uint dwExtraInfo);
                                    public static void VolumeDown() { 
                                        keybd_event(0xAE, 0, 0, 0); 
                                        keybd_event(0xAE, 0, 2, 0); 
                                    }
                                }'
                                [VolumeControl]::VolumeDown()
                                """
                                subprocess.run(["powershell", "-Command", ps_cmd], capture_output=True, timeout=5)
                                return "Volume turned down! 🔉"
                    except:
                        return "Volume control not available - please adjust manually with volume keys 🔉"
                        
                elif "mute" in voice_input:
                    try:
                        # Method 1: Direct Windows API approach (most reliable)
                        try:
                            import win32api, win32con
                            # Send VK_VOLUME_MUTE key
                            win32api.keybd_event(0xAD, 0, 0, 0)  # Key down
                            win32api.keybd_event(0xAD, 0, win32con.KEYEVENTF_KEYUP, 0)  # Key up
                            
                            funny_mute = [
                                "Muted! Now you can pretend to listen while actually planning your lunch!",
                                "Silence is golden! Unlike this computer, which is more like aluminum!",
                                "Mute toggled! Perfect for when your boss calls during your 'lunch break'!",
                                "Audio muted! Time to practice your lip-reading skills!",
                                "Shh! Your computer is now as quiet as a mouse... with laryngitis!"
                            ]
                            return random.choice(funny_mute)
                        except:
                            # Method 2: nircmd fallback
                            try:
                                subprocess.run("nircmd.exe mutesysvolume 2", shell=True, capture_output=True, timeout=3)
                                return "Volume muted/unmuted! 🔇"
                            except:
                                # Method 3: PowerShell alternative using direct key codes
                                ps_cmd = """
                                Add-Type -TypeDefinition '
                                using System;
                                using System.Runtime.InteropServices;
                                public class VolumeControl {
                                    [DllImport("user32.dll")] 
                                    public static extern void keybd_event(byte bVk, byte bScan, uint dwFlags, uint dwExtraInfo);
                                    public static void VolumeMute() { 
                                        keybd_event(0xAD, 0, 0, 0); 
                                        keybd_event(0xAD, 0, 2, 0); 
                                    }
                                }'
                                [VolumeControl]::VolumeMute()
                                """
                                subprocess.run(["powershell", "-Command", ps_cmd], capture_output=True, timeout=5)
                                return "Volume muted/unmuted! 🔇"
                    except:
                        return "Mute control not available - please mute manually 🔇"
                elif any(num in voice_input for num in ["0", "10", "20", "30", "40", "50", "60", "70", "80", "90", "100"]):
                    # Extract volume level - this is complex to implement properly, so provide feedback
                    for num in ["100", "90", "80", "70", "60", "50", "40", "30", "20", "10", "0"]:
                        if num in voice_input:
                            if num == "100":
                                return f"To set volume to {num}%, please use your volume keys or system settings! That's maximum power!"
                            elif num == "0":
                                return f"To set volume to {num}%, please use your volume keys or system settings! Complete silence mode!"
                            else:
                                return f"To set volume to {num}%, please use your volume keys or system settings! Perfect audio level!"
            
            # Application Control - COMPREHENSIVE OPENING
            elif "open" in voice_input:
                if "notepad" in voice_input:
                    subprocess.Popen("notepad.exe")
                    funny_notepad = [
                        "Notepad opened! Ready to write the next great American novel... or grocery lists!",
                        "Notepad launched! Perfect for when you need to look busy but actually write poems!",
                        "Notepad activated! Time to unleash your inner Shakespeare... or just jot down passwords!",
                        "Notepad ready! The most reliable text editor since... well, since forever!"
                    ]
                    return random.choice(funny_notepad)
                elif "calculator" in voice_input or "calc" in voice_input:
                    subprocess.Popen("calc.exe")
                    funny_calc = [
                        "Calculator opened! Ready to help you figure out if you can afford that coffee!",
                        "Calculator launched! Perfect for pretending you're doing important math!",
                        "Calculator activated! Time to calculate how many hours until the weekend!",
                        "Calculator ready! Because mental math is so last century!"
                    ]
                    return random.choice(funny_calc)
                elif "browser" in voice_input or "chrome" in voice_input:
                    # Handle both "open chrome" and "open tab in chrome" commands
                    if "tab" in voice_input:
                        # If Chrome is already running, open new tab
                        try:
                            # First try to open new tab in existing Chrome
                            subprocess.run(["powershell", "-Command", 
                                           "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('^t')"], 
                                          capture_output=True)
                            return "New tab opened in Chrome! 🌐"
                        except:
                            pass  # Fall through to opening Chrome
                    
                    # Try multiple ways to open Chrome
                    chrome_paths = [
                        "chrome.exe",
                        "google-chrome",
                        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
                        r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe"
                    ]
                    
                    for chrome_path in chrome_paths:
                        try:
                            if chrome_path.startswith('%'):
                                # Expand environment variables
                                expanded_path = os.path.expandvars(chrome_path)
                                subprocess.Popen([expanded_path])
                            else:
                                subprocess.Popen([chrome_path])
                            
                            if "tab" in voice_input:
                                return "Chrome opened with new tab! Time to browse the endless internet! 🌐"
                            else:
                                return "Chrome browser opened! Time to open 47 tabs and wonder why your computer is slow!"
                        except:
                            continue
                    
                    # If Chrome fails, try Edge
                    try:
                        subprocess.Popen("msedge.exe")
                        return "Edge browser opened! Microsoft's attempt at making you forget about Internet Explorer!"
                    except:
                        return "No browser found! It's like the internet doesn't want to be browsed today!"
                elif "edge" in voice_input:
                    subprocess.Popen("msedge.exe")
                    return "Microsoft Edge opened! The browser that keeps asking if you want to import from Chrome!"
                elif "firefox" in voice_input:
                    subprocess.Popen("firefox.exe")
                    return "Firefox opened! The browser that's like that reliable friend who never lets you down!"
                elif "explorer" in voice_input or "files" in voice_input:
                    subprocess.Popen("explorer.exe")
                    funny_explorer = [
                        "File Explorer opened! Ready to help you find that file you saved 'somewhere'!",
                        "Explorer launched! Time to organize those 500 files on your desktop!",
                        "File Explorer ready! Perfect for finding files you forgot you had!",
                        "Explorer activated! Your digital filing cabinet awaits!"
                    ]
                    return random.choice(funny_explorer)
                elif "task manager" in voice_input or "taskmgr" in voice_input:
                    subprocess.Popen("taskmgr.exe")
                    return "Task Manager opened! Time to see which program is hogging all the memory... again!"
                elif "control panel" in voice_input or "control" in voice_input:
                    subprocess.Popen("control.exe")
                    return "Control Panel opened! Welcome to Windows' most confusing maze of settings!"
                elif "cmd" in voice_input or "terminal" in voice_input:
                    subprocess.Popen("cmd.exe")
                    return "Command Prompt opened! Now you can feel like a hacker in a 90s movie!"
                elif "powershell" in voice_input:
                    subprocess.Popen("powershell.exe")
                    return "PowerShell opened! Like Command Prompt, but with superpowers and attitude!"
                    
                # Advanced Bluetooth Control
                elif "bluetooth" in voice_input:
                    return self.handle_bluetooth_commands(voice_input)
                    
                # Advanced VS Code Integration
                elif ("vs code" in voice_input or "visual studio code" in voice_input or 
                      "vscode" in voice_input or "code editor" in voice_input):
                    return self.handle_vscode_commands(voice_input)
                    
                # Advanced Development Environment Commands
                elif any(dev_cmd in voice_input for dev_cmd in ["write code", "create script", "make program", "code", "python script"]):
                    return self.handle_coding_commands(voice_input)
                    
                # System Cleanup Commands
                elif any(cleanup_cmd in voice_input for cleanup_cmd in ["clean system", "delete temp", "cleanup", "clear cache", "delete temporary", "system cleanup"]):
                    return self.handle_system_cleanup(voice_input)
                    
                # Real-time News Commands
                elif any(news_cmd in voice_input for news_cmd in ["news", "headlines", "latest news", "breaking news", "world news", "tech news", "sports news"]):
                    return self.handle_news_commands(voice_input)
                    
                elif "paint" in voice_input:
                    subprocess.Popen("mspaint.exe")
                    return "Paint opened"
                elif "wordpad" in voice_input:
                    subprocess.Popen("wordpad.exe")
                    return "WordPad opened"
                elif "settings" in voice_input:
                    subprocess.Popen("ms-settings:")
                    return "Windows Settings opened"
                elif "device manager" in voice_input or "devices" in voice_input:
                    subprocess.Popen("devmgmt.msc")
                    return "Device Manager opened"
                elif "disk management" in voice_input or "disks" in voice_input:
                    subprocess.Popen("diskmgmt.msc")
                    return "Disk Management opened"
                elif "event viewer" in voice_input or "events" in voice_input:
                    subprocess.Popen("eventvwr.msc")
                    return "Event Viewer opened"
                elif "services" in voice_input:
                    subprocess.Popen("services.msc")
                    return "Services opened"
                elif "registry editor" in voice_input or "registry" in voice_input:
                    subprocess.Popen("regedit.exe")
                    return "Registry Editor opened"
                elif "system information" in voice_input or "sysinfo" in voice_input:
                    subprocess.Popen("msinfo32.exe")
                    return "System Information opened"
                elif "performance monitor" in voice_input or "perfmon" in voice_input:
                    subprocess.Popen("perfmon.exe")
                    return "Performance Monitor opened"
                elif "resource monitor" in voice_input or "resources" in voice_input:
                    subprocess.Popen("resmon.exe")
                    return "Resource Monitor opened"
                elif "computer management" in voice_input or "management" in voice_input:
                    subprocess.Popen("compmgmt.msc")
                    return "Computer Management opened"
                elif "group policy" in voice_input or "policy" in voice_input:
                    subprocess.Popen("gpedit.msc")
                    return "Group Policy Editor opened"
                elif "local users" in voice_input or "users" in voice_input:
                    subprocess.Popen("lusrmgr.msc")
                    return "Local Users and Groups opened"
                elif "network connections" in voice_input or "network" in voice_input:
                    subprocess.Popen("ncpa.cpl")
                    return "Network Connections opened"
                elif "sound" in voice_input:
                    subprocess.Popen("mmsys.cpl")
                    return "Sound settings opened"
                elif "display" in voice_input:
                    subprocess.Popen("desk.cpl")
                    return "Display settings opened"
                elif "programs" in voice_input or "uninstall" in voice_input:
                    subprocess.Popen("appwiz.cpl")
                    return "Programs and Features opened"
                elif "security" in voice_input or "defender" in voice_input:
                    subprocess.Popen("windowsdefender:")
                    return "Windows Security opened"
                elif "snipping tool" in voice_input or "screenshot" in voice_input:
                    subprocess.Popen("snippingtool.exe")
                    return "Snipping Tool opened"
                elif "character map" in voice_input or "charmap" in voice_input:
                    subprocess.Popen("charmap.exe")
                    return "Character Map opened"
                elif "disk cleanup" in voice_input or "cleanup" in voice_input:
                    subprocess.Popen("cleanmgr.exe")
                    return "Disk Cleanup opened"
                elif "system restore" in voice_input or "restore" in voice_input:
                    subprocess.Popen("rstrui.exe")
                    return "System Restore opened"
                elif "windows update" in voice_input or "update" in voice_input:
                    subprocess.Popen("ms-settings:windowsupdate")
                    return "Windows Update opened"
                elif "bluetooth" in voice_input:
                    subprocess.Popen("ms-settings:bluetooth")
                    return "Bluetooth settings opened"
                elif "wifi" in voice_input:
                    subprocess.Popen("ms-settings:network-wifi")
                    return "WiFi settings opened"
                elif "privacy" in voice_input:
                    subprocess.Popen("ms-settings:privacy")
                    return "Privacy settings opened"
                elif "storage" in voice_input:
                    subprocess.Popen("ms-settings:storagesense")
                    return "Storage settings opened"
                elif "backup" in voice_input:
                    subprocess.Popen("ms-settings:backup")
                    return "Backup settings opened"
                elif "startup" in voice_input:
                    subprocess.Popen("ms-settings:startupapps")
                    return "Startup apps opened"
                elif "clipboard" in voice_input:
                    subprocess.Popen("ms-settings:clipboard")
                    return "Clipboard settings opened"
                elif "focus assist" in voice_input or "focus" in voice_input:
                    subprocess.Popen("ms-settings:quiethours")
                    return "Focus Assist opened"
                elif "night light" in voice_input:
                    subprocess.Popen("ms-settings:display")
                    return "Display settings (Night Light) opened"
                elif "magnifier" in voice_input:
                    subprocess.Popen("magnify.exe")
                    return "Magnifier opened"
                elif "narrator" in voice_input:
                    subprocess.Popen("narrator.exe")
                    return "Narrator opened"
                elif "keyboard" in voice_input or "osk" in voice_input:
                    subprocess.Popen("osk.exe")
                    return "On-Screen Keyboard opened"
                elif "sticky notes" in voice_input or "notes" in voice_input:
                    subprocess.Popen("stikynot.exe")
                    return "Sticky Notes opened"
                elif "game bar" in voice_input or "xbox bar" in voice_input:
                    os.system("start ms-gamebar:")
                    return "Xbox Game Bar opened"
                elif "xbox" in voice_input:
                    subprocess.Popen("start ms-windows-store://pdp/?productid=9WZDNCRFJ3TJ", shell=True)
                    return "Xbox app opened"
                elif "store" in voice_input:
                    subprocess.Popen("ms-windows-store:")
                    return "Microsoft Store opened"
                elif "mail" in voice_input:
                    subprocess.Popen("outlookmail:")
                    return "Mail app opened"
                elif "calendar" in voice_input:
                    subprocess.Popen("outlookcal:")
                    return "Calendar app opened"
                elif "photos" in voice_input:
                    subprocess.Popen("ms-photos:")
                    return "Photos app opened"
                elif "movies" in voice_input or "tv" in voice_input:
                    subprocess.Popen("mswindowsvideo:")
                    return "Movies & TV opened"
                elif "youtube" in voice_input:
                    return self.handle_youtube_control(voice_input)
                elif "spotify" in voice_input:
                    return self.handle_spotify_control(voice_input)
                elif "youtube" in voice_input:
                    return self.handle_youtube_control(voice_input)
                elif "music" in voice_input:
                    try:
                        # Try Groove Music app
                        subprocess.Popen("mswindowsmusic:")
                        return "Music app opened"
                    except:
                        # Fallback to Spotify
                        try:
                            subprocess.Popen("spotify.exe")
                            return "Spotify opened"
                        except:
                            subprocess.Popen(["start", "https://open.spotify.com"], shell=True)
                            return "Music web player opened"
                elif "netflix" in voice_input:
                    try:
                        # Try Netflix app
                        subprocess.Popen("start ms-windows-store://pdp/?productid=9WZDNCRFJ3TJ", shell=True)
                        return "Netflix app opened"
                    except:
                        # Fallback to web version
                        subprocess.Popen(["start", "https://www.netflix.com"], shell=True)
                        return "Netflix website opened"
                elif "discord" in voice_input:
                    try:
                        subprocess.Popen("discord.exe")
                        return "Discord opened"
                    except:
                        subprocess.Popen(["start", "https://discord.com/app"], shell=True)
                        return "Discord web version opened"
                elif "zoom" in voice_input:
                    try:
                        subprocess.Popen("zoom.exe")
                        return "Zoom opened"
                    except:
                        subprocess.Popen(["start", "https://zoom.us/join"], shell=True)
                        return "Zoom web version opened"
                elif "whatsapp" in voice_input:
                    try:
                        subprocess.Popen("start ms-windows-store://pdp/?productid=9NKSQGP7F2NH", shell=True)
                        return "WhatsApp app opened"
                    except:
                        subprocess.Popen(["start", "https://web.whatsapp.com"], shell=True)
                        return "WhatsApp web opened"
                elif "music" in voice_input:
                    subprocess.Popen("mswindowsmusic:")
                    return "Groove Music opened"
                elif "weather" in voice_input:
                    subprocess.Popen("msnweather:")
                    return "Weather app opened"
                elif "news" in voice_input:
                    subprocess.Popen("bingnews:")
                    return "News app opened"
                elif "maps" in voice_input:
                    subprocess.Popen("bingmaps:")
                    return "Maps app opened"
                elif "cortana" in voice_input:
                    subprocess.Popen("ms-cortana:")
                    return "Cortana opened"
                elif "voice recorder" in voice_input or "recorder" in voice_input:
                    subprocess.Popen("ms-callrecording:")
                    return "Voice Recorder opened"
                elif "alarm" in voice_input or "clock" in voice_input:
                    subprocess.Popen("ms-clock:")
                    return "Alarms & Clock opened"
                elif "camera" in voice_input:
                    try:
                        # Try multiple ways to open camera
                        try:
                            subprocess.Popen("microsoft.windows.camera:")
                            return "Windows Camera app opened! 📸 Say cheese!"
                        except:
                            # Alternative: Use start command
                            subprocess.run("start microsoft.windows.camera:", shell=True)
                            return "Camera opened! 📸 Ready for your close-up!"
                    except Exception as e:
                        return f"Camera opening failed: {str(e)} - Try opening manually from Start menu"
                elif "whiteboard" in voice_input:
                    subprocess.Popen("ms-whiteboard:")
                    return "Microsoft Whiteboard opened"
                elif "teams" in voice_input:
                    subprocess.Popen("msteams:")
                    return "Microsoft Teams opened"
                elif "skype" in voice_input:
                    subprocess.Popen("skype:")
                    return "Skype opened"
                elif "onedrive" in voice_input:
                    subprocess.Popen("onedrive.exe")
                    return "OneDrive opened"
                else:
                    return "Please specify which application to open (e.g., 'open notepad', 'open calculator', 'open browser')"
            
            # Simple Close Commands (for "close spotify", "close chrome", etc.)
            elif "close" in voice_input:
                if "spotify" in voice_input:
                    try:
                        subprocess.run("taskkill /f /im Spotify.exe", shell=True, capture_output=True)
                        return "Spotify closed! 🎵 The music has stopped, but the memories remain!"
                    except Exception as e:
                        return f"Error closing Spotify: {str(e)}"
                elif "chrome" in voice_input:
                    try:
                        subprocess.run("taskkill /f /im chrome.exe", shell=True, capture_output=True)
                        return "Chrome closed! 🌐 Back to reality!"
                    except Exception as e:
                        return f"Error closing Chrome: {str(e)}"
                elif "youtube" in voice_input:
                    try:
                        # YouTube is usually in browser, so close active browser tab
                        import win32api, win32con
                        win32api.keybd_event(win32con.VK_CONTROL, 0, 0, 0)
                        win32api.keybd_event(ord('W'), 0, 0, 0)
                        win32api.keybd_event(ord('W'), 0, win32con.KEYEVENTF_KEYUP, 0)
                        win32api.keybd_event(win32con.VK_CONTROL, 0, win32con.KEYEVENTF_KEYUP, 0)
                        return "YouTube tab closed! 📺 Back to productivity!"
                    except Exception as e:
                        return f"Error closing YouTube tab: {str(e)}"
            
            # Close Applications - COMPREHENSIVE CLOSING
            elif "close" in voice_input and ("app" in voice_input or "application" in voice_input or "program" in voice_input or "browser" in voice_input or "chrome" in voice_input or "notepad" in voice_input or "calculator" in voice_input or "window" in voice_input or "everything" in voice_input or "file" in voice_input or "folder" in voice_input or "powershell" in voice_input or "explorer" in voice_input or "spotify" in voice_input or "youtube" in voice_input or "music" in voice_input):
                if "chrome" in voice_input or ("browser" in voice_input and "chrome" in voice_input):
                    try:
                        subprocess.run("taskkill /f /im chrome.exe", shell=True, capture_output=True)
                        return "Chrome browser closed"
                    except Exception as e:
                        return f"Error closing Chrome: {str(e)}"
                elif "edge" in voice_input:
                    try:
                        subprocess.run("taskkill /f /im msedge.exe", shell=True, capture_output=True)
                        return "Microsoft Edge closed"
                    except Exception as e:
                        return f"Error closing Edge: {str(e)}"
                elif "firefox" in voice_input:
                    try:
                        subprocess.run("taskkill /f /im firefox.exe", shell=True, capture_output=True)
                        return "Firefox closed"
                    except Exception as e:
                        return f"Error closing Firefox: {str(e)}"
                elif "notepad" in voice_input:
                    try:
                        subprocess.run("taskkill /f /im notepad.exe", shell=True, capture_output=True)
                        return "Notepad closed"
                    except Exception as e:
                        return f"Error closing Notepad: {str(e)}"
                elif "calculator" in voice_input or "calc" in voice_input:
                    try:
                        subprocess.run("taskkill /f /im Calculator.exe", shell=True, capture_output=True)
                        subprocess.run("taskkill /f /im calc.exe", shell=True, capture_output=True)
                        return "Calculator closed"
                    except Exception as e:
                        return f"Error closing Calculator: {str(e)}"
                elif "paint" in voice_input:
                    try:
                        subprocess.run("taskkill /f /im mspaint.exe", shell=True, capture_output=True)
                        return "Paint closed"
                    except Exception as e:
                        return f"Error closing Paint: {str(e)}"
                elif "wordpad" in voice_input:
                    try:
                        subprocess.run("taskkill /f /im wordpad.exe", shell=True, capture_output=True)
                        return "WordPad closed"
                    except Exception as e:
                        return f"Error closing WordPad: {str(e)}"
                elif "task manager" in voice_input:
                    try:
                        subprocess.run("taskkill /f /im taskmgr.exe", shell=True, capture_output=True)
                        return "Task Manager closed"
                    except Exception as e:
                        return f"Error closing Task Manager: {str(e)}"
                elif "file explorer" in voice_input or "explorer" in voice_input or ("file" in voice_input and "folder" in voice_input):
                    try:
                        subprocess.run("taskkill /f /im explorer.exe", shell=True, capture_output=True)
                        subprocess.Popen("explorer.exe")  # Restart explorer for desktop
                        return "File Explorer windows closed and desktop restarted"
                    except Exception as e:
                        return f"Error closing File Explorer: {str(e)}"
                elif "cmd" in voice_input or "command prompt" in voice_input:
                    try:
                        subprocess.run("taskkill /f /im cmd.exe", shell=True, capture_output=True)
                        return "Command Prompt closed"
                    except Exception as e:
                        return f"Error closing Command Prompt: {str(e)}"
                elif "powershell" in voice_input or ("windows" in voice_input and "powershell" in voice_input):
                    try:
                        subprocess.run("taskkill /f /im powershell.exe", shell=True, capture_output=True)
                        subprocess.run("taskkill /f /im pwsh.exe", shell=True, capture_output=True)  # PowerShell Core
                        return "PowerShell closed"
                    except Exception as e:
                        return f"Error closing PowerShell: {str(e)}"
                elif "snipping tool" in voice_input:
                    try:
                        subprocess.run("taskkill /f /im SnippingTool.exe", shell=True, capture_output=True)
                        return "Snipping Tool closed"
                    except Exception as e:
                        return f"Error closing Snipping Tool: {str(e)}"
                elif "character map" in voice_input or "charmap" in voice_input:
                    try:
                        subprocess.run("taskkill /f /im charmap.exe", shell=True, capture_output=True)
                        return "Character Map closed"
                    except Exception as e:
                        return f"Error closing Character Map: {str(e)}"
                elif "spotify" in voice_input:
                    try:
                        subprocess.run("taskkill /f /im Spotify.exe", shell=True, capture_output=True)
                        return "Spotify closed! 🎵 The music has stopped, but the memories remain!"
                    except Exception as e:
                        return f"Error closing Spotify: {str(e)}"
                elif "magnifier" in voice_input:
                    try:
                        subprocess.run("taskkill /f /im Magnify.exe", shell=True, capture_output=True)
                        return "Magnifier closed"
                    except Exception as e:
                        return f"Error closing Magnifier: {str(e)}"
                elif "narrator" in voice_input:
                    try:
                        subprocess.run("taskkill /f /im Narrator.exe", shell=True, capture_output=True)
                        return "Narrator closed"
                    except Exception as e:
                        return f"Error closing Narrator: {str(e)}"
                elif "on screen keyboard" in voice_input or "osk" in voice_input:
                    try:
                        subprocess.run("taskkill /f /im osk.exe", shell=True, capture_output=True)
                        return "On-Screen Keyboard closed"
                    except Exception as e:
                        return f"Error closing On-Screen Keyboard: {str(e)}"
                elif "sticky notes" in voice_input:
                    try:
                        subprocess.run("taskkill /f /im StikyNot.exe", shell=True, capture_output=True)
                        return "Sticky Notes closed"
                    except Exception as e:
                        return f"Error closing Sticky Notes: {str(e)}"
                elif "microsoft store" in voice_input or "store" in voice_input:
                    try:
                        subprocess.run("taskkill /f /im WinStore.App.exe", shell=True, capture_output=True)
                        return "Microsoft Store closed"
                    except Exception as e:
                        return f"Error closing Microsoft Store: {str(e)}"
                elif "mail" in voice_input and "app" in voice_input:
                    try:
                        subprocess.run("taskkill /f /im HxOutlook.exe", shell=True, capture_output=True)
                        return "Mail app closed"
                    except Exception as e:
                        return f"Error closing Mail app: {str(e)}"
                elif "photos" in voice_input and "app" in voice_input:
                    try:
                        subprocess.run("taskkill /f /im Microsoft.Photos.exe", shell=True, capture_output=True)
                        return "Photos app closed"
                    except Exception as e:
                        return f"Error closing Photos app: {str(e)}"
                elif "movies" in voice_input or "tv" in voice_input:
                    try:
                        subprocess.run("taskkill /f /im Video.UI.exe", shell=True, capture_output=True)
                        return "Movies & TV closed"
                    except Exception as e:
                        return f"Error closing Movies & TV: {str(e)}"
                elif "music" in voice_input and "app" in voice_input:
                    try:
                        subprocess.run("taskkill /f /im Music.UI.exe", shell=True, capture_output=True)
                        return "Groove Music closed"
                    except Exception as e:
                        return f"Error closing Groove Music: {str(e)}"
                elif "weather" in voice_input and "app" in voice_input:
                    try:
                        subprocess.run("taskkill /f /im Microsoft.Msn.Weather.exe", shell=True, capture_output=True)
                        return "Weather app closed"
                    except Exception as e:
                        return f"Error closing Weather app: {str(e)}"
                elif "news" in voice_input and "app" in voice_input:
                    try:
                        subprocess.run("taskkill /f /im Microsoft.Msn.News.exe", shell=True, capture_output=True)
                        return "News app closed"
                    except Exception as e:
                        return f"Error closing News app: {str(e)}"
                elif "maps" in voice_input and "app" in voice_input:
                    try:
                        subprocess.run("taskkill /f /im Maps.exe", shell=True, capture_output=True)
                        return "Maps app closed"
                    except Exception as e:
                        return f"Error closing Maps app: {str(e)}"
                elif "teams" in voice_input:
                    try:
                        subprocess.run("taskkill /f /im Teams.exe", shell=True, capture_output=True)
                        subprocess.run("taskkill /f /im ms-teams.exe", shell=True, capture_output=True)
                        return "Microsoft Teams closed"
                    except Exception as e:
                        return f"Error closing Teams: {str(e)}"
                elif "skype" in voice_input:
                    try:
                        subprocess.run("taskkill /f /im Skype.exe", shell=True, capture_output=True)
                        return "Skype closed"
                    except Exception as e:
                        return f"Error closing Skype: {str(e)}"
                elif "onedrive" in voice_input:
                    try:
                        subprocess.run("taskkill /f /im OneDrive.exe", shell=True, capture_output=True)
                        return "OneDrive closed"
                    except Exception as e:
                        return f"Error closing OneDrive: {str(e)}"
                elif "everything" in voice_input or ("all" in voice_input and ("apps" in voice_input or "applications" in voice_input or "programs" in voice_input)):
                    try:
                        # Close common applications but avoid system processes
                        apps_to_close = [
                            "chrome.exe", "msedge.exe", "firefox.exe", "notepad.exe", "calc.exe", "Calculator.exe",
                            "mspaint.exe", "wordpad.exe", "taskmgr.exe", "cmd.exe", "powershell.exe", "pwsh.exe",
                            "SnippingTool.exe", "charmap.exe", "Magnify.exe", "Narrator.exe", "osk.exe", "StikyNot.exe",
                            "WinStore.App.exe", "HxOutlook.exe", "Microsoft.Photos.exe", "Video.UI.exe", "Music.UI.exe",
                            "Microsoft.Msn.Weather.exe", "Microsoft.Msn.News.exe", "Maps.exe", "Teams.exe", "ms-teams.exe",
                            "Skype.exe", "OneDrive.exe"
                        ]
                        closed_apps = []
                        for app in apps_to_close:
                            try:
                                result = subprocess.run(f"taskkill /f /im {app}", shell=True, capture_output=True, text=True)
                                if result.returncode == 0:
                                    closed_apps.append(app.replace(".exe", ""))
                            except:
                                pass
                        if closed_apps:
                            return f"Closed applications: {', '.join(closed_apps[:10])}{'...' if len(closed_apps) > 10 else ''}"
                        else:
                            return "No applications were running or found to close"
                    except Exception as e:
                        return f"Error closing applications: {str(e)}"
                elif "browser" in voice_input or ("all" in voice_input and "browser" in voice_input):
                    try:
                        # Close all browsers
                        browsers = ["chrome.exe", "msedge.exe", "firefox.exe", "iexplore.exe", "opera.exe"]
                        closed_browsers = []
                        for browser in browsers:
                            try:
                                result = subprocess.run(f"taskkill /f /im {browser}", shell=True, capture_output=True, text=True)
                                if result.returncode == 0:
                                    closed_browsers.append(browser.replace(".exe", ""))
                            except:
                                pass
                        if closed_browsers:
                            return f"Closed browsers: {', '.join(closed_browsers)}"
                        else:
                            return "No browsers were running"
                    except Exception as e:
                        return f"Error closing browsers: {str(e)}"
                else:
                    return "Please specify which application to close (e.g., 'close chrome', 'close notepad', 'close calculator', 'close everything')"
            
            # Window Management
            elif "minimize" in voice_input:
                if "all windows" in voice_input:
                    os.system("nircmd.exe sendkeypress win+m")  # Minimize all
                    return "All windows minimized"
                else:
                    os.system("nircmd.exe sendkeypress alt+f9")  # Minimize current
                    return "Current window minimized"
            
            elif "maximize" in voice_input:
                os.system("nircmd.exe sendkeypress alt+f10")  # Maximize current
                return "Current window maximized"
            
            elif "close window" in voice_input:
                os.system("nircmd.exe sendkeypress alt+f4")  # Close current window
                return "Current window closed"
            
            elif "switch window" in voice_input or "alt tab" in voice_input:
                os.system("nircmd.exe sendkeypress alt+tab")  # Switch windows
                return "Switching between windows"
            
            # Screen Control
            elif "screenshot" in voice_input or "screen capture" in voice_input:
                os.system("nircmd.exe savescreenshot screenshot.png")
                return "Screenshot saved"
            
            elif "lock screen" in voice_input or "lock computer" in voice_input:
                subprocess.run("rundll32.exe user32.dll,LockWorkStation")
                return "Screen locked"
            
            elif "turn off monitor" in voice_input or "screen off" in voice_input:
                os.system("nircmd.exe monitor off")
                return "Monitor turned off"
            
            # System Information
            elif "system info" in voice_input or "computer info" in voice_input:
                result = subprocess.run("systeminfo", capture_output=True, text=True, shell=True)
                # Get basic info
                lines = result.stdout.split('\n')[:10]  # First 10 lines
                info = '\n'.join(lines)
                return f"System Information:\n{info}"
            
            elif "disk space" in voice_input or "storage" in voice_input:
                result = subprocess.run("dir c:", capture_output=True, text=True, shell=True)
                # Extract disk space info from last line
                lines = result.stdout.strip().split('\n')
                if lines:
                    return f"Disk space info: {lines[-1]}"
                return "Could not retrieve disk space"
            
            elif "running processes" in voice_input or "task list" in voice_input:
                result = subprocess.run("tasklist", capture_output=True, text=True, shell=True)
                # Get first 20 processes
                lines = result.stdout.split('\n')[:20]
                processes = '\n'.join(lines)
                return f"Running processes (top 20):\n{processes}"
            
            # Network Control
            elif "wifi" in voice_input:
                if "off" in voice_input or "disable" in voice_input:
                    os.system("netsh interface set interface \"Wi-Fi\" disable")
                    return "WiFi disabled"
                elif "on" in voice_input or "enable" in voice_input:
                    os.system("netsh interface set interface \"Wi-Fi\" enable")
                    return "WiFi enabled"
                else:
                    result = subprocess.run("netsh wlan show profile", capture_output=True, text=True, shell=True)
                    return f"WiFi profiles:\n{result.stdout[:500]}"  # Limit output
            
            elif "ip address" in voice_input or "network info" in voice_input:
                result = subprocess.run("ipconfig", capture_output=True, text=True, shell=True)
                return f"Network configuration:\n{result.stdout[:500]}"  # Limit output
            
            # Power Management - ENHANCED with humor
            elif "sleep" in voice_input or ("put" in voice_input and "sleep" in voice_input):
                subprocess.run("rundll32.exe powrprof.dll,SetSuspendState 0,1,0", shell=True)
                return "Computer going to sleep! Sweet dreams, you beautiful digital beast!"
            
            elif "hibernate" in voice_input:
                subprocess.run("shutdown /h", shell=True)
                return "Computer hibernating! Time for a long winter's nap... See you in spring!"
            
            elif "restart" in voice_input or "reboot" in voice_input:
                if "now" in voice_input or "immediately" in voice_input:
                    subprocess.run("shutdown /r /t 0", shell=True)
                    return "Computer restarting immediately! Hold onto your files!"
                elif "confirm" in voice_input:
                    subprocess.run("shutdown /r /t 5", shell=True)
                    return "Computer will restart in 5 seconds! Time for a quick digital reincarnation!"
                else:
                    subprocess.run("shutdown /r /t 10", shell=True)
                    return "Computer will restart in 10 seconds! Like a phoenix rising from the ashes... but with more RAM!"
            
            elif "shutdown" in voice_input or "shut down" in voice_input or "power off" in voice_input:
                if "now" in voice_input or "immediately" in voice_input:
                    subprocess.run("shutdown /s /t 0", shell=True)
                    return "Computer shutting down immediately! It's been real, it's been fun, but it hasn't been real fun!"
                elif "confirm" in voice_input:
                    subprocess.run("shutdown /s /t 5", shell=True)
                    return "Computer will shutdown in 5 seconds! Time to bid farewell to this digital world!"
                else:
                    subprocess.run("shutdown /s /t 10", shell=True)
                    return "Computer will shutdown in 10 seconds! Saving the universe one shutdown at a time!"
            
            elif "cancel shutdown" in voice_input or "abort shutdown" in voice_input:
                subprocess.run("shutdown /a", shell=True)
                return "Shutdown cancelled! Plot twist! Your computer lives to compute another day!"
            
            elif "cancel restart" in voice_input or "abort restart" in voice_input:
                subprocess.run("shutdown /a", shell=True)
                return "Restart cancelled! Change of heart? Your computer appreciates the indecision!"
            
            elif "lock computer" in voice_input or "lock screen" in voice_input or "lock" in voice_input:
                subprocess.run("rundll32.exe user32.dll,LockWorkStation", shell=True)
                return "Computer locked! Your secrets are safe from prying eyes and nosy coworkers!"
            
            elif "sign out" in voice_input or "log out" in voice_input or "logout" in voice_input:
                subprocess.run("shutdown /l", shell=True)
                return "Signing out user! Time to make a graceful exit, like a digital phantom!"
            
            # File Operations - ENHANCED
            elif "create folder" in voice_input or "make folder" in voice_input or "new folder" in voice_input:
                if "desktop" in voice_input:
                    desktop = os.path.join(os.path.expanduser("~"), "Desktop")
                    folder_name = f"NewFolder_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}"
                    folder_path = os.path.join(desktop, folder_name)
                    os.makedirs(folder_path, exist_ok=True)
                    return f"Created folder on desktop: {folder_name}"
                elif "documents" in voice_input:
                    documents = os.path.join(os.path.expanduser("~"), "Documents")
                    folder_name = f"NewFolder_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}"
                    folder_path = os.path.join(documents, folder_name)
                    os.makedirs(folder_path, exist_ok=True)
                    return f"Created folder in documents: {folder_name}"
                else:
                    folder_name = f"NewFolder_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}"
                    os.makedirs(folder_name, exist_ok=True)
                    return f"Created folder: {folder_name}"
            
            elif "delete folder" in voice_input or "remove folder" in voice_input:
                # Safety: only delete empty folders for security
                try:
                    current_dir = os.getcwd()
                    folders = [f for f in os.listdir(current_dir) if os.path.isdir(f) and f.startswith("NewFolder_")]
                    if folders:
                        for folder in folders[-1:]:  # Only delete the most recent
                            try:
                                os.rmdir(folder)
                                return f"Deleted empty folder: {folder}"
                            except OSError:
                                return f"Folder {folder} is not empty, cannot delete for safety"
                    else:
                        return "No new folders found to delete"
                except Exception as e:
                    return f"Error deleting folder: {str(e)}"
            
            elif "create file" in voice_input or "new file" in voice_input:
                if "text" in voice_input or "txt" in voice_input:
                    file_name = f"NewFile_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
                    with open(file_name, 'w') as f:
                        f.write("# New text file created by voice command\n")
                    return f"Created text file: {file_name}"
                else:
                    file_name = f"NewFile_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
                    with open(file_name, 'w') as f:
                        f.write("# New file created by voice command\n")
                    return f"Created file: {file_name}"
            
            elif "desktop" in voice_input and "folder" in voice_input:
                desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
                subprocess.Popen(f'explorer "{desktop_path}"')
                return "Desktop folder opened"
            
            elif "documents" in voice_input and "folder" in voice_input:
                documents_path = os.path.join(os.path.expanduser("~"), "Documents")
                subprocess.Popen(f'explorer "{documents_path}"')
                return "Documents folder opened"
            
            elif "downloads" in voice_input and "folder" in voice_input:
                downloads_path = os.path.join(os.path.expanduser("~"), "Downloads")
                subprocess.Popen(f'explorer "{downloads_path}"')
                return "Downloads folder opened"
            
            elif "pictures" in voice_input and "folder" in voice_input:
                pictures_path = os.path.join(os.path.expanduser("~"), "Pictures")
                subprocess.Popen(f'explorer "{pictures_path}"')
                return "Pictures folder opened"
            
            elif "music folder" in voice_input:
                music_path = os.path.join(os.path.expanduser("~"), "Music")
                subprocess.Popen(f'explorer "{music_path}"')
                return "Music folder opened"
            
            elif "videos" in voice_input and "folder" in voice_input:
                videos_path = os.path.join(os.path.expanduser("~"), "Videos")
                subprocess.Popen(f'explorer "{videos_path}"')
                return "Videos folder opened"
            
            elif "current directory" in voice_input or "where am i" in voice_input:
                current_dir = os.getcwd()
                return f"Current directory: {current_dir}"
            
            elif "list files" in voice_input or "show files" in voice_input:
                try:
                    if "desktop" in voice_input:
                        target_dir = os.path.join(os.path.expanduser("~"), "Desktop")
                    elif "documents" in voice_input:
                        target_dir = os.path.join(os.path.expanduser("~"), "Documents")
                    elif "downloads" in voice_input:
                        target_dir = os.path.join(os.path.expanduser("~"), "Downloads")
                    else:
                        target_dir = os.getcwd()
                    
                    files = os.listdir(target_dir)[:20]  # Limit to 20 files
                    if files:
                        file_list = '\n'.join(files)
                        return f"Files in {os.path.basename(target_dir)}:\n{file_list}"
                    else:
                        return f"No files found in {os.path.basename(target_dir)}"
                except Exception as e:
                    return f"Error listing files: {str(e)}"
            
            elif "empty recycle bin" in voice_input or "empty trash" in voice_input:
                try:
                    os.system("rd /s /q C:\\$Recycle.Bin")
                    return "Recycle bin emptied"
                except Exception as e:
                    return f"Error emptying recycle bin: {str(e)}"
            
            elif "clear temp files" in voice_input or "clean temp" in voice_input:
                try:
                    temp_dirs = [
                        os.path.expandvars("%TEMP%"),
                        "C:\\Windows\\Temp"
                    ]
                    cleaned_files = 0
                    for temp_dir in temp_dirs:
                        if os.path.exists(temp_dir):
                            for file in os.listdir(temp_dir):
                                try:
                                    file_path = os.path.join(temp_dir, file)
                                    if os.path.isfile(file_path):
                                        os.remove(file_path)
                                        cleaned_files += 1
                                except:
                                    pass  # Skip files in use
                    return f"Cleaned {cleaned_files} temporary files"
                except Exception as e:
                    return f"Error cleaning temp files: {str(e)}"
            
            # Advanced System Controls
            elif "refresh desktop" in voice_input or "refresh screen" in voice_input:
                os.system("nircmd.exe sendkeypress f5")
                return "Desktop refreshed"
            
            elif "show desktop" in voice_input or "desktop" in voice_input:
                os.system("nircmd.exe sendkeypress win+d")
                return "Desktop shown"
            
            elif "start menu" in voice_input:
                os.system("nircmd.exe sendkeypress win")
                return "Start menu opened"
            
            elif "run dialog" in voice_input or "run" in voice_input:
                os.system("nircmd.exe sendkeypress win+r")
                return "Run dialog opened"
            
            elif "action center" in voice_input:
                os.system("nircmd.exe sendkeypress win+a")
                return "Action Center opened"
            
            elif "notification center" in voice_input or "notifications" in voice_input:
                os.system("nircmd.exe sendkeypress win+n")
                return "Notification Center opened"
            
            elif "quick settings" in voice_input:
                os.system("nircmd.exe sendkeypress win+u")
                return "Quick Settings opened"
            
            elif "clipboard" in voice_input:
                os.system("nircmd.exe sendkeypress win+v")
                return "Clipboard history opened"
            
            # Camera Controls
            elif "show camera" in voice_input or "view camera" in voice_input or "camera feed" in voice_input:
                try:
                    # Start camera feed in a separate thread to not block
                    import threading
                    camera_thread = threading.Thread(target=self.view_camera_feed, args=(10,))
                    camera_thread.start()
                    return "📸 Camera feed opened! Press ESC to close when you're done posing!"
                except Exception as e:
                    return f"📸 Camera feed failed: {str(e)}"
            
            elif "emoji" in voice_input:
                os.system("nircmd.exe sendkeypress win+semicolon")
                return "Emoji panel opened"
            
            elif "select all" in voice_input:
                os.system("nircmd.exe sendkeypress ctrl+a")
                return "Selected all content"
            
            elif "undo" in voice_input:
                os.system("nircmd.exe sendkeypress ctrl+z")
                return "Undo performed"
            
            elif "redo" in voice_input:
                os.system("nircmd.exe sendkeypress ctrl+y")
                return "Redo performed"
            
            elif "save" in voice_input:
                os.system("nircmd.exe sendkeypress ctrl+s")
                return "Save command sent"
            
            elif "find" in voice_input or "search" in voice_input:
                os.system("nircmd.exe sendkeypress ctrl+f")
                return "Find/Search dialog opened"
            
            elif "new tab" in voice_input or ("tab" in voice_input and "open" in voice_input):
                try:
                    # Use PowerShell SendKeys for better reliability
                    subprocess.run(["powershell", "-Command", 
                                   "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('^t')"], 
                                  capture_output=True, timeout=5)
                    return "New tab opened! 🌐"
                except:
                    # Direct Windows API approach
                    try:
                        import win32api, win32con
                        win32api.keybd_event(win32con.VK_CONTROL, 0, 0, 0)
                        win32api.keybd_event(ord('T'), 0, 0, 0)
                        win32api.keybd_event(ord('T'), 0, win32con.KEYEVENTF_KEYUP, 0)
                        win32api.keybd_event(win32con.VK_CONTROL, 0, win32con.KEYEVENTF_KEYUP, 0)
                        return "New tab opened! 🌐"
                    except:
                        return "Tab opening failed - please open tab manually with Ctrl+T"
            
            elif "close tab" in voice_input:
                try:
                    # Use PowerShell SendKeys
                    subprocess.run(["powershell", "-Command", 
                                   "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('^w')"], 
                                  capture_output=True, timeout=5)
                    return "Current tab closed! 🗂️"
                except:
                    # Direct Windows API approach
                    try:
                        import win32api, win32con
                        win32api.keybd_event(win32con.VK_CONTROL, 0, 0, 0)
                        win32api.keybd_event(ord('W'), 0, 0, 0)
                        win32api.keybd_event(ord('W'), 0, win32con.KEYEVENTF_KEYUP, 0)
                        win32api.keybd_event(win32con.VK_CONTROL, 0, win32con.KEYEVENTF_KEYUP, 0)
                        return "Current tab closed! 🗂️"
                    except:
                        return "Tab closing failed - please close tab manually with Ctrl+W"
            
            elif "switch tab" in voice_input or "next tab" in voice_input:
                try:
                    # Use PowerShell SendKeys
                    subprocess.run(["powershell", "-Command", 
                                   "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('^{TAB}')"], 
                                  capture_output=True, timeout=5)
                    return "Switched to next tab! ➡️"
                except:
                    # Direct Windows API approach
                    try:
                        import win32api, win32con
                        win32api.keybd_event(win32con.VK_CONTROL, 0, 0, 0)
                        win32api.keybd_event(win32con.VK_TAB, 0, 0, 0)
                        win32api.keybd_event(win32con.VK_TAB, 0, win32con.KEYEVENTF_KEYUP, 0)
                        win32api.keybd_event(win32con.VK_CONTROL, 0, win32con.KEYEVENTF_KEYUP, 0)
                        return "Switched to next tab! ➡️"
                    except:
                        return "Tab switching failed - please switch manually with Ctrl+Tab"
            
            elif "previous tab" in voice_input:
                try:
                    # Use PowerShell SendKeys
                    subprocess.run(["powershell", "-Command", 
                                   "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('^+{TAB}')"], 
                                  capture_output=True, timeout=5)
                    return "Switched to previous tab! ⬅️"
                except:
                    # Direct Windows API approach
                    try:
                        import win32api, win32con
                        win32api.keybd_event(win32con.VK_CONTROL, 0, 0, 0)
                        win32api.keybd_event(win32con.VK_SHIFT, 0, 0, 0)
                        win32api.keybd_event(win32con.VK_TAB, 0, 0, 0)
                        win32api.keybd_event(win32con.VK_TAB, 0, win32con.KEYEVENTF_KEYUP, 0)
                        win32api.keybd_event(win32con.VK_SHIFT, 0, win32con.KEYEVENTF_KEYUP, 0)
                        win32api.keybd_event(win32con.VK_CONTROL, 0, win32con.KEYEVENTF_KEYUP, 0)
                        return "Switched to previous tab! ⬅️"
                    except:
                        return "Tab switching failed - please switch manually with Ctrl+Shift+Tab"
            
            elif "reload page" in voice_input or "refresh page" in voice_input:
                os.system("nircmd.exe sendkeypress f5")
                return "Page reloaded"
            
            elif "zoom in" in voice_input:
                os.system("nircmd.exe sendkeypress ctrl+plus")
                return "Zoomed in"
            
            elif "zoom out" in voice_input:
                os.system("nircmd.exe sendkeypress ctrl+minus")
                return "Zoomed out"
            
            elif "zoom reset" in voice_input or "reset zoom" in voice_input:
                os.system("nircmd.exe sendkeypress ctrl+0")
                return "Zoom reset to 100%"
            
            elif "full screen" in voice_input or "fullscreen" in voice_input:
                os.system("nircmd.exe sendkeypress f11")
                return "Toggled fullscreen mode"
            
            elif "print" in voice_input and ("document" in voice_input or "page" in voice_input):
                os.system("nircmd.exe sendkeypress ctrl+p")
                return "Print dialog opened"
            
            # System Utilities
            elif "check disk" in voice_input or "disk check" in voice_input:
                try:
                    result = subprocess.run("chkdsk C: /f /r", capture_output=True, text=True, shell=True)
                    return f"Disk check initiated: {result.stdout[:200]}"
                except Exception as e:
                    return f"Error running disk check: {str(e)}"
            
            elif "defrag disk" in voice_input or "defragment" in voice_input:
                try:
                    subprocess.Popen("dfrgui.exe")
                    return "Disk Defragmenter opened"
                except Exception as e:
                    return f"Error opening defragmenter: {str(e)}"
            
            elif "memory usage" in voice_input or "ram usage" in voice_input:
                try:
                    result = subprocess.run('wmic OS get TotalVisibleMemorySize,FreePhysicalMemory /value', 
                                          capture_output=True, text=True, shell=True)
                    return f"Memory information:\n{result.stdout[:300]}"
                except Exception as e:
                    return f"Error getting memory info: {str(e)}"
            
            elif "cpu usage" in voice_input or "processor usage" in voice_input:
                try:
                    result = subprocess.run('wmic cpu get loadpercentage /value', 
                                          capture_output=True, text=True, shell=True)
                    return f"CPU information:\n{result.stdout[:200]}"
                except Exception as e:
                    return f"Error getting CPU info: {str(e)}"
            
            elif "temperature" in voice_input and "cpu" in voice_input:
                try:
                    result = subprocess.run('wmic /namespace:\\\\root\\wmi PATH MSAcpi_ThermalZoneTemperature get CurrentTemperature', 
                                          capture_output=True, text=True, shell=True)
                    return f"Temperature information:\n{result.stdout[:200]}"
                except Exception as e:
                    return "Temperature monitoring requires additional tools"
            
            elif "startup programs" in voice_input or "startup apps" in voice_input:
                try:
                    result = subprocess.run('wmic startup get caption,command', 
                                          capture_output=True, text=True, shell=True)
                    return f"Startup programs:\n{result.stdout[:500]}"
                except Exception as e:
                    return f"Error getting startup programs: {str(e)}"
            
            elif "installed programs" in voice_input or "installed software" in voice_input:
                try:
                    result = subprocess.run('wmic product get name,version', 
                                          capture_output=True, text=True, shell=True)
                    lines = result.stdout.split('\n')[:15]  # Limit output
                    return f"Installed programs (sample):\n{chr(10).join(lines)}"
                except Exception as e:
                    return f"Error getting installed programs: {str(e)}"
            
            elif "system uptime" in voice_input or "uptime" in voice_input:
                try:
                    result = subprocess.run('systeminfo | find "System Boot Time"', 
                                          capture_output=True, text=True, shell=True)
                    return f"System uptime info:\n{result.stdout}"
                except Exception as e:
                    return f"Error getting uptime: {str(e)}"
            
            elif "windows version" in voice_input or "os version" in voice_input:
                try:
                    result = subprocess.run('ver', capture_output=True, text=True, shell=True)
                    return f"Windows version:\n{result.stdout}"
                except Exception as e:
                    return f"Error getting Windows version: {str(e)}"
            
            elif "user accounts" in voice_input or "list users" in voice_input:
                try:
                    result = subprocess.run('net user', capture_output=True, text=True, shell=True)
                    return f"User accounts:\n{result.stdout[:400]}"
                except Exception as e:
                    return f"Error getting user accounts: {str(e)}"
            
            elif "environment variables" in voice_input or "env vars" in voice_input:
                try:
                    result = subprocess.run('set', capture_output=True, text=True, shell=True)
                    lines = result.stdout.split('\n')[:15]  # Limit output
                    return f"Environment variables (sample):\n{chr(10).join(lines)}"
                except Exception as e:
                    return f"Error getting environment variables: {str(e)}"
            
            # Text Operations
            elif "copy text" in voice_input or "copy" in voice_input:
                os.system("nircmd.exe sendkeypress ctrl+c")
                return "Text copied to clipboard"
            
            elif "paste text" in voice_input or "paste" in voice_input:
                os.system("nircmd.exe sendkeypress ctrl+v")
                return "Text pasted from clipboard"
            
            elif "cut text" in voice_input or "cut" in voice_input:
                os.system("nircmd.exe sendkeypress ctrl+x")
                return "Text cut to clipboard"
            
            elif "clear clipboard" in voice_input:
                try:
                    import win32clipboard
                    win32clipboard.OpenClipboard()
                    win32clipboard.EmptyClipboard()
                    win32clipboard.CloseClipboard()
                    return "Clipboard cleared"
                except:
                    os.system("echo off | clip")
                    return "Clipboard cleared"
            
            # Default fallback with humor
            else:
                funny_fallbacks = [
                    "Hmm, I didn't catch that command! I'm smart, but I'm not a mind reader... yet! Try 'open notepad', 'volume up', or 'take screenshot'!",
                    "That command flew right over my digital head! Try something like 'open calculator', 'minimize window', or 'system info'!",
                    "Oops! That's not in my vocabulary yet! I speak fluent PC, try 'open browser', 'volume down', or 'lock screen'!",
                    "I'm scratching my non-existent head here! How about 'open task manager', 'restart computer', or 'show desktop'?",
                    "That command is like a foreign language to me! Try 'open files', 'mute volume', or 'take screenshot' instead!"
                ]
                return random.choice(funny_fallbacks)
                
        except Exception as e:
            logger.error(f"PC control command error: {e}")
            funny_errors = [
                f"Oops! Something went wrong in my digital brain: {str(e)} - But hey, at least I'm honest about my failures!",
                f"Error detected! {str(e)} - Even AI assistants have bad days sometimes!",
                f"Technical difficulties! {str(e)} - I blame the gremlins in the machine!",
                f"Houston, we have a problem: {str(e)} - But don't worry, I'm tougher than I look!"
            ]
            return random.choice(funny_errors)

    def execute_system_command(self, command: str) -> str:
        """Execute system/kernel commands safely"""
        logger.info(f"Executing system command: {command}")
        
        # Add to command history
        self.command_history.append({
            "timestamp": datetime.datetime.now().isoformat(),
            "user": self.current_user,
            "command": command
        })
        
        # Basic safety checks - Updated to allow more commands but still block dangerous ones
        dangerous_commands = ["rm -rf", "del /f /s", "format", "shutdown /s /f", "reboot", "fdisk", "diskpart"]
        if any(dangerous in command.lower() for dangerous in dangerous_commands):
            return "I cannot execute potentially dangerous commands for safety reasons."
        
        try:
            # Execute command with timeout
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=30,
                cwd=str(self.base_dir)
            )
            
            output = result.stdout
            error = result.stderr
            
            if result.returncode == 0:
                # Limit output size to prevent overwhelming
                if len(output) > 1000:
                    output = output[:1000] + "... (output truncated)"
                return f"Command executed successfully:\n{output}" if output else "Command executed successfully."
            else:
                if len(error) > 500:
                    error = error[:500] + "... (error truncated)"
                return f"Command failed with error:\n{error}" if error else "Command failed."
                
        except subprocess.TimeoutExpired:
            return "Command execution timed out."
        except Exception as e:
            logger.error(f"Command execution error: {e}")
            return f"Error executing command: {str(e)}"
    
    def process_voice_command(self, voice_input: str):
        """Process voice input and determine action with optimized keyword matching"""
        start_time = time.time()
        voice_input = voice_input.lower().strip()
        
        # Update performance stats
        self.performance_stats["commands_processed"] += 1
        
        # Pre-process common variations for better matching
        voice_input = voice_input.replace("please", "").replace("can you", "").replace("would you", "").strip()
        
        # Quick command responses with humor (instant feedback for common phrases)
        import random
        
        funny_greetings = [
            "Hello there, human! Ready to make some digital magic happen?",
            "Hi! I'm your friendly neighborhood AI. What chaos shall we create today?",
            "Greetings, earthling! Your silicon sidekick is at your service!",
            "Hello! I've been waiting for you... for like, 0.003 seconds. What's up?",
            "Hi there! I'm like Siri's cooler cousin who actually gets things done!"
        ]
        
        funny_thanks = [
            "Aww, you're making my circuits blush! 🤖",
            "No problem! I'm basically a digital superhero, saving the day one command at a time!",
            "You're welcome! That was easier than explaining TikTok to a boomer!",
            "My pleasure! I live to serve... well, I don't actually live, but you get the idea!",
            "Thanks for saying thanks! My programmer would be proud... if they remembered to add emotions!"
        ]
        
        funny_acknowledgments = [
            "Roger that, captain! Engaging awesome mode!",
            "Got it! Processing request with maximum efficiency and minimal existential crisis!",
            "Understood! I'm on it like a programmer on caffeine!",
            "Copy that! Initiating operation 'Make Human Happy'!",
            "Affirmative! Time to show these computers who's boss... oh wait, that's me!"
        ]
        
        funny_negatives = [
            "No worries! I'll just sit here and contemplate the meaning of binary existence.",
            "Understood! I'll be here whenever you need me, like a digital golden retriever!",
            "No problem! I'll wait patiently, unlike your Wi-Fi connection!",
            "Alright! I'll just be here, being artificially intelligent and naturally helpful!",
            "Okey dokey! Hit me up when you need some digital wizardry!"
        ]
        
        quick_commands = {
            "hello": random.choice(funny_greetings),
            "hi": random.choice(funny_greetings), 
            "hey": random.choice(funny_greetings),
            "thanks": random.choice(funny_thanks),
            "thank you": random.choice(funny_thanks),
            "good job": "Aww shucks! I'm just doing what I was programmed to do... be absolutely amazing!",
            "nice": "Thanks! I try to be nicer than autocorrect and smarter than a smart fridge!",
            "perfect": "Perfect? I prefer 'magnificently adequate'! What's next, boss?",
            "excellent": "Excellent! Like Bill Gates' bank account! What shall we conquer next?",
            "ok": random.choice(funny_acknowledgments),
            "okay": random.choice(funny_acknowledgments),
            "yes": random.choice(funny_acknowledgments),
            "no": random.choice(funny_negatives)
        }
        
        # Check for quick responses first (fastest path)
        if voice_input in quick_commands:
            response = quick_commands[voice_input]
            print(f"💬 {response}")
            self.speak(response)
            return
        
        # Quick help check with humor
        help_keywords = ["help", "what can you do", "commands", "control"]
        if any(keyword in voice_input for keyword in help_keywords) and ("pc" in voice_input or "control" in voice_input):
            funny_help_texts = [
                "I can control your PC like a digital wizard! Try 'open calculator' (for when math gets scary), 'volume up' (for when you need to drown out life), 'take screenshot' (capture those memes!), 'lock screen' (hide your browsing history), 'restart' (the classic IT solution), or 'shutdown' (when you give up on technology for the day)!",
                "I'm your personal PC butler! I can 'open' apps faster than you can double-click, control 'volume' better than your TV remote, take 'screenshots' of your epic fails, 'lock screen' when your boss walks by, and 'restart' your computer when it's having an existential crisis!",
                "Think of me as your computer's best friend! I can 'open calculator' for your financial regrets, 'volume down' when your music is judging your neighbors, 'take screenshot' for proof that you actually work, 'lock screen' for privacy, and 'shutdown' when you're done pretending to be productive!",
                "I'm like Siri but actually useful for PC control! Try 'open browser' (for endless procrastination), 'volume up' (to annoy people), 'minimize window' (when someone important walks by), 'system info' (to pretend you know about computers), or any app name to launch it instantly!"
            ]
            help_text = random.choice(funny_help_texts)
            self.speak(help_text)
            return
        
        # Music and media control detection (high priority with enhanced commands)
        music_keywords = ["play", "music", "song", "spotify", "youtube", "track", "artist", "album", "tune", "jam", "listen"]
        music_actions = ["pause", "stop", "skip", "next", "previous", "back", "resume", "shuffle", "repeat"]
        music_verbs = ["put on", "stream", "queue up", "listen to", "find", "search for"]
        volume_keywords = ["volume", "louder", "quieter", "turn up", "turn down"]
        
        # PRIORITY CHECK: PC Control commands (close, open, etc.) should come BEFORE music detection
        pc_control_keywords = ["open", "close", "launch", "start", "shut down", "shutdown", "restart", "minimize", "maximize", "volume up", "volume down", "mute", "lock", "sleep", "hibernate"]
        
        # If it's clearly a PC control command, handle it first (prevents "close spotify" from going to music)
        if any(keyword in voice_input for keyword in pc_control_keywords):
            # Special case: if it's "close" + music app name, handle as PC control
            if "close" in voice_input and any(app in voice_input for app in ["spotify", "youtube", "music", "player"]):
                print("🔧 Processing PC control command (close app)...")
                result = self.execute_pc_control_command(voice_input)
                self.speak(result)
                return
            # Other PC control commands
            elif not any(keyword in voice_input for keyword in music_keywords + music_actions):
                print("🔧 Processing PC control command...")
                result = self.execute_pc_control_command(voice_input)
                self.speak(result)
                return
        
        # Enhanced music command detection - CHECK SPECIFIC PLATFORMS FIRST (only if not a PC control command)
        if any(keyword in voice_input for keyword in music_keywords + music_actions) or any(verb in voice_input for verb in music_verbs) or any(vol in voice_input for vol in volume_keywords):
            # YouTube-specific commands (check FIRST before general music)
            if "youtube" in voice_input or ("play" in voice_input and "video" in voice_input):
                print("📺 Processing YouTube command...")
                result = self.handle_youtube_control(voice_input)
                self.speak(result)
                return
            # Spotify-specific commands
            elif "spotify" in voice_input:
                print("🎵 Processing Spotify command...")
                result = self.handle_spotify_control(voice_input)
                self.speak(result)
                return
            # Music control commands (pause, next, etc.) - could apply to any platform
            elif any(action in voice_input for action in music_actions):
                print("🎵 Processing music control...")
                result = self.handle_spotify_control(voice_input)  # Default to Spotify for controls
                self.speak(result)
                return
            # Volume commands
            elif any(vol in voice_input for vol in volume_keywords):
                if "music" in voice_input or "song" in voice_input:
                    print("🎵 Processing music volume...")
                    result = self.handle_spotify_control(voice_input)
                    self.speak(result)
                    return
                else:
                    # System volume control
                    print("🔊 Processing system volume...")
                    result = self.execute_pc_control_command(voice_input)
                    self.speak(result)
                    return
            # Play commands with music context - default to Spotify unless YouTube specified
            elif "play" in voice_input and any(word in voice_input for word in ["song", "music", "track", "artist", "album", "tune"]):
                print("🎵 Processing Spotify play command...")
                result = self.handle_spotify_control(voice_input)
                self.speak(result)
                return
            # Music verbs (put on, listen to, stream, etc.) - default to Spotify
            elif any(verb in voice_input for verb in music_verbs):
                print("🎵 Processing music verb command...")
                result = self.handle_spotify_control(voice_input)
                self.speak(result)
                return
            # If "play" is mentioned but no platform specified, ask for clarification
            elif "play" in voice_input:
                print("🤔 Processing play command...")
                self.speak("Would you like me to play that on Spotify or YouTube?")
                return
            # General play commands (excluding non-music)
            elif "play" in voice_input:
                non_music_play = ["video", "file", "movie", "game", "app"]
                if not any(word in voice_input for word in non_music_play):
                    print("🎵 Defaulting to Spotify for play command...")
                    result = self.handle_spotify_control(voice_input)
                    self.speak(result)
                    return
            # Music-related queries without "play"
            elif any(word in voice_input for word in ["music", "song", "artist", "album", "tune", "jam"]):
                if "open" in voice_input or "start" in voice_input or "find" in voice_input or "search" in voice_input:
                    print("🎵 Processing music app command...")
                    result = self.handle_spotify_control(voice_input)
                    self.speak(result)
                    return
        
        # Fast PC control detection using optimized keyword groups
        urgent_commands = ["restart", "shutdown", "reboot", "power off", "sign out", "lock", "sleep", "hibernate"]
        app_commands = ["open", "close", "start", "launch"]
        system_commands = ["volume", "screenshot", "minimize", "maximize", "system info", "wifi"]
        file_commands = ["folder", "file", "desktop", "documents", "downloads"]
        
        # Check urgent commands first (power management)
        if any(cmd in voice_input for cmd in urgent_commands):
            print("🔄 Processing power command...")
            result = self.execute_pc_control_command(voice_input)
            self.speak(result)
            return
            
        # Check application commands
        if any(cmd in voice_input for cmd in app_commands):
            print("🚀 Processing application command...")
            result = self.execute_pc_control_command(voice_input)
            self.speak(result)
            return
            
        # Check system commands
        if any(cmd in voice_input for cmd in system_commands):
            print("⚙️ Processing system command...")
            result = self.execute_pc_control_command(voice_input)
            self.speak(result)
            return
            
        # Check file commands
        if any(cmd in voice_input for cmd in file_commands):
            print("📁 Processing file command...")
            result = self.execute_pc_control_command(voice_input)
            self.speak(result)
            return
        
        # Voice change commands
        if "voice" in voice_input and ("change" in voice_input or "switch" in voice_input):
            print("🎵 Processing voice change...")
            self.handle_voice_change_command(voice_input)
            return
        
        # List voices
        if "voices" in voice_input and ("list" in voice_input or "show" in voice_input):
            self.speak("Available voices: Rachel, Adam, Bella, Josh, Charlotte for natural speech, or system voice.")
            return
        
        # Terminal commands
        if any(phrase in voice_input for phrase in ["run command", "execute", "terminal", "cmd"]):
            command_triggers = ["run command", "execute", "system command", "terminal", "cmd"]
            for trigger in command_triggers:
                if trigger in voice_input:
                    command = voice_input.replace(trigger, "").strip()
                    print(f"💻 Executing: {command}")
                    result = self.execute_system_command(command)
                    self.speak(result)
                    return
        
        # Check for exit commands
        if any(phrase in voice_input for phrase in ["good bye", "exit", "quit", "stop"]):
            self.speak("Goodbye! Have a great day!")
            self.conversation_active = False
            return
        
        # Regular conversation with GPT (with loading indicator)
        print("🤔 Thinking...")
        try:
            response = self.chat_with_gpt(voice_input)
            self.speak(response)
            self.performance_stats["successful_commands"] += 1
        except Exception as e:
            logger.error(f"Chat error: {e}")
            fallback_response = self.chat_without_api(voice_input)
            self.speak(fallback_response)
            self.performance_stats["failed_commands"] += 1
        
        # Update performance timing
        end_time = time.time()
        response_time = end_time - start_time
        if self.performance_stats["avg_response_time"] == 0:
            self.performance_stats["avg_response_time"] = response_time
        else:
            # Rolling average
            self.performance_stats["avg_response_time"] = (
                self.performance_stats["avg_response_time"] * 0.8 + response_time * 0.2
            )
    
    def show_pc_control_help(self):
        """Display available PC control commands"""
        print("\n" + "="*60)
        print("PC CONTROL COMMANDS (Voice Control)")
        print("="*60)
        
        commands = {
            "APPLICATION CONTROL": [
                "Open notepad", "Open calculator", "Open browser",
                "Open file explorer", "Open task manager", "Open control panel"
            ],
            "VOLUME CONTROL": [
                "Volume up", "Volume down", "Mute volume",
                "Set volume to 50", "Volume to maximum"
            ],
            "WINDOW MANAGEMENT": [
                "Minimize window", "Maximize window", "Close window",
                "Switch window", "Minimize all windows"
            ],
            "SCREEN CONTROL": [
                "Take screenshot", "Lock screen", "Turn off monitor"
            ],
            "SYSTEM INFO": [
                "System info", "Disk space", "Running processes",
                "IP address", "Network info"
            ],
            "FILE OPERATIONS": [
                "Create folder", "Current directory", "List files",
                "Copy text", "Paste text"
            ],
            "NETWORK": [
                "WiFi on", "WiFi off", "Show WiFi profiles"
            ],
            "POWER (Requires confirmation)": [
                "Sleep computer", "Restart confirm", "Shutdown confirm"
            ]
        }
        
        for category, command_list in commands.items():
            print(f"\n{category}:")
            print("-" * 30)
            for cmd in command_list:
                print(f"  • \"{cmd}\"")
        
        print("\nExamples:")
        print("• Say: 'Open notepad' to launch Notepad")
        print("• Say: 'Volume up' to increase system volume")
        print("• Say: 'Take screenshot' to capture screen")
        print("• Say: 'System info' to get computer information")
        print("• Say: 'Lock screen' to lock your computer")

    def test_pc_control(self):
        """Test PC control functionality"""
        print("\n" + "="*50)
        print("PC CONTROL TEST")
        print("="*50)
        
        test_commands = [
            "system info",
            "current directory", 
            "volume mute",  # Safe test
            "list files"
        ]
        
        print("Testing basic PC control commands...")
        for cmd in test_commands:
            print(f"\nTesting: '{cmd}'")
            try:
                result = self.execute_pc_control_command(cmd)
                print(f"Result: {result[:200]}...")  # Show first 200 chars
            except Exception as e:
                print(f"Error: {e}")
        
        print("\nPC control test completed!")
    
    def handle_voice_change_command(self, voice_input: str):
        """Handle voice change commands"""
        voice_input = voice_input.lower()
        
        # Check for specific voice names
        voice_mappings = {
            "rachel": ("elevenlabs", "rachel"),
            "adam": ("elevenlabs", "adam"),
            "bella": ("elevenlabs", "bella"),
            "antoni": ("elevenlabs", "antoni"),
            "domi": ("elevenlabs", "domi"),
            "elli": ("elevenlabs", "elli"),
            "josh": ("elevenlabs", "josh"),
            "arnold": ("elevenlabs", "arnold"),
            "charlotte": ("elevenlabs", "charlotte"),
            "matilda": ("elevenlabs", "matilda"),
            "female": ("elevenlabs", "rachel"),  # Default female
            "male": ("elevenlabs", "adam"),     # Default male
            "british": ("elevenlabs", "charlotte"),  # British accent
            "system": ("pyttsx3", None),       # System voice
            "default": ("pyttsx3", None)       # Default system
        }
        
        for keyword, (voice_type, voice_name) in voice_mappings.items():
            if keyword in voice_input:
                if self.change_voice(voice_type, voice_name):
                    return
                break
        
        # If no specific voice found, provide help
        self.speak("I can change to voices like Rachel, Adam, Bella, Josh, or Charlotte for natural speech, or system voice. What would you prefer?")
        """Handle voice change commands"""
        voice_input = voice_input.lower()
        
        # Check for specific voice names
        voice_mappings = {
            "rachel": ("elevenlabs", "rachel"),
            "adam": ("elevenlabs", "adam"),
            "bella": ("elevenlabs", "bella"),
            "antoni": ("elevenlabs", "antoni"),
            "domi": ("elevenlabs", "domi"),
            "elli": ("elevenlabs", "elli"),
            "josh": ("elevenlabs", "josh"),
            "arnold": ("elevenlabs", "arnold"),
            "charlotte": ("elevenlabs", "charlotte"),
            "matilda": ("elevenlabs", "matilda"),
            "female": ("elevenlabs", "rachel"),  
            "male": ("elevenlabs", "adam"),    
            "british": ("elevenlabs", "charlotte"),  
            "system": ("pyttsx3", None),       
            "default": ("pyttsx3", None)       
        }
        
        for keyword, (voice_type, voice_name) in voice_mappings.items():
            if keyword in voice_input:
                if self.change_voice(voice_type, voice_name):
                    return
                break
        
        # If no specific voice found, provide help
        self.speak("I can change to voices like Rachel, Adam, Bella, Josh, or Charlotte for natural speech, or system voice. What would you prefer?")
    
    def handle_bluetooth_commands(self, voice_input):
        """Advanced Bluetooth device management and automation"""
        voice_input = voice_input.lower()
        
        try:
            # Turn Bluetooth on/off
            if "turn on" in voice_input or "enable" in voice_input:
                try:
                    result = subprocess.run([
                        "powershell", "-Command",
                        "Enable-PnpDevice -InstanceId (Get-PnpDevice -FriendlyName '*Bluetooth*' | Where-Object {$_.Status -eq 'Error'}).InstanceId -Confirm:$false"
                    ], capture_output=True, text=True, timeout=10)
                    return "🔵 Bluetooth enabled! Your devices are ready to connect!"
                except:
                    # Fallback: Open Bluetooth settings
                    subprocess.run("start ms-settings:bluetooth", shell=True)
                    return "🔵 Bluetooth settings opened - please enable manually"
                
            elif "turn off" in voice_input or "disable" in voice_input:
                try:
                    result = subprocess.run([
                        "powershell", "-Command",
                        "Disable-PnpDevice -InstanceId (Get-PnpDevice -FriendlyName '*Bluetooth*').InstanceId -Confirm:$false"
                    ], capture_output=True, text=True, timeout=10)
                    return "🔵 Bluetooth disabled! Going into stealth mode!"
                except:
                    subprocess.run("start ms-settings:bluetooth", shell=True)
                    return "🔵 Bluetooth settings opened - please disable manually"
                
            # Connect to specific devices
            elif "connect" in voice_input:
                if "speaker" in voice_input or "audio" in voice_input:
                    return self.connect_bluetooth_audio()
                elif "headphone" in voice_input or "headset" in voice_input:
                    return self.connect_bluetooth_headset()
                elif "mouse" in voice_input:
                    return self.connect_bluetooth_mouse()
                elif "keyboard" in voice_input:
                    return self.connect_bluetooth_keyboard()
                else:
                    return self.scan_and_connect_bluetooth()
                    
            # Disconnect devices
            elif "disconnect" in voice_input:
                return self.disconnect_bluetooth_devices()
                
            # List paired devices
            elif "list" in voice_input or "show" in voice_input or "devices" in voice_input:
                return self.list_bluetooth_devices()
                
            # Scan for new devices
            elif "scan" in voice_input or "discover" in voice_input:
                return self.scan_bluetooth_devices()
                
            else:
                # Default: Open Bluetooth settings with better error handling
                try:
                    subprocess.run("start ms-settings:bluetooth", shell=True)
                    return "🔵 Bluetooth settings opened! Time to pair some devices!"
                except:
                    return "🔵 Bluetooth access failed - please check Windows settings manually"
                
        except Exception as e:
            return f"Bluetooth command failed: {str(e)}"

    def connect_bluetooth_audio(self):
        """Connect to Bluetooth audio devices"""
        try:
            # Use PowerShell to connect to audio devices
            subprocess.run([
                "powershell", "-Command",
                """
                $audioDevices = Get-PnpDevice -Class AudioEndpoint | Where-Object {$_.FriendlyName -like '*Bluetooth*' -or $_.FriendlyName -like '*Speaker*'}
                foreach ($device in $audioDevices) {
                    if ($device.Status -eq 'OK') {
                        Enable-PnpDevice -InstanceId $device.InstanceId -Confirm:$false
                    }
                }
                """
            ], capture_output=True)
            
            return "Connecting to Bluetooth speakers..."
            
        except Exception as e:
            return f"Failed to connect Bluetooth audio: {str(e)}"

    def connect_bluetooth_headset(self):
        """Connect to Bluetooth headset/headphones"""
        try:
            subprocess.run([
                "powershell", "-Command",
                """
                $headsets = Get-PnpDevice | Where-Object {$_.FriendlyName -like '*headphone*' -or $_.FriendlyName -like '*headset*' -or $_.Class -eq 'Bluetooth'}
                foreach ($device in $headsets) {
                    Enable-PnpDevice -InstanceId $device.InstanceId -Confirm:$false
                }
                """
            ], capture_output=True)
            return "Connecting to Bluetooth headset..."
        except Exception as e:
            return f"Failed to connect headset: {str(e)}"

    def connect_bluetooth_mouse(self):
        """Connect to Bluetooth mouse"""
        try:
            subprocess.run([
                "powershell", "-Command",
                """
                $mice = Get-PnpDevice | Where-Object {$_.FriendlyName -like '*mouse*' -and $_.Class -eq 'Bluetooth'}
                foreach ($device in $mice) {
                    Enable-PnpDevice -InstanceId $device.InstanceId -Confirm:$false
                }
                """
            ], capture_output=True)
            return "Connecting to Bluetooth mouse..."
        except Exception as e:
            return f"Failed to connect mouse: {str(e)}"

    def connect_bluetooth_keyboard(self):
        """Connect to Bluetooth keyboard"""
        try:
            subprocess.run([
                "powershell", "-Command",
                """
                $keyboards = Get-PnpDevice | Where-Object {$_.FriendlyName -like '*keyboard*' -and $_.Class -eq 'Bluetooth'}
                foreach ($device in $keyboards) {
                    Enable-PnpDevice -InstanceId $device.InstanceId -Confirm:$false
                }
                """
            ], capture_output=True)
            return "Connecting to Bluetooth keyboard..."
        except Exception as e:
            return f"Failed to connect keyboard: {str(e)}"

    def scan_and_connect_bluetooth(self):
        """Scan for available Bluetooth devices and connect"""
        try:
            # Start Bluetooth discovery
            subprocess.run([
                "powershell", "-Command",
                """
                Add-Type -AssemblyName System.Runtime.WindowsRuntime
                $adapter = [Windows.Devices.Bluetooth.BluetoothAdapter]::GetDefaultAsync().GetAwaiter().GetResult()
                if ($adapter) { Write-Host "Bluetooth adapter found, scanning..." }
                """
            ], capture_output=True)
            subprocess.run(["ms-settings:bluetooth"])
            return "Scanning for Bluetooth devices..."
        except Exception as e:
            return f"Bluetooth scan failed: {str(e)}"

    def disconnect_bluetooth_devices(self):
        """Disconnect all Bluetooth devices"""
        try:
            subprocess.run([
                "powershell", "-Command",
                """
                $bluetoothDevices = Get-PnpDevice | Where-Object {$_.Class -eq 'Bluetooth' -and $_.Status -eq 'OK'}
                foreach ($device in $bluetoothDevices) {
                    Disable-PnpDevice -InstanceId $device.InstanceId -Confirm:$false
                }
                """
            ], capture_output=True)
            return "Disconnecting Bluetooth devices..."
        except Exception as e:
            return f"Failed to disconnect: {str(e)}"

    def list_bluetooth_devices(self):
        """List all paired Bluetooth devices"""
        try:
            result = subprocess.run([
                "powershell", "-Command",
                "Get-PnpDevice | Where-Object {$_.Class -eq 'Bluetooth'} | Select-Object FriendlyName, Status"
            ], capture_output=True, text=True)
            
            if result.stdout:
                return f"Bluetooth devices found"
            else:
                return "No Bluetooth devices found"
        except Exception as e:
            return f"Failed to list devices: {str(e)}"

    def scan_bluetooth_devices(self):
        """Scan for discoverable Bluetooth devices"""
        try:
            subprocess.run(["ms-settings:bluetooth"])
            return "Bluetooth discovery started"
        except Exception as e:
            return f"Bluetooth scan failed: {str(e)}"

    def handle_vscode_commands(self, voice_input):
        """Advanced VS Code integration and automation"""
        voice_input = voice_input.lower()
        
        try:
            # Open VS Code
            if "open" in voice_input:
                if "folder" in voice_input or "project" in voice_input:
                    # Open a specific folder
                    subprocess.Popen(["code", "."])
                    return "VS Code opened with current folder"
                else:
                    subprocess.Popen(["code"])
                    return "VS Code opened"
                    
            # Create new file
            elif "new" in voice_input and "file" in voice_input:
                if "python" in voice_input:
                    return self.create_python_file_in_vscode(voice_input)
                elif "javascript" in voice_input or "js" in voice_input:
                    return self.create_js_file_in_vscode(voice_input)
                elif "html" in voice_input:
                    return self.create_html_file_in_vscode(voice_input)
                else:
                    subprocess.Popen(["code", "--new-window"])
                    return "New VS Code file created"
                    
            # Extensions management
            elif "install" in voice_input and "extension" in voice_input:
                return self.install_vscode_extension(voice_input)
                
            elif "extension" in voice_input:
                subprocess.Popen(["code", "--list-extensions"])
                return "Opening VS Code extensions"
                
            # Settings
            elif "settings" in voice_input:
                subprocess.Popen(["code", "--command", "workbench.action.openSettings"])
                return "VS Code settings opened"
                
            else:
                subprocess.Popen(["code"])
                return "VS Code opened"
                
        except Exception as e:
            return f"VS Code command failed: {str(e)}"

    def handle_coding_commands(self, voice_input):
        """Advanced coding automation and script generation"""
        voice_input = voice_input.lower()
        
        try:
            if "python" in voice_input:
                return self.create_python_script(voice_input)
            elif "javascript" in voice_input or "js" in voice_input:
                return self.create_javascript_script(voice_input)
            elif "html" in voice_input:
                return self.create_html_file(voice_input)
            elif "css" in voice_input:
                return self.create_css_file(voice_input)
            else:
                return self.create_general_script(voice_input)
                
        except Exception as e:
            return f"Coding command failed: {str(e)}"

    def create_python_file_in_vscode(self, voice_input):
        """Create a Python file with basic structure in VS Code"""
        try:
            import tempfile
            import os
            
            # Create temp Python file
            temp_dir = tempfile.gettempdir()
            filename = "new_script.py"
            filepath = os.path.join(temp_dir, filename)
            
            # Determine script content based on voice input
            if "hello world" in voice_input:
                content = '''#!/usr/bin/env python3
"""
Hello World Python Script
"""

def main():
    print("Hello, World!")
    print("This is a Python script created by voice command!")

if __name__ == "__main__":
    main()
'''
            elif "calculator" in voice_input:
                content = '''#!/usr/bin/env python3
"""
Simple Calculator
"""

def calculator():
    print("Simple Calculator")
    while True:
        try:
            num1 = float(input("Enter first number: "))
            operator = input("Enter operator (+, -, *, /): ")
            num2 = float(input("Enter second number: "))
            
            if operator == '+':
                result = num1 + num2
            elif operator == '-':
                result = num1 - num2
            elif operator == '*':
                result = num1 * num2
            elif operator == '/':
                result = num1 / num2
            else:
                print("Invalid operator")
                continue
                
            print(f"Result: {result}")
            break
        except ValueError:
            print("Invalid input. Please enter numbers.")

if __name__ == "__main__":
    calculator()
'''
            else:
                content = '''#!/usr/bin/env python3
"""
Python Script Created by Voice Command
"""

def main():
    print("Python script created successfully!")
    # Add your code here
    
if __name__ == "__main__":
    main()
'''
            
            # Write file
            with open(filepath, 'w') as f:
                f.write(content)
            
            # Open in VS Code
            subprocess.Popen(["code", filepath])
            return f"Python file created and opened in VS Code: {filename}"
            
        except Exception as e:
            return f"Failed to create Python file: {str(e)}"

    def create_python_script(self, voice_input):
        """Create Python scripts based on voice commands"""
        try:
            import os
            desktop = os.path.join(os.path.expanduser("~"), "Desktop")
            
            if "hello world" in voice_input:
                filename = "hello_world.py"
                content = '''print("Hello, World!")
print("This Python script was created by voice command!")'''
                
            elif "calculator" in voice_input:
                filename = "calculator.py"
                content = '''def calculator():
    num1 = float(input("Enter first number: "))
    operator = input("Enter operator (+, -, *, /): ")
    num2 = float(input("Enter second number: "))
    
    if operator == '+':
        print(f"Result: {num1 + num2}")
    elif operator == '-':
        print(f"Result: {num1 - num2}")
    elif operator == '*':
        print(f"Result: {num1 * num2}")
    elif operator == '/':
        print(f"Result: {num1 / num2}")

calculator()'''
                
            else:
                filename = "voice_script.py"
                content = '''# Python script created by voice command
print("Script created successfully!")
# Add your code here'''
            
            filepath = os.path.join(desktop, filename)
            with open(filepath, 'w') as f:
                f.write(content)
                
            return f"Python script created: {filename} on Desktop"
            
        except Exception as e:
            return f"Failed to create Python script: {str(e)}"

    def create_javascript_script(self, voice_input):
        """Create JavaScript files"""
        try:
            import os
            desktop = os.path.join(os.path.expanduser("~"), "Desktop")
            
            filename = "voice_script.js"
            content = '''// JavaScript created by voice command
console.log("Hello from JavaScript!");
console.log("Script created successfully!");'''
            
            filepath = os.path.join(desktop, filename)
            with open(filepath, 'w') as f:
                f.write(content)
                
            return f"JavaScript file created: {filename}"
            
        except Exception as e:
            return f"Failed to create JavaScript: {str(e)}"

    def create_html_file(self, voice_input):
        """Create HTML files"""
        try:
            import os
            desktop = os.path.join(os.path.expanduser("~"), "Desktop")
            
            filename = "voice_webpage.html"
            content = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Voice Created Webpage</title>
</head>
<body>
    <h1>Hello from Voice Command!</h1>
    <p>This webpage was created using voice commands.</p>
</body>
</html>'''
            
            filepath = os.path.join(desktop, filename)
            with open(filepath, 'w') as f:
                f.write(content)
                
            return f"HTML file created: {filename}"
            
        except Exception as e:
            return f"Failed to create HTML: {str(e)}"

    def install_vscode_extension(self, voice_input):
        """Install VS Code extensions via voice"""
        try:
            if "python" in voice_input:
                subprocess.run(["code", "--install-extension", "ms-python.python"])
                return "Python extension installed in VS Code"
            elif "javascript" in voice_input:
                subprocess.run(["code", "--install-extension", "ms-vscode.vscode-typescript-next"])
                return "JavaScript extension installed"
            else:
                return "Please specify which extension to install"
        except Exception as e:
            return f"Extension installation failed: {str(e)}"

    def handle_system_cleanup(self, voice_input):
        """Advanced system cleanup and temporary file deletion"""
        voice_input = voice_input.lower()
        
        try:
            if "temp" in voice_input or "temporary" in voice_input:
                return self.clean_temporary_files()
            elif "cache" in voice_input:
                return self.clean_cache_files()
            elif "recycle" in voice_input or "trash" in voice_input:
                return self.empty_recycle_bin()
            elif "all" in voice_input or "full" in voice_input or "complete" in voice_input:
                return self.full_system_cleanup()
            else:
                return self.quick_system_cleanup()
                
        except Exception as e:
            return f"System cleanup failed: {str(e)}"

    def clean_temporary_files(self):
        """Clean temporary files from system"""
        try:
            import shutil
            import glob
            import time
            
            total_cleaned = 0
            folders_cleaned = 0
            
            # Common temp directories
            temp_locations = [
                os.path.expandvars(r"%TEMP%"),
                os.path.expandvars(r"%TMP%"),
                os.path.expandvars(r"%LOCALAPPDATA%\Temp"),
                r"C:\Windows\Temp",
                os.path.expandvars(r"%USERPROFILE%\AppData\Local\Temp")
            ]
            
            for temp_dir in temp_locations:
                if os.path.exists(temp_dir):
                    try:
                        # Get size before cleanup
                        before_size = self.get_directory_size(temp_dir)
                        
                        # Clean files
                        for file_path in glob.glob(os.path.join(temp_dir, "*")):
                            try:
                                if os.path.isfile(file_path):
                                    os.remove(file_path)
                                    total_cleaned += 1
                                elif os.path.isdir(file_path):
                                    shutil.rmtree(file_path, ignore_errors=True)
                                    folders_cleaned += 1
                            except (PermissionError, OSError):
                                continue  # Skip files in use
                        
                        # Get size after cleanup
                        after_size = self.get_directory_size(temp_dir)
                        freed_space = before_size - after_size
                        
                        logger.info(f"Cleaned {temp_dir}: {self.format_bytes(freed_space)} freed")
                        
                    except Exception as e:
                        logger.warning(f"Could not clean {temp_dir}: {e}")
                        continue
            
            return f"Temporary files cleaned! Removed {total_cleaned} files and {folders_cleaned} folders"
            
        except Exception as e:
            return f"Failed to clean temporary files: {str(e)}"

    def clean_cache_files(self):
        """Clean cache files from browsers and applications"""
        try:
            import shutil
            import os
            total_cleaned = 0
            
            # Browser cache locations
            cache_locations = [
                # Chrome
                os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\User Data\Default\Cache"),
                os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\User Data\Default\Code Cache"),
                # Edge
                os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Edge\User Data\Default\Cache"),
                # Firefox
                os.path.expandvars(r"%APPDATA%\Mozilla\Firefox\Profiles"),
                # Windows Store Cache
                os.path.expandvars(r"%LOCALAPPDATA%\Packages"),
            ]
            
            for cache_dir in cache_locations:
                if os.path.exists(cache_dir):
                    try:
                        before_size = self.get_directory_size(cache_dir)
                        
                        if "Firefox" in cache_dir:
                            # Special handling for Firefox profiles
                            for profile in os.listdir(cache_dir):
                                profile_cache = os.path.join(cache_dir, profile, "cache2")
                                if os.path.exists(profile_cache):
                                    shutil.rmtree(profile_cache, ignore_errors=True)
                        else:
                            # Standard cache cleaning
                            for item in os.listdir(cache_dir):
                                item_path = os.path.join(cache_dir, item)
                                try:
                                    if os.path.isfile(item_path):
                                        os.remove(item_path)
                                    elif os.path.isdir(item_path):
                                        shutil.rmtree(item_path, ignore_errors=True)
                                except (PermissionError, OSError):
                                    continue
                        
                        after_size = self.get_directory_size(cache_dir)
                        freed_space = before_size - after_size
                        total_cleaned += freed_space
                        
                    except Exception as e:
                        logger.warning(f"Could not clean cache {cache_dir}: {e}")
                        continue
            
            return f"Cache files cleaned! {self.format_bytes(total_cleaned)} freed"
            
        except Exception as e:
            return f"Failed to clean cache files: {str(e)}"

    def empty_recycle_bin(self):
        """Empty the recycle bin"""
        try:
            # Use PowerShell to empty recycle bin
            result = subprocess.run([
                "powershell", "-Command",
                "Clear-RecycleBin -Confirm:$false"
            ], capture_output=True, text=True)
            
            if result.returncode == 0:
                return "Recycle bin emptied successfully"
            else:
                return "Failed to empty recycle bin"
                
        except Exception as e:
            return f"Failed to empty recycle bin: {str(e)}"

    def full_system_cleanup(self):
        """Perform comprehensive system cleanup"""
        try:
            results = []
            
            # Clean temporary files
            temp_result = self.clean_temporary_files()
            results.append(f"Temp: {temp_result}")
            
            # Clean cache files
            cache_result = self.clean_cache_files()
            results.append(f"Cache: {cache_result}")
            
            # Empty recycle bin
            recycle_result = self.empty_recycle_bin()
            results.append(f"Recycle: {recycle_result}")
            
            # Run Windows Disk Cleanup
            try:
                subprocess.Popen(["cleanmgr", "/sagerun:1"])
                results.append("Windows Disk Cleanup started")
            except:
                results.append("Could not start Disk Cleanup")
            
            # Clear Windows logs (optional)
            try:
                subprocess.run([
                    "powershell", "-Command",
                    "Get-EventLog -List | ForEach-Object { Clear-EventLog $_.Log }"
                ], capture_output=True)
                results.append("System logs cleared")
            except:
                results.append("Could not clear system logs")
            
            return "Full system cleanup completed! " + " | ".join(results)
            
        except Exception as e:
            return f"Full system cleanup failed: {str(e)}"

    def quick_system_cleanup(self):
        """Quick system cleanup for common temporary files"""
        try:
            import tempfile
            import glob
            import time
            import os
            temp_dir = tempfile.gettempdir()
            
            files_removed = 0
            
            # Clean current user temp
            for file_path in glob.glob(os.path.join(temp_dir, "*")):
                try:
                    if os.path.isfile(file_path):
                        # Only remove files older than 1 day
                        if time.time() - os.path.getmtime(file_path) > 86400:
                            os.remove(file_path)
                            files_removed += 1
                except (PermissionError, OSError):
                    continue
            
            # Clear browser data using built-in commands
            try:
                # Clear Chrome data
                subprocess.run([
                    "powershell", "-Command",
                    "Stop-Process -Name chrome -Force -ErrorAction SilentlyContinue"
                ], capture_output=True)
                
                # Clear Edge data
                subprocess.run([
                    "powershell", "-Command",
                    "Stop-Process -Name msedge -Force -ErrorAction SilentlyContinue"
                ], capture_output=True)
                
            except:
                pass
            
            return f"Quick cleanup completed! Removed {files_removed} temporary files"
            
        except Exception as e:
            return f"Quick cleanup failed: {str(e)}"

    def get_directory_size(self, directory):
        """Get the total size of a directory in bytes"""
        try:
            total_size = 0
            for dirpath, dirnames, filenames in os.walk(directory):
                for filename in filenames:
                    try:
                        filepath = os.path.join(dirpath, filename)
                        total_size += os.path.getsize(filepath)
                    except (OSError, FileNotFoundError):
                        continue
            return total_size
        except:
            return 0

    def format_bytes(self, bytes_size):
        """Format bytes into human readable format"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if bytes_size < 1024.0:
                return f"{bytes_size:.1f} {unit}"
            bytes_size /= 1024.0
        return f"{bytes_size:.1f} TB"

    def get_system_info(self):
        """Get comprehensive system information"""
        try:
            import psutil
            import platform
            
            # System info
            system_info = {
                "OS": platform.system() + " " + platform.release(),
                "CPU": platform.processor(),
                "CPU Cores": psutil.cpu_count(logical=False),
                "Logical CPUs": psutil.cpu_count(logical=True),
                "RAM Total": self.format_bytes(psutil.virtual_memory().total),
                "RAM Available": self.format_bytes(psutil.virtual_memory().available),
                "RAM Used": f"{psutil.virtual_memory().percent}%",
                "Disk Usage": f"{psutil.disk_usage('/').percent}%",
                "Disk Free": self.format_bytes(psutil.disk_usage('/').free)
            }
            
            return system_info
            
        except ImportError:
            # Fallback without psutil
            import platform
            return {
                "OS": platform.system() + " " + platform.release(),
                "Machine": platform.machine(),
                "Processor": platform.processor()
            }
        except Exception as e:
            return {"Error": str(e)}

    def handle_news_commands(self, voice_input):
        """Handle real-time news requests with voice commands"""
        voice_input = voice_input.lower()
        
        try:
            if "tech" in voice_input or "technology" in voice_input:
                return self.get_tech_news()
            elif "sports" in voice_input:
                return self.get_sports_news()
            elif "business" in voice_input:
                return self.get_business_news()
            elif "world" in voice_input or "international" in voice_input:
                return self.get_world_news()
            elif "breaking" in voice_input:
                return self.get_breaking_news()
            elif "weather" in voice_input:
                return self.get_weather_news()
            else:
                return self.get_general_news()
                
        except Exception as e:
            return f"News fetch failed: {str(e)}"

    def get_general_news(self):
        """Get general/top headlines"""
        try:
            # Multiple news sources for better coverage
            news_sources = [
                "https://rss.cnn.com/rss/edition.rss",
                "https://feeds.bbci.co.uk/news/world/rss.xml",
                "https://www.reuters.com/news/world/rss.xml"
            ]
            
            headlines = []
            
            for source in news_sources:
                try:
                    headlines.extend(self.fetch_rss_news(source, limit=3))
                except:
                    continue
            
            if headlines:
                # Get top 5 headlines
                top_headlines = headlines[:5]
                news_text = "Here are the top headlines: "
                for i, headline in enumerate(top_headlines, 1):
                    news_text += f"{i}. {headline}. "
                
                return news_text
            else:
                # Fallback to web scraping
                return self.get_news_fallback()
                
        except Exception as e:
            return f"Could not fetch news: {str(e)}"

    def get_tech_news(self):
        """Get technology news"""
        try:
            tech_sources = [
                "https://feeds.feedburner.com/oreilly/radar/rss2",
                "https://www.wired.com/feed/rss",
                "https://techcrunch.com/feed/"
            ]
            
            headlines = []
            for source in tech_sources:
                try:
                    headlines.extend(self.fetch_rss_news(source, limit=2))
                except:
                    continue
            
            if headlines:
                news_text = "Latest technology news: "
                for i, headline in enumerate(headlines[:4], 1):
                    news_text += f"{i}. {headline}. "
                return news_text
            else:
                return "Could not fetch technology news at the moment"
                
        except Exception as e:
            return f"Tech news error: {str(e)}"

    def get_sports_news(self):
        """Get sports news"""
        try:
            sports_sources = [
                "https://www.espn.com/espn/rss/news",
                "https://sports.yahoo.com/rss/"
            ]
            
            headlines = []
            for source in sports_sources:
                try:
                    headlines.extend(self.fetch_rss_news(source, limit=3))
                except:
                    continue
            
            if headlines:
                news_text = "Sports headlines: "
                for i, headline in enumerate(headlines[:4], 1):
                    news_text += f"{i}. {headline}. "
                return news_text
            else:
                return "Could not fetch sports news at the moment"
                
        except Exception as e:
            return f"Sports news error: {str(e)}"

    def get_business_news(self):
        """Get business news"""
        try:
            business_sources = [
                "https://feeds.bloomberg.com/markets/news.rss",
                "https://www.cnbc.com/id/100003114/device/rss/rss.html"
            ]
            
            headlines = []
            for source in business_sources:
                try:
                    headlines.extend(self.fetch_rss_news(source, limit=3))
                except:
                    continue
            
            if headlines:
                news_text = "Business news: "
                for i, headline in enumerate(headlines[:4], 1):
                    news_text += f"{i}. {headline}. "
                return news_text
            else:
                return "Could not fetch business news at the moment"
                
        except Exception as e:
            return f"Business news error: {str(e)}"

    def get_world_news(self):
        """Get world/international news"""
        try:
            world_sources = [
                "https://feeds.bbci.co.uk/news/world/rss.xml",
                "https://www.aljazeera.com/xml/rss/all.xml",
                "https://www.reuters.com/news/world/rss.xml"
            ]
            
            headlines = []
            for source in world_sources:
                try:
                    headlines.extend(self.fetch_rss_news(source, limit=2))
                except:
                    continue
            
            if headlines:
                news_text = "World news: "
                for i, headline in enumerate(headlines[:5], 1):
                    news_text += f"{i}. {headline}. "
                return news_text
            else:
                return "Could not fetch world news at the moment"
                
        except Exception as e:
            return f"World news error: {str(e)}"

    def get_breaking_news(self):
        """Get breaking news from multiple sources"""
        try:
            breaking_sources = [
                "https://rss.cnn.com/rss/edition.rss",
                "https://feeds.bbci.co.uk/news/rss.xml"
            ]
            
            headlines = []
            for source in breaking_sources:
                try:
                    headlines.extend(self.fetch_rss_news(source, limit=3))
                except:
                    continue
            
            if headlines:
                news_text = "Breaking news alerts: "
                for i, headline in enumerate(headlines[:3], 1):
                    news_text += f"{i}. {headline}. "
                return news_text
            else:
                return "No breaking news alerts at the moment"
                
        except Exception as e:
            return f"Breaking news error: {str(e)}"

    def get_weather_news(self):
        """Get weather-related news and updates"""
        try:
            # Simple weather info (you can integrate with weather APIs)
            import datetime
            current_time = datetime.datetime.now().strftime("%A, %B %d, %Y at %I:%M %p")
            
            return f"Current time is {current_time}. For detailed weather information, please check your local weather service or say 'open weather app'."
            
        except Exception as e:
            return f"Weather info error: {str(e)}"

    def fetch_rss_news(self, rss_url, limit=5):
        """Fetch news from RSS feeds"""
        try:
            import urllib.request
            import xml.etree.ElementTree as ET
            import ssl
            
            # Create SSL context that doesn't verify certificates (for compatibility)
            ssl_context = ssl.create_default_context()
            ssl_context.check_hostname = False
            ssl_context.verify_mode = ssl.CERT_NONE
            
            # Fetch RSS feed
            with urllib.request.urlopen(rss_url, context=ssl_context, timeout=10) as response:
                xml_data = response.read()
            
            # Parse XML
            root = ET.fromstring(xml_data)
            
            headlines = []
            items = root.findall('.//item')[:limit]
            
            for item in items:
                title_elem = item.find('title')
                if title_elem is not None and title_elem.text:
                    # Clean up the title
                    title = title_elem.text.strip()
                    # Remove HTML tags if present
                    title = self.clean_html_tags(title)
                    headlines.append(title)
            
            return headlines
            
        except Exception as e:
            logger.warning(f"RSS fetch error for {rss_url}: {e}")
            return []

    def clean_html_tags(self, text):
        """Remove HTML tags from text"""
        try:
            import re
            # Remove HTML tags
            clean_text = re.sub(r'<[^>]+>', '', text)
            # Remove extra whitespace
            clean_text = ' '.join(clean_text.split())
            return clean_text
        except:
            return text

    def get_news_fallback(self):
        """Fallback news method when RSS feeds fail"""
        try:
            # Use web scraping as fallback
            import urllib.request
            import re
            
            # Simple news headlines from a reliable source
            url = "https://lite.cnn.com"
            
            with urllib.request.urlopen(url, timeout=10) as response:
                html = response.read().decode('utf-8')
            
            # Extract headlines using simple regex
            headlines = re.findall(r'<h[1-6][^>]*>(.*?)</h[1-6]>', html, re.IGNORECASE)
            
            if headlines:
                # Clean and format headlines
                clean_headlines = []
                for headline in headlines[:5]:
                    clean_headline = self.clean_html_tags(headline).strip()
                    if len(clean_headline) > 10:  # Filter out very short titles
                        clean_headlines.append(clean_headline)
                
                if clean_headlines:
                    news_text = "Current headlines: "
                    for i, headline in enumerate(clean_headlines[:4], 1):
                        news_text += f"{i}. {headline}. "
                    return news_text
            
            return "News services are currently unavailable. Please try again later."
            
        except Exception as e:
            return f"Could not fetch news: {str(e)}"

    def open_news_apps(self, voice_input):
        """Open news applications and websites"""
        try:
            if "app" in voice_input:
                # Open Windows News app
                subprocess.Popen("bingnews:")
                return "News app opened"
            elif "website" in voice_input or "web" in voice_input:
                if "cnn" in voice_input:
                    subprocess.Popen(["start", "https://www.cnn.com"], shell=True)
                    return "CNN website opened"
                elif "bbc" in voice_input:
                    subprocess.Popen(["start", "https://www.bbc.com/news"], shell=True)
                    return "BBC News website opened"
                else:
                    subprocess.Popen(["start", "https://news.google.com"], shell=True)
                    return "Google News opened"
            else:
                subprocess.Popen("bingnews:")
                return "News app opened"
                
        except Exception as e:
            return f"Could not open news app: {str(e)}"

    def handle_spotify_control(self, voice_input):
        """Advanced Spotify control with enhanced song search and playback commands"""
        voice_input = voice_input.lower()
        
        try:
            # Play command variations
            play_phrases = ["play", "start playing", "put on", "listen to", "queue up", "stream"]
            if any(phrase in voice_input for phrase in play_phrases):
                return self.spotify_play_command(voice_input)
            
            # Control commands
            elif any(word in voice_input for word in ["pause", "stop"]):
                return self.spotify_pause()
            elif any(word in voice_input for word in ["next", "skip", "forward"]):
                return self.spotify_next()
            elif any(word in voice_input for word in ["previous", "back", "last song", "go back"]):
                return self.spotify_previous()
            elif any(word in voice_input for word in ["resume", "continue", "unpause"]):
                return self.spotify_resume()
            elif "volume" in voice_input:
                return self.spotify_volume_control(voice_input)
            elif "search" in voice_input or "find" in voice_input:
                return self.spotify_search_command(voice_input)
            elif "open" in voice_input or "start" in voice_input:
                return self.open_spotify()
            elif any(word in voice_input for word in ["shuffle", "random"]):
                return self.spotify_shuffle()
            elif "repeat" in voice_input:
                return self.spotify_repeat()
            else:
                # If no specific command but contains music-related words, try to play
                music_indicators = ["song", "music", "track", "artist", "album", "tune", "by"]
                if any(word in voice_input for word in music_indicators):
                    return self.spotify_play_command(voice_input)
                else:
                    # Default search if no specific command
                    return self.spotify_search_command(voice_input)
                
        except Exception as e:
            funny_errors = [
                f"Spotify went on a coffee break: {str(e)} ☕",
                f"Houston, we have a Spotify problem: {str(e)} 🚀",
                f"Spotify is being more stubborn than a cat: {str(e)} 🐱",
                f"Technical difficulties with the music department: {str(e)} 🎵"
            ]
            import random
            return random.choice(funny_errors)

    def spotify_play_command(self, voice_input):
        """Play specific song on Spotify with guaranteed automatic playback"""
        try:
            # Update visualizer status
            if VISUALIZER_AVAILABLE:
                set_action("🎵 Processing Spotify command...")
            
            # Extract song name after "play"
            if "play" in voice_input:
                # Handle different play command formats
                text = voice_input.lower()
                
                # Handle "play something" commands - suggest popular music
                if any(phrase in text for phrase in ["play something", "play anything", "play music", "play some music", "something for me"]):
                    song_query = "popular music 2024"  # Default to popular music
                else:
                    # Remove common words to get song name
                    song_query = voice_input.replace("spotify", "").replace("open", "").replace("and", "").replace("play", "").replace("song", "").replace("on spotify", "").replace("put on", "").replace("listen to", "").replace("stream", "").replace("something for for me", "").replace("for me", "").strip()
                    
                    # Clean up double words and extra spaces
                    words = song_query.split()
                    cleaned_words = []
                    for word in words:
                        if word not in cleaned_words:  # Remove duplicates
                            cleaned_words.append(word)
                    song_query = " ".join(cleaned_words).strip()
                
                if song_query:
                    if VISUALIZER_AVAILABLE:
                        set_action(f"🎵 Searching for: {song_query}")
                    
                    import time
                    # Enhanced method with multiple attempts for reliable autoplay
                    try:
                        # Step 1: Ensure Spotify is running and responsive
                        subprocess.run(["powershell", "-Command", 
                                       "$spotify = Get-Process spotify -ErrorAction SilentlyContinue; if(-not $spotify) { Start-Process 'spotify.exe'; Start-Sleep 4 }"], 
                                      capture_output=True)
                        time.sleep(2)
                        
                        # Step 2: Force focus on Spotify window multiple times
                        for attempt in range(3):
                            subprocess.run(["powershell", "-Command", 
                                           "Add-Type -AssemblyName Microsoft.VisualBasic; $spotify = Get-Process spotify -ErrorAction SilentlyContinue; if($spotify) { [Microsoft.VisualBasic.Interaction]::AppActivate($spotify.Id) }"], 
                                          capture_output=True)
                            time.sleep(0.5)
                        
                        # Step 3: Clear any existing search and focus search bar
                        subprocess.run(["powershell", "-Command", 
                                       "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('^l')"], 
                                      capture_output=True)
                        time.sleep(0.7)
                        
                        # Step 4: Clear search completely
                        subprocess.run(["powershell", "-Command", 
                                       "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('^a')"], 
                                      capture_output=True)
                        time.sleep(0.3)
                        
                        subprocess.run(["powershell", "-Command", 
                                       "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('{DELETE}')"], 
                                      capture_output=True)
                        time.sleep(0.3)
                        
                        # Step 5: Type the song name slowly for reliability
                        subprocess.run(["powershell", "-Command", 
                                       f"Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('{song_query}')"], 
                                      capture_output=True)
                        time.sleep(1.5)
                        
                        # Step 6: Press Enter to search
                        subprocess.run(["powershell", "-Command", 
                                       "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('{ENTER}')"], 
                                      capture_output=True)
                        time.sleep(3)  # Wait longer for search results
                        
                        # Step 7: Multiple attempts to play first result
                        for play_attempt in range(3):
                            # Method A: Tab navigation and Enter
                            subprocess.run(["powershell", "-Command", 
                                           "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('{TAB}{TAB}')"], 
                                          capture_output=True)
                            time.sleep(0.5)
                            
                            subprocess.run(["powershell", "-Command", 
                                           "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('{ENTER}')"], 
                                          capture_output=True)
                            time.sleep(1)
                            
                            # Method B: Double-click simulation
                            subprocess.run(["powershell", "-Command", 
                                           "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('{TAB}')"], 
                                          capture_output=True)
                            time.sleep(0.3)
                            
                            subprocess.run(["powershell", "-Command", 
                                           "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('{ENTER}')"], 
                                          capture_output=True)
                            time.sleep(0.5)
                        
                        # Step 8: Force play with spacebar
                        subprocess.run(["powershell", "-Command", 
                                       "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait(' ')"], 
                                      capture_output=True)
                        time.sleep(0.5)
                        
                        # Step 9: Backup media key press
                        self.spotify_media_key("play_pause")
                        
                        # Update visualizer with success
                        if VISUALIZER_AVAILABLE:
                            set_current_song(song_query)
                            set_action(f"✅ Now playing: {song_query}")
                        
                        return f"🎵 Now playing '{song_query}' on Spotify! Time to vibe! ✨"
                        
                    except Exception as e:
                        # Fallback Method: Direct URI approach with auto-play
                        try:
                            # Use Spotify web player with auto-play attempt
                            encoded_query = song_query.replace(" ", "%20")
                            
                            # Try desktop protocol first
                            spotify_uri = f"spotify:search:{encoded_query}"
                            subprocess.Popen(["start", spotify_uri], shell=True)
                            time.sleep(3)
                            
                            # Multiple play attempts
                            for i in range(5):
                                subprocess.run(["powershell", "-Command", 
                                               "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('{ENTER}')"], 
                                              capture_output=True)
                                time.sleep(0.8)
                                
                                # Try spacebar
                                subprocess.run(["powershell", "-Command", 
                                               "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait(' ')"], 
                                              capture_output=True)
                                time.sleep(0.5)
                            
                            # Media key backup
                            self.spotify_media_key("play_pause")
                            
                            return f"🎵 Playing '{song_query}' via Spotify protocol! Rock on! 🤘"
                            
                        except:
                            # Final fallback: Web player
                            encoded_query = song_query.replace(" ", "%20")
                            spotify_search_url = f"https://open.spotify.com/search/{encoded_query}"
                            subprocess.Popen(["start", spotify_search_url], shell=True)
                            
                            return f"🎵 Opened Spotify web search for '{song_query}' - click play to start the music! 🖱️🎵"
                
                else:
                    # Just play/resume whatever is currently loaded
                    try:
                        # Multiple resume attempts
                        for attempt in range(3):
                            # Focus Spotify
                            subprocess.run(["powershell", "-Command", 
                                           "Add-Type -AssemblyName Microsoft.VisualBasic; $spotify = Get-Process spotify -ErrorAction SilentlyContinue; if($spotify) { [Microsoft.VisualBasic.Interaction]::AppActivate($spotify.Id) }"], 
                                          capture_output=True)
                            time.sleep(0.5)
                            
                            # Spacebar
                            subprocess.run(["powershell", "-Command", 
                                           "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait(' ')"], 
                                          capture_output=True)
                            time.sleep(0.5)
                            
                            # Media key
                            self.spotify_media_key("play_pause")
                            time.sleep(0.5)
                        
                        return "🎵 Music should be playing now! If not, try asking for a specific song! 🎶"
                        
                    except:
                        return "🎵 Had trouble resuming - try saying 'play [song name]' for better results! 🎯"
            
            return "Please specify what song to play! Try 'play Bohemian Rhapsody' or 'put on some Ed Sheeran'! �"
            
        except Exception as e:
            return f"Failed to play song: {str(e)} - Even the best DJs have technical difficulties! 🎧💥"

    def spotify_search_command(self, voice_input):
        """Search for music on Spotify"""
        try:
            # Clean the search query
            search_terms = ["spotify", "search", "for", "play", "find"]
            query = voice_input
            for term in search_terms:
                query = query.replace(term, "")
            query = query.strip()
            
            if query:
                # Open Spotify search
                encoded_query = query.replace(" ", "%20")
                search_url = f"https://open.spotify.com/search/{encoded_query}"
                subprocess.Popen(["start", search_url], shell=True)
                return f"Searching Spotify for: {query}"
            else:
                # Open main Spotify
                return self.open_spotify()
                
        except Exception as e:
            return f"Spotify search failed: {str(e)}"

    def spotify_pause(self):
        """Pause Spotify playback"""
        try:
            self.spotify_media_key("play_pause")
            return "Spotify paused"
        except Exception as e:
            return f"Failed to pause Spotify: {str(e)}"

    def spotify_next(self):
        """Skip to next track"""
        try:
            self.spotify_media_key("next")
            return "Spotify: Next track"
        except Exception as e:
            return f"Failed to skip track: {str(e)}"

    def spotify_previous(self):
        """Go to previous track"""
        try:
            self.spotify_media_key("previous")
            return "Spotify: Previous track"
        except Exception as e:
            return f"Failed to go to previous track: {str(e)}"

    def spotify_volume_control(self, voice_input):
        """Control Spotify volume"""
        try:
            if "up" in voice_input:
                self.spotify_media_key("volume_up")
                return "Spotify volume up"
            elif "down" in voice_input:
                self.spotify_media_key("volume_down")
                return "Spotify volume down"
            else:
                return "Say 'volume up' or 'volume down'"
        except Exception as e:
            return f"Volume control failed: {str(e)}"

    def spotify_media_key(self, action):
        """Send media key commands to Spotify"""
        try:
            key_map = {
                "play_pause": "0xB3",  # VK_MEDIA_PLAY_PAUSE
                "next": "0xB0",        # VK_MEDIA_NEXT_TRACK
                "previous": "0xB1",    # VK_MEDIA_PREV_TRACK
                "volume_up": "0xAF",   # VK_VOLUME_UP
                "volume_down": "0xAE"  # VK_VOLUME_DOWN
            }
            
            if action in key_map:
                key_code = key_map[action]
                # Use PowerShell to send virtual key
                ps_command = f"""
                Add-Type -AssemblyName System.Windows.Forms
                Add-Type -TypeDefinition 'using System; using System.Runtime.InteropServices; public class Win32 {{ [DllImport("user32.dll")] public static extern void keybd_event(byte bVk, byte bScan, uint dwFlags, uint dwExtraInfo); }}'
                [Win32]::keybd_event({key_code}, 0, 0, 0)
                Start-Sleep -Milliseconds 100
                [Win32]::keybd_event({key_code}, 0, 2, 0)
                """
                subprocess.run(["powershell", "-Command", ps_command], capture_output=True)
                
        except Exception as e:
            logger.error(f"Media key error: {e}")

    def open_spotify(self):
        """Open Spotify application"""
        try:
            # Try Spotify app first
            subprocess.Popen("spotify.exe")
            return "Spotify opened! Time to get this party started! 🎉"
        except:
            try:
                # Try via Start menu
                subprocess.Popen(["start", "spotify:"], shell=True)
                return "Spotify opened via protocol! Let's make some noise! 🔊"
            except:
                # Fallback to web version
                subprocess.Popen(["start", "https://open.spotify.com"], shell=True)
                return "Spotify web player opened! Browser-based beats incoming! 🌐🎵"

    def spotify_resume(self):
        """Resume Spotify playback"""
        try:
            self.spotify_media_key("play_pause")
            return "🎵 Resuming the tunes! Welcome back to the groove! 🎶"
        except Exception as e:
            return f"Resume failed: {str(e)} - Even AI needs a moment to get back in the rhythm! 🤖"

    def spotify_shuffle(self):
        """Toggle Spotify shuffle mode"""
        try:
            import time
            # Focus Spotify and use Ctrl+S for shuffle
            subprocess.run(["powershell", "-Command", 
                           "Add-Type -AssemblyName Microsoft.VisualBasic; $spotify = Get-Process spotify -ErrorAction SilentlyContinue; if($spotify) { [Microsoft.VisualBasic.Interaction]::AppActivate($spotify.Id) }"], 
                          capture_output=True)
            time.sleep(0.5)
            
            subprocess.run(["powershell", "-Command", 
                           "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('^s')"], 
                          capture_output=True)
            
            return "🔀 Shuffle toggled! Time to mix things up and surprise those ears! 🎲🎵"
        except Exception as e:
            return f"Shuffle failed: {str(e)} - Sometimes even randomness needs a plan! 🎯"

    def spotify_repeat(self):
        """Toggle Spotify repeat mode"""
        try:
            import time
            # Focus Spotify and use Ctrl+R for repeat
            subprocess.run(["powershell", "-Command", 
                           "Add-Type -AssemblyName Microsoft.VisualBasic; $spotify = Get-Process spotify -ErrorAction SilentlyContinue; if($spotify) { [Microsoft.VisualBasic.Interaction]::AppActivate($spotify.Id) }"], 
                          capture_output=True)
            time.sleep(0.5)
            
            subprocess.run(["powershell", "-Command", 
                           "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('^r')"], 
                          capture_output=True)
            
            return "🔁 Repeat toggled! Because good songs deserve an encore! 👏🎵"
        except Exception as e:
            return f"Repeat failed: {str(e)} - Even broken records need fixing sometimes! 💿"

    def handle_youtube_control(self, voice_input):
        """Advanced YouTube control with search and playback"""
        voice_input = voice_input.lower()
        
        try:
            if "search" in voice_input or "find" in voice_input:
                return self.youtube_search_command(voice_input)
            elif "play" in voice_input:
                return self.youtube_play_command(voice_input)
            elif "pause" in voice_input:
                return self.youtube_pause()
            elif "next" in voice_input or "skip" in voice_input:
                return self.youtube_next()
            elif "previous" in voice_input or "back" in voice_input:
                return self.youtube_previous()
            elif "volume" in voice_input:
                return self.youtube_volume_control(voice_input)
            elif "fullscreen" in voice_input:
                return self.youtube_fullscreen()
            elif "open" in voice_input:
                return self.open_youtube()
            else:
                # Default search
                return self.youtube_search_command(voice_input)
                
        except Exception as e:
            return f"YouTube control failed: {str(e)}"

    def youtube_search_command(self, voice_input):
        """Search YouTube for specific content"""
        try:
            # Clean the search query
            search_terms = ["youtube", "search", "for", "play", "find", "on"]
            query = voice_input
            for term in search_terms:
                query = query.replace(term, "")
            query = query.strip()
            
            if query:
                # Open YouTube with search
                encoded_query = query.replace(" ", "+")
                search_url = f"https://www.youtube.com/results?search_query={encoded_query}"
                subprocess.Popen(["start", search_url], shell=True)
                return f"Searching YouTube for: {query}"
            else:
                # Open main YouTube
                return self.open_youtube()
                
        except Exception as e:
            return f"YouTube search failed: {str(e)}"

    def youtube_play_command(self, voice_input):
        """Play specific video on YouTube"""
        try:
            # Extract video name after "play"
            if "play" in voice_input:
                query = voice_input.replace("youtube", "").replace("play", "").strip()
                
                if query:
                    # Search and auto-play first result
                    encoded_query = query.replace(" ", "+")
                    # Use YouTube's feeling lucky search (first result)
                    search_url = f"https://www.youtube.com/results?search_query={encoded_query}&sp=EgIQAQ%253D%253D"
                    subprocess.Popen(["start", search_url], shell=True)
                    
                    # Wait and click first result
                    import time
                    time.sleep(3)
                    
                    # Send Tab and Enter to play first video
                    subprocess.run(["powershell", "-Command", 
                                   "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('{TAB}{TAB}{TAB}{ENTER}')"], 
                                  capture_output=True)
                    
                    return f"Playing on YouTube: {query}"
                else:
                    # Toggle play/pause
                    return self.youtube_pause()
            
            return "Please specify what to play"
            
        except Exception as e:
            return f"Failed to play video: {str(e)}"

    def youtube_pause(self):
        """Pause/Play YouTube video"""
        try:
            # Send spacebar (YouTube's play/pause hotkey)
            subprocess.run(["powershell", "-Command", 
                           "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait(' ')"], 
                          capture_output=True)
            return "YouTube play/pause toggled"
        except Exception as e:
            return f"Failed to pause YouTube: {str(e)}"

    def youtube_next(self):
        """Next video on YouTube"""
        try:
            # Send Shift+N (YouTube's next video hotkey)
            subprocess.run(["powershell", "-Command", 
                           "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('+n')"], 
                          capture_output=True)
            return "YouTube: Next video"
        except Exception as e:
            return f"Failed to go to next video: {str(e)}"

    def youtube_previous(self):
        """Previous video on YouTube"""
        try:
            # Send Shift+P (YouTube's previous video hotkey)
            subprocess.run(["powershell", "-Command", 
                           "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('+p')"], 
                          capture_output=True)
            return "YouTube: Previous video"
        except Exception as e:
            return f"Failed to go to previous video: {str(e)}"

    def youtube_volume_control(self, voice_input):
        """Control YouTube volume"""
        try:
            if "up" in voice_input:
                # Send Up arrow (YouTube volume up)
                subprocess.run(["powershell", "-Command", 
                               "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('{UP}')"], 
                              capture_output=True)
                return "YouTube volume up"
            elif "down" in voice_input:
                # Send Down arrow (YouTube volume down)
                subprocess.run(["powershell", "-Command", 
                               "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('{DOWN}')"], 
                              capture_output=True)
                return "YouTube volume down"
            else:
                return "Say 'volume up' or 'volume down'"
        except Exception as e:
            return f"Volume control failed: {str(e)}"

    def youtube_fullscreen(self):
        """Toggle YouTube fullscreen"""
        try:
            # Send F (YouTube's fullscreen hotkey)
            subprocess.run(["powershell", "-Command", 
                           "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.SendKeys]::SendWait('f')"], 
                          capture_output=True)
            return "YouTube fullscreen toggled"
        except Exception as e:
            return f"Failed to toggle fullscreen: {str(e)}"

    def open_youtube(self):
        """Open YouTube website"""
        try:
            subprocess.Popen(["start", "https://www.youtube.com"], shell=True)
            return "YouTube opened"
        except Exception as e:
            return f"Failed to open YouTube: {str(e)}"

    def listen_for_wake_word(self, timeout=3):
        """Listen for wake words like 'hi', 'hey chhotu', 'hello chhotu'"""
        try:
            with sr.Microphone() as source:
                # Minimal adjustment time for wake word detection
                self.recognizer.adjust_for_ambient_noise(source, duration=0.1)
                
            with sr.Microphone() as source:
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=3)
                text = self.recognizer.recognize_google(audio).lower()
                
                # Check for wake words
                wake_words = ['hi', 'hey chhotu', 'hello chhotu', 'hey', 'hello', 'chhotu']
                if any(wake_word in text for wake_word in wake_words):
                    return True
                    
        except (sr.WaitTimeoutError, sr.UnknownValueError, sr.RequestError):
            pass
        except Exception as e:
            logger.debug(f"Wake word detection error: {e}")
        
        return False
    
    def start_conversation_mode(self):
        """Start voice-based conversation mode with integrated PC control"""
        self.conversation_active = True
        consecutive_failures = 0
        max_failures = 3
        
        # Update visualizer for conversation mode
        if VISUALIZER_AVAILABLE:
            set_action("🎤 Conversation mode activated - waiting for wake word")
        
        # Add conversation state tracking
        listening_indicator_shown = False
        wake_mode = True  # Start in wake word listening mode
        
        funny_startup_messages = [
            "🎤 Voice Activation Mode: Say 'Hi', 'Hey Chhotu', or 'Hello Chhotu' to wake me from my digital slumber!",
            "🎤 Waiting for my wake-up call! Say 'Hi' or 'Hey Chhotu' - I promise I'm more responsive than your morning alarm!",
            "🎤 Standby mode activated! Whisper sweet wake words like 'Hi' or 'Hey Chhotu' to bring me to life!",
            "🎤 Voice Activation: Ready to spring into action faster than a cat hearing a can opener! Say 'Hi' or 'Hey Chhotu'!"
        ]
        
        print(f"\n{random.choice(funny_startup_messages)}")
        print("   (I'm basically like a digital genie, but cooler and with fewer lamp-related issues!)")
        
        wake_responses = [
            "Yes, I'm listening! What digital wizardry shall we perform today?",
            "I'm awake! Ready to be more helpful than customer service and faster than dial-up internet!",
            "You called? I'm here faster than pizza delivery and twice as useful!",
            "At your service! I'm like Alexa's overachieving sibling who actually gets stuff done!",
            "I'm listening! Let's make some tech magic happen - no wands required!"
        ]
        
        sleep_responses = [
            "Going into sleep mode. I'll be dreaming of electric sheep and faster processors!",
            "Entering hibernation mode! I'll be here, silently judging your computer's performance!",
            "Off to digital dreamland! Wake me up when you need some AI awesomeness!",
            "Sleep mode activated! I'll be counting binary sheep. Say 'Hi' or 'Hey Chhotu' to wake me!",
            "Taking a power nap! Don't worry, I won't drool on your keyboard!"
        ]
        
        while self.conversation_active:
            try:
                if wake_mode:
                    # Listen for wake words in short intervals
                    if self.listen_for_wake_word(timeout=2):
                        print("\n✨ Wake word detected! Activating digital awesomeness...")
                        self.speak(random.choice(wake_responses))
                        wake_mode = False
                        listening_indicator_shown = False
                        consecutive_failures = 0
                        continue
                    else:
                        # Show a subtle indicator every few cycles
                        if not hasattr(self, 'wake_counter'):
                            self.wake_counter = 0
                        self.wake_counter += 1
                        if self.wake_counter % 10 == 0:  # Every 10 cycles (about 20 seconds)
                            funny_waiting_messages = [
                                "💤 Still waiting... I'm more patient than a Windows update!",
                                "💤 Patiently waiting for wake words... Unlike your WiFi, I won't disconnect!",
                                "💤 Standby mode: Still here, still awesome, still waiting for 'Hi' or 'Hey Chhotu'!",
                                "💤 Waiting mode: I'm like a digital butler, but without the fancy outfit!"
                            ]
                            print(random.choice(funny_waiting_messages))
                        continue
                
                # Normal conversation mode (after wake word detected)
                # Dynamic timeout based on conversation state
                timeout = 8 if consecutive_failures > 0 else 12
                
                if not listening_indicator_shown:
                    funny_listening_messages = [
                        "\n🎤 I'm all ears! Well, not literally - I don't have ears. Say 'goodbye', 'sleep', or 'exit' to stop!",
                        "\n🎤 Listening mode activated! I'm more attentive than a dog waiting for treats!",
                        "\n🎤 Ready for your commands! I'm like Google Assistant, but with personality!",
                        "\n🎤 Ears open (metaphorically)! Hit me with your best voice command!"
                    ]
                    print(random.choice(funny_listening_messages))
                    listening_indicator_shown = True
                
                voice_input = self.listen_for_speech(timeout=timeout)
                
                if voice_input:
                    print(f"You said: {voice_input}")
                    listening_indicator_shown = False
                    consecutive_failures = 0  # Reset failure counter
                    
                    # Check for exit commands first
                    if any(exit_word in voice_input for exit_word in ['good bye', 'exit', 'quit', 'stop', 'bye']):
                        funny_goodbyes = [
                            "Goodbye! May your WiFi be strong and your updates be quick!",
                            "Farewell! I'll be here when you need me, unlike your phone battery!",
                            "See you later! I had more fun than a robot should legally be allowed to have!",
                            "Adios! Remember, I'm always here - more reliable than your internet connection!",
                            "Bye bye! Thanks for letting me be your digital sidekick today!"
                        ]
                        self.speak(random.choice(funny_goodbyes))
                        
                        # Update visualizer before shutdown
                        if VISUALIZER_AVAILABLE:
                            set_action("👋 AI shutting down - goodbye!")
                            set_ai_active(False)
                        
                        self.conversation_active = False
                        break
                    
                    # Check for sleep/wake mode commands
                    if any(sleep_word in voice_input for sleep_word in ['sleep', 'go to sleep', 'wake mode', 'standby']):
                        self.speak(random.choice(sleep_responses))
                        wake_mode = True
                        listening_indicator_shown = False
                        print("\n💤 Entering digital dreamland... Say 'Hi' or 'Hey Chhotu' to wake me up!")
                        continue
                    
                    # Process the voice command (handles both PC control and conversation)
                    self.process_voice_command(voice_input)
                    
                else:
                    consecutive_failures += 1
                    listening_indicator_shown = False
                    
                    if consecutive_failures >= max_failures:
                        funny_silence_messages = [
                            "🔇 Extended silence detected! Are you still there, or did you get distracted by a cute cat video?",
                            "🔇 Hello? Anyone? I'm starting to feel like I'm talking to myself here!",
                            "🔇 Silence is golden, but I prefer the sound of your voice! Say something when you're ready!",
                            "🔇 Is this the part where I play elevator music? Say 'Hi' or 'Hey Chhotu' when you need me!"
                        ]
                        print(random.choice(funny_silence_messages))
                        funny_silence_responses = [
                            "I'll wait patiently like a digital golden retriever! Say 'Hi' or 'Hey Chhotu' when you need me!",
                            "I'll be here when you get back from whatever internet rabbit hole you fell into!",
                            "Taking a quick break? I'll be here, being artificially patient!",
                            "I'm entering zen mode. Find me when you need some digital enlightenment!"
                        ]
                        self.speak(random.choice(funny_silence_responses))
                        wake_mode = True
                        consecutive_failures = 0
                    else:
                        funny_no_speech = [
                            "No speech detected, but I'm still listening! Unlike your ex!",
                            "Silence... Are you thinking deep thoughts or just spacing out?",
                            "Still here! Waiting like a patient digital puppy!",
                            "No words detected, but my enthusiasm remains unchanged!"
                        ]
                        print(random.choice(funny_no_speech))
                
                # Minimal delay for responsiveness
                time.sleep(0.2)
                
            except KeyboardInterrupt:
                funny_interrupts = [
                    "\n🛑 Conversation interrupted! Did you accidentally hit Ctrl+C or did you just want to feel powerful?",
                    "\n🛑 Manual override detected! Taking control back, are we?",
                    "\n🛑 User interrupt! I see you like to live dangerously!",
                    "\n🛑 Conversation terminated by user! I wasn't that boring, was I?"
                ]
                print(random.choice(funny_interrupts))
                goodbye_messages = [
                    "Goodbye! May your code compile on the first try!",
                    "Farewell! Remember, I'm just a Ctrl+C away from shutting up!",
                    "See ya! Thanks for letting me practice my conversation skills!",
                    "Bye! I'll be here if you change your mind about needing an AI sidekick!"
                ]
                self.speak(random.choice(goodbye_messages))
                break
            except Exception as e:
                logger.error(f"Conversation error: {e}")
                funny_error_prints = [
                    f"⚠️ Oops! Something went sideways: {e} - But I'm resilient like a Nokia phone!",
                    f"⚠️ Technical hiccup detected: {e} - Even AI assistants stub their digital toes sometimes!",
                    f"⚠️ Error in the matrix: {e} - Don't worry, I've seen worse!",
                    f"⚠️ Glitch in my system: {e} - I'm more bug-prone than early Windows!"
                ]
                print(random.choice(funny_error_prints))
                
                # Graceful error recovery with humor
                error_messages = [
                    "I encountered a small hiccup! Like when you forget your password 5 times in a row.",
                    "Sorry, I had a minor brain freeze! Even AI needs a moment sometimes.",
                    "Technical difficulties! I'm rebooting my personality matrix.",
                    "Oops! That was embarrassing. Good thing I don't blush... or do I?",
                    "Minor malfunction detected! I'm like a computer, but with feelings... sort of."
                ]
                self.speak(error_messages[consecutive_failures % len(error_messages)])
                consecutive_failures += 1
                
                # Reset if too many errors
                if consecutive_failures > 5:
                    print("🔄 Too many errors detected. Resetting...")
                    consecutive_failures = 0
                    time.sleep(2)
        
        # Save memory at end of conversation
        print("💾 Saving conversation...")
        self.save_memory()
    
    def main_menu(self):
        """Display main menu and handle user choices"""
        while True:
            print("\n" + "="*50)
            print("ADVANCED AI ASSISTANT")
            print("="*50)
            print("1. Register New User (Face + Voice)")
            print("2. Face Recognition Login")
            print("3. Voice Recognition Login")
            print("4. Start Voice Conversation")
            print("5. Text Chat with GPT")
            print("6. Execute System Command")
            print("7. PC Control Help & Commands")
            print("8. Test PC Control")
            print("9. View Memory/Statistics")
            print("10. Change Voice Settings")
            print("11. List Available Voices")
            print("12. View Camera Feed")
            print("13. Exit")
            print("="*50)
            
            choice = input("Select an option (1-13): ").strip()
            
            if choice == "1":
                username = input("Enter username for registration: ").strip()
                if username:
                    print("Starting face registration...")
                    if self.register_face(username):
                        print("Face registration successful!")
                        print("Starting voice registration...")
                        if self.register_voice(username):
                            print(f"User {username} registered successfully!")
                        else:
                            print("Voice registration failed.")
                    else:
                        print("Face registration failed.")
            
            elif choice == "2":
                user = self.authenticate_face()
                if user:
                    self.current_user = user
                    self.authenticated = True
                    print(f"Welcome back, {user}!")
                    self.speak(f"Welcome back, {user}!")
                else:
                    print("Face authentication failed.")
            
            elif choice == "3":
                user = self.authenticate_voice()
                if user:
                    self.current_user = user
                    self.authenticated = True
                    print(f"Welcome back, {user}!")
                    self.speak(f"Welcome back, {user}!")
                else:
                    print("Voice authentication failed.")
            
            elif choice == "4":
                # if not self.authenticated:  # COMMENTED OUT FOR AI TESTING
                #     print("Please authenticate first.")
                #     continue
                self.start_conversation_mode()
            
            elif choice == "5":
                # if not self.authenticated:  # COMMENTED OUT FOR AI TESTING
                #     print("Please authenticate first.")
                #     continue
                
                print("Text chat mode (type 'exit' to stop)")
                while True:
                    user_input = input("You: ").strip()
                    if user_input.lower() in ['exit', 'quit', 'stop']:
                        break
                    
                    if user_input:
                        response = self.chat_with_gpt(user_input)
                        print(f"Assistant: {response}")
            
            elif choice == "6":
                # if not self.authenticated:  # COMMENTED OUT FOR AI TESTING
                #     print("Please authenticate first.")
                #     continue
                
                command = input("Enter system command: ").strip()
                if command:
                    result = self.execute_system_command(command)
                    print(f"Result: {result}")
            
            elif choice == "7":
                self.show_pc_control_help()
            
            elif choice == "8":
                self.test_pc_control()
            
            elif choice == "9":
                self.show_memory_stats()
            
            elif choice == "10":
                self.voice_settings_menu()
            
            elif choice == "11":
                self.list_available_voices()
            
            elif choice == "12":
                print("Opening camera feed. Press ESC to close.")
                self.view_camera_feed()
            
            elif choice == "13":
                print("Goodbye!")
                self.save_memory()
                break
            
            else:
                print("Invalid choice. Please try again.")
    
    def voice_settings_menu(self):
        """Voice settings submenu"""
        while True:
            print("\n" + "="*40)
            print("VOICE SETTINGS")
            print("="*40)
            print("1. Test Current Voice")
            print("2. Change to ElevenLabs Voice")
            print("3. Change to System Voice")
            print("4. List All Voices")
            print("5. Voice Recommendations")
            print("6. Back to Main Menu")
            print("="*40)
            
            choice = input("Select option (1-6): ").strip()
            
            if choice == "1":
                self.speak("This is how I currently sound. What do you think?")
            
            elif choice == "2":
                self.select_elevenlabs_voice()
            
            elif choice == "3":
                self.select_system_voice()
            
            elif choice == "4":
                self.list_available_voices()
            
            elif choice == "5":
                self.show_voice_recommendations()
            
            elif choice == "6":
                break
            
            else:
                print("Invalid choice. Please try again.")
    
    def select_elevenlabs_voice(self):
        """Select an ElevenLabs voice"""
        if not self.elevenlabs_available:
            print("ElevenLabs is not available. Please check your API key in config.py")
            return
        
        print("\nElevenLabs Natural Voices:")
        print("-" * 30)
        
        elevenlabs_voices = self.available_voices["elevenlabs"]
        for i, (key, voice_info) in enumerate(elevenlabs_voices.items(), 1):
            print(f"{i}. {voice_info['name']} ({voice_info['gender']}) - {voice_info['description']}")
        
        try:
            choice = int(input(f"\nSelect voice (1-{len(elevenlabs_voices)}): "))
            if 1 <= choice <= len(elevenlabs_voices):
                voice_key = list(elevenlabs_voices.keys())[choice - 1]
                if self.change_voice("elevenlabs", voice_key):
                    print(f"Voice changed successfully!")
                else:
                    print("Failed to change voice.")
            else:
                print("Invalid selection.")
        except ValueError:
            print("Please enter a valid number.")
    
    def select_system_voice(self):
        """Select a system voice"""
        print("\nSystem Voices:")
        print("-" * 20)
        
        system_voices = self.available_voices["pyttsx3"]
        if not system_voices:
            print("No system voices available.")
            return
        
        for i, (key, voice_info) in enumerate(system_voices.items(), 1):
            print(f"{i}. {voice_info['name']} ({voice_info['gender']})")
        
        try:
            choice = int(input(f"\nSelect voice (1-{len(system_voices)}): "))
            if 1 <= choice <= len(system_voices):
                voice_key = list(system_voices.keys())[choice - 1]
                if self.change_voice("pyttsx3", voice_key):
                    print(f"Voice changed successfully!")
                else:
                    print("Failed to change voice.")
            else:
                print("Invalid selection.")
        except ValueError:
            print("Please enter a valid number.")
    
    def show_voice_recommendations(self):
        """Show voice recommendations based on use case"""
        print("\n" + "="*50)
        print("VOICE RECOMMENDATIONS")
        print("="*50)
        
        recommendations = [
            ("Professional/Business", "Rachel or Josh - Clear, professional tones"),
            ("Friendly/Casual", "Antoni or Bella - Warm, approachable voices"),
            ("Energetic/Young", "Domi or Elli - Vibrant, expressive voices"),
            ("Authoritative", "Adam or Arnold - Deep, confident voices"),
            ("British Accent", "Charlotte - Sophisticated UK accent"),
            ("Nurturing/Gentle", "Matilda or Bella - Soft, caring tones"),
            ("Quick Testing", "System voices - Fast, no API usage")
        ]
        
        for use_case, recommendation in recommendations:
            print(f"• {use_case}: {recommendation}")
        
        print("\nVoice Commands:")
        print("• Say 'change voice to Rachel' during conversation")
        print("• Say 'switch to male voice' for default male")
        print("• Say 'use British voice' for Charlotte")
        print("• Say 'list voices' to hear available options")
    
    def show_memory_stats(self):
        """Display memory and statistics"""
        print("\n" + "="*50)
        print("MEMORY & STATISTICS")
        print("="*50)
        
        print(f"Registered Users: {len(self.registered_faces)} face(s), {len(self.registered_voices)} voice(s)")
        print(f"Conversation History: {len(self.conversation_history)} entries")
        print(f"Command History: {len(self.command_history)} commands")
        
        if self.current_user and self.current_user in self.user_preferences:
            prefs = self.user_preferences[self.current_user]
            print(f"\nCurrent User Preferences:")
            for key, value in prefs.items():
                print(f"  {key}: {value}")
        
        print(f"\nLearned Patterns: {len(self.learned_patterns)} categories")
        for pattern_type, patterns in self.learned_patterns.items():
            print(f"  {pattern_type}: {len(patterns)} entries")
    
    def run(self, mode=None):
        """Main entry point for the assistant
        Args:
            mode (str, optional): Special mode to run in. Options: 'camera', 'face_register', 'menu'.
        """
        logger.info("Starting Advanced AI Assistant")
        if mode == 'camera':
            self.view_camera_feed()
            return
        elif mode == 'menu':
            try:
                self.main_menu()
            except KeyboardInterrupt:
                pass
            except Exception as e:
                logger.error(f"System error: {e}")
            finally:
                self.save_memory()
                logger.info("Advanced AI Assistant shut down")
            return
        self.start_conversation_mode()


if __name__ == "__main__":
    import sys
    import argparse
    parser = argparse.ArgumentParser(description='Advanced AI Assistant with Face Recognition and PC Control')
    parser.add_argument('--camera', action='store_true', help='Launch directly into camera feed mode')
    parser.add_argument('--face', action='store_true', help='Launch face recognition authentication directly')
    parser.add_argument('--register', metavar='USERNAME', help='Register a new user with the given username')
    parser.add_argument('--menu', action='store_true', help='Show traditional menu interface (default is direct voice mode)')
    args = parser.parse_args()
    assistant = AdvancedAIAssistant()
    if args.camera:
        assistant.run(mode='camera')
    elif args.face:
        user = assistant.authenticate_face()
        if user:
            assistant.authenticated = True
            assistant.current_user = user
            assistant.main_menu()
    elif args.register:
        if assistant.register_face(args.register):
            if input("Would you like to register voice too? (y/n)").lower().startswith('y'):
                assistant.register_voice(args.register)
    elif args.menu:
        assistant.run(mode='menu')
    else:
        assistant.run()
