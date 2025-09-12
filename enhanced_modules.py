# Advanced AI Assistant - Enhanced Voice Processing Module
import numpy as np
import librosa
import soundfile as sf
from scipy import signal
from scipy.fft import fft, fftfreq
from typing import List, Tuple, Optional
import pickle
import json
import time
from pathlib import Path

class AdvancedVoiceProcessor:
    """Enhanced voice processing for better recognition and authentication"""
    
    def __init__(self, sample_rate=16000):
        self.sample_rate = sample_rate
        try:
            # Try to import webrtcvad for voice activity detection
            import webrtcvad
            self.vad = webrtcvad.Vad(3)  # Aggressiveness level 3 (most aggressive)
        except ImportError:
            # Fallback: no VAD available
            self.vad = None
        self.frame_duration = 30  # ms
        self.frame_size = int(sample_rate * self.frame_duration / 1000)
    
    def extract_voice_features(self, audio_data: np.ndarray) -> dict:
        """Extract comprehensive voice features for recognition"""
        features = {}
        
        # MFCC features
        mfccs = librosa.feature.mfcc(y=audio_data, sr=self.sample_rate, n_mfcc=13)
        features['mfcc_mean'] = np.mean(mfccs, axis=1)
        features['mfcc_std'] = np.std(mfccs, axis=1)
        features['mfcc_delta'] = np.mean(librosa.feature.delta(mfccs), axis=1)
        
        # Spectral features
        spectral_centroids = librosa.feature.spectral_centroid(y=audio_data, sr=self.sample_rate)[0]
        features['spectral_centroid_mean'] = np.mean(spectral_centroids)
        features['spectral_centroid_std'] = np.std(spectral_centroids)
        
        # Zero crossing rate
        zcr = librosa.feature.zero_crossing_rate(audio_data)[0]
        features['zcr_mean'] = np.mean(zcr)
        features['zcr_std'] = np.std(zcr)
        
        # Chroma features
        chroma = librosa.feature.chroma_stft(y=audio_data, sr=self.sample_rate)
        features['chroma_mean'] = np.mean(chroma, axis=1)
        features['chroma_std'] = np.std(chroma, axis=1)
        
        # Fundamental frequency (pitch)
        pitches, magnitudes = librosa.piptrack(y=audio_data, sr=self.sample_rate)
        pitch_values = []
        for t in range(pitches.shape[1]):
            index = magnitudes[:, t].argmax()
            pitch = pitches[index, t]
            if pitch > 0:
                pitch_values.append(pitch)
        
        if pitch_values:
            features['pitch_mean'] = np.mean(pitch_values)
            features['pitch_std'] = np.std(pitch_values)
            features['pitch_range'] = np.max(pitch_values) - np.min(pitch_values)
        else:
            features['pitch_mean'] = 0
            features['pitch_std'] = 0
            features['pitch_range'] = 0
        
        # Temporal features
        features['duration'] = len(audio_data) / self.sample_rate
        features['energy'] = np.sum(audio_data ** 2)
        features['rms_energy'] = np.sqrt(np.mean(audio_data ** 2))
        
        return features
    
    def preprocess_audio(self, audio_data: np.ndarray) -> np.ndarray:
        """Preprocess audio for better recognition"""
        # Normalize audio
        audio_data = audio_data / np.max(np.abs(audio_data))
        
        # Apply pre-emphasis filter
        pre_emphasis = 0.97
        audio_data = np.append(audio_data[0], audio_data[1:] - pre_emphasis * audio_data[:-1])
        
        # Remove silence using VAD
        audio_data = self.remove_silence(audio_data)
        
        return audio_data
    
    def remove_silence(self, audio_data: np.ndarray) -> np.ndarray:
        """Remove silence from audio using Voice Activity Detection"""
        if self.vad is None:
            return audio_data
            
        # Convert to 16-bit PCM
        audio_int16 = (audio_data * 32767).astype(np.int16)
        
        # Frame the audio
        frame_length = int(self.sample_rate * self.frame_duration / 1000)
        frames = []
        voiced_frames = []
        
        for i in range(0, len(audio_int16) - frame_length, frame_length):
            frame = audio_int16[i:i + frame_length]
            try:
                is_speech = self.vad.is_speech(frame.tobytes(), self.sample_rate)
            except:
                is_speech = True  # Default to keeping frame if VAD fails
            
            frames.append(frame)
            voiced_frames.append(is_speech)
        
        # Reconstruct audio with only voiced frames
        if any(voiced_frames):
            voiced_audio = np.concatenate([frames[i] for i, voiced in enumerate(voiced_frames) if voiced])
            return voiced_audio.astype(np.float32) / 32767
        else:
            return audio_data
    
    def compare_voice_features(self, features1: dict, features2: dict) -> float:
        """Compare two sets of voice features and return similarity score"""
        scores = []
        
        # Compare MFCC features
        mfcc_similarity = self.cosine_similarity(features1['mfcc_mean'], features2['mfcc_mean'])
        scores.append(mfcc_similarity * 0.4)  # Weight: 40%
        
        # Compare spectral centroid
        sc_diff = abs(features1['spectral_centroid_mean'] - features2['spectral_centroid_mean'])
        sc_similarity = max(0, 1 - sc_diff / 1000)  # Normalize
        scores.append(sc_similarity * 0.2)  # Weight: 20%
        
        # Compare pitch features
        pitch_diff = abs(features1['pitch_mean'] - features2['pitch_mean'])
        pitch_similarity = max(0, 1 - pitch_diff / 200)  # Normalize
        scores.append(pitch_similarity * 0.3)  # Weight: 30%
        
        # Compare chroma features
        chroma_similarity = self.cosine_similarity(features1['chroma_mean'], features2['chroma_mean'])
        scores.append(chroma_similarity * 0.1)  # Weight: 10%
        
        return sum(scores)
    
    def cosine_similarity(self, vec1: np.ndarray, vec2: np.ndarray) -> float:
        """Calculate cosine similarity between two vectors"""
        dot_product = np.dot(vec1, vec2)
        norms = np.linalg.norm(vec1) * np.linalg.norm(vec2)
        
        if norms == 0:
            return 0
        
        return dot_product / norms
    
    def create_voice_template(self, audio_samples: List[np.ndarray]) -> dict:
        """Create a voice template from multiple audio samples"""
        all_features = []
        
        for audio in audio_samples:
            preprocessed = self.preprocess_audio(audio)
            features = self.extract_voice_features(preprocessed)
            all_features.append(features)
        
        # Average the features
        template = {}
        feature_keys = all_features[0].keys()
        
        for key in feature_keys:
            if isinstance(all_features[0][key], np.ndarray):
                template[key] = np.mean([f[key] for f in all_features], axis=0)
            else:
                template[key] = np.mean([f[key] for f in all_features])
        
        return template
    
    def authenticate_voice(self, audio_sample: np.ndarray, voice_templates: dict, threshold: float = 0.7) -> Optional[str]:
        """Authenticate voice against stored templates"""
        preprocessed = self.preprocess_audio(audio_sample)
        current_features = self.extract_voice_features(preprocessed)
        
        best_match = None
        best_score = 0
        
        for username, template in voice_templates.items():
            similarity = self.compare_voice_features(current_features, template)
            
            if similarity > best_score and similarity >= threshold:
                best_score = similarity
                best_match = username
        
        return best_match if best_match else None


