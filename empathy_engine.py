import asyncio
import os
import uuid
import re
from transformers import pipeline
from edge_tts.communicate import Communicate

class EmpathyEngine:
    def __init__(self):
        # Initialize the emotion detection pipeline
        # Using a popular, lightweight emotion classification model
        print("Loading emotion classification model...")
        self.emotion_classifier = pipeline(
            "text-classification", 
            model="bhadresh-savani/distilbert-base-uncased-emotion", 
            # return_all_scores=False is default but might be deprecated, so we just use the default
        )
        print("Model loaded successfully.")
        
        # Voice mapping configurations
        # edge-tts supports rate, pitch, and volume percent/Hz changes
        self.emotion_voice_map = {
            "joy": {"rate": "+15%", "pitch": "+10Hz", "volume": "+10%"},
            "anger": {"rate": "+10%", "pitch": "-15Hz", "volume": "+20%"},
            "fear": {"rate": "+20%", "pitch": "+20Hz", "volume": "-10%"},
            "sadness": {"rate": "-20%", "pitch": "-15Hz", "volume": "-10%"},
            "surprise": {"rate": "+10%", "pitch": "+30Hz", "volume": "+0%"},
            "love": {"rate": "-10%", "pitch": "-5Hz", "volume": "+0%"},
            "neutral": {"rate": "+0%", "pitch": "+0Hz", "volume": "+0%"}
        }

    def detect_emotion(self, text: str):
        # Classify emotion
        results = self.emotion_classifier(text)
        # result looks like: [{'label': 'joy', 'score': 0.998}]
        best_emotion = results[0]['label']
        confidence = results[0]['score']
        return best_emotion, confidence

    def calculate_intensity_modifiers(self, base_config, confidence):
        # Bonus: Intensity Scaling. If confidence is very high, push it further.
        # If confidence is lower, closer to 0%, it should be more neutral.
        
        def scale_str(val_str, is_hz=False):
            if val_str == "+0%" or val_str == "+0Hz":
                return val_str
            
            # Extract sign and number
            match = re.match(r"([+-])(\d+)", val_str)
            if not match:
                return val_str
                
            sign = match.group(1)
            num = int(match.group(2))
            
            # Scale val based on confidence (assumed to be 0.4 to 1.0 generally)
            # Max intensity is at 1.0 confidence
            scaled_val = int(num * confidence)
            
            if scaled_val == 0:
                return "+0%" if not is_hz else "+0Hz"
            suffix = "%" if not is_hz else "Hz"
            return f"{sign}{str(scaled_val)}{suffix}"

        return {
            "rate": scale_str(base_config["rate"], False),
            "pitch": scale_str(base_config["pitch"], True),
            "volume": scale_str(base_config["volume"], False)
        }

    async def synthesize_speech(self, text: str, output_path: str):
        emotion, confidence = self.detect_emotion(text)
        
        # Get base mapping
        base_config = self.emotion_voice_map.get(emotion, self.emotion_voice_map["neutral"])
        
        # Scale by intensity 
        final_config = self.calculate_intensity_modifiers(base_config, confidence)
        
        # Create communication with Edge TTS
        # Common English voices: en-US-AriaNeural (female)
        voice = "en-US-AriaNeural"
        
        communicate = Communicate(
            text=text, 
            voice=voice,
            rate=final_config["rate"],
            pitch=final_config["pitch"],
            volume=final_config["volume"]
        )
        
        await communicate.save(output_path)
        
        return {
            "emotion": emotion,
            "confidence": confidence,
            "voice_parameters": final_config,
            "output_path": output_path
        }

empathy_engine = EmpathyEngine()