class EnhancedMemorySystem:
    """Advanced memory system with learning capabilities"""
    
    def __init__(self, memory_dir: Path):
        self.memory_dir = memory_dir
        self.short_term_memory = []
        self.long_term_memory = {}
        self.episodic_memory = []
        self.semantic_memory = {}
        self.procedural_memory = {}
        
    def add_to_short_term(self, item: dict):
        """Add item to short-term memory"""
        self.short_term_memory.append(item)
        
        # Limit short-term memory size
        if len(self.short_term_memory) > 20:
            # Move oldest items to long-term memory
            self.consolidate_memory()
    
    def consolidate_memory(self):
        """Move important items from short-term to long-term memory"""
        # Simple consolidation based on importance scores
        while len(self.short_term_memory) > 15:
            item = self.short_term_memory.pop(0)
            
            # Calculate importance score
            importance = self.calculate_importance(item)
            
            if importance > 0.5:
                # Add to episodic memory
                self.episodic_memory.append(item)
                
                # Extract semantic information
                self.extract_semantic_info(item)
    
    def calculate_importance(self, item: dict) -> float:
        """Calculate importance score for memory consolidation"""
        score = 0.0
        
        # Recency boost
        age_hours = (item.get('timestamp', 0) - time.time()) / 3600
        score += max(0, 1 - age_hours / 24) * 0.3
        
        # Interaction type boost
        if item.get('type') == 'command':
            score += 0.4
        elif item.get('type') == 'preference':
            score += 0.6
        elif item.get('type') == 'conversation':
            score += 0.2
        
        # Emotional content boost
        emotional_words = ['love', 'hate', 'excited', 'angry', 'happy', 'sad', 'frustrated']
        content = item.get('content', '').lower()
        if any(word in content for word in emotional_words):
            score += 0.3
        
        return min(score, 1.0)
    
    def extract_semantic_info(self, item: dict):
        """Extract semantic information from memory items"""
        content = item.get('content', '').lower()
        
        # Extract preferences
        if 'like' in content or 'prefer' in content:
            if 'preferences' not in self.semantic_memory:
                self.semantic_memory['preferences'] = []
            self.semantic_memory['preferences'].append(item)
        
        # Extract skills/procedures
        if any(word in content for word in ['how to', 'procedure', 'steps', 'method']):
            if 'procedures' not in self.semantic_memory:
                self.semantic_memory['procedures'] = []
            self.semantic_memory['procedures'].append(item)
        
        # Extract facts
        if any(word in content for word in ['is', 'are', 'fact', 'information']):
            if 'facts' not in self.semantic_memory:
                self.semantic_memory['facts'] = []
            self.semantic_memory['facts'].append(item)
    
    def retrieve_relevant_memories(self, query: str, limit: int = 5) -> List[dict]:
        """Retrieve memories relevant to a query"""
        relevant_memories = []
        query_lower = query.lower()
        
        # Search through all memory types
        all_memories = (
            self.short_term_memory + 
            self.episodic_memory + 
            list(self.long_term_memory.values())
        )
        
        for memory in all_memories:
            content = memory.get('content', '').lower()
            
            # Simple keyword matching (could be enhanced with NLP)
            score = 0
            for word in query_lower.split():
                if word in content:
                    score += 1
            
            if score > 0:
                memory['relevance_score'] = score
                relevant_memories.append(memory)
        
        # Sort by relevance and return top results
        relevant_memories.sort(key=lambda x: x.get('relevance_score', 0), reverse=True)
        return relevant_memories[:limit]
    
    def learn_from_interaction(self, interaction: dict):
        """Learn patterns from user interactions"""
        # Add to short-term memory
        self.add_to_short_term(interaction)
        
        # Update procedural memory (command patterns)
        if interaction.get('type') == 'command':
            command = interaction.get('content', '')
            success = interaction.get('success', False)
            
            if command not in self.procedural_memory:
                self.procedural_memory[command] = {'count': 0, 'success_rate': 0}
            
            self.procedural_memory[command]['count'] += 1
            current_successes = self.procedural_memory[command]['success_rate'] * (self.procedural_memory[command]['count'] - 1)
            new_successes = current_successes + (1 if success else 0)
            self.procedural_memory[command]['success_rate'] = new_successes / self.procedural_memory[command]['count']
    
    def save_memory(self):
        """Save memory to persistent storage"""
        memory_data = {
            'short_term': self.short_term_memory,
            'long_term': self.long_term_memory,
            'episodic': self.episodic_memory,
            'semantic': self.semantic_memory,
            'procedural': self.procedural_memory,
            'timestamp': time.time()
        }
        
        memory_file = self.memory_dir / 'enhanced_memory.json'
        with open(memory_file, 'w') as f:
            json.dump(memory_data, f, indent=2, default=str)
    
    def load_memory(self):
        """Load memory from persistent storage"""
        memory_file = self.memory_dir / 'enhanced_memory.json'
        
        if memory_file.exists():
            try:
                with open(memory_file, 'r') as f:
                    memory_data = json.load(f)
                
                self.short_term_memory = memory_data.get('short_term', [])
                self.long_term_memory = memory_data.get('long_term', {})
                self.episodic_memory = memory_data.get('episodic', [])
                self.semantic_memory = memory_data.get('semantic', {})
                self.procedural_memory = memory_data.get('procedural', {})
                
            except Exception as e:
                print(f"Error loading memory: {e}")


if __name__ == "__main__":
    # Test the voice processor
    processor = AdvancedVoiceProcessor()
    print("Advanced Voice Processor initialized successfully!")
    
    # Test the memory system
    memory_dir = Path("data/memory")
    memory_dir.mkdir(exist_ok=True)
    memory = EnhancedMemorySystem(memory_dir)
    print("Enhanced Memory System initialized successfully!")
