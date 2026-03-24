import edge_tts
import uuid
import os

class TTSEngine:
    def __init__(self, output_dir="output_audio", voice="en-US-AriaNeural"):
        self.output_dir = output_dir
        self.voice = voice # Default Microsoft voice
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def _get_prosody_params(self, emotion: str, score: float):
        """
        Calculates SSML prosody parameters (pitch, rate, volume) based on emotion and intensity (score).
        The score acts as an intensity scaler (0.0 to 1.0).
        """
        # Base adjustments applied at max intensity (1.0)
        # We scale the base adjustment by the score to satisfy the "Intensity Scaling" bonus.
        mapping = {
            "neutral":  {"pitch": 0, "rate": 0, "volume": 0},
            "joy":      {"pitch": 20, "rate": 15, "volume": 10},
            "anger":    {"pitch": -10, "rate": 15, "volume": 20},
            "sadness":  {"pitch": -20, "rate": -20, "volume": -10},
            "surprise": {"pitch": 30, "rate": 10, "volume": 10},
            "fear":     {"pitch": 40, "rate": 20, "volume": 0},
            "disgust":  {"pitch": -15, "rate": -15, "volume": -5}
        }
        
        params = mapping.get(emotion, mapping["neutral"])
        
        def format_modifier(val, max_val, unit="%"):
            scaled_val = int(val * score)
            sign = "+" if scaled_val >= 0 else ""
            return f"{sign}{scaled_val}{unit}"

        return {
            "pitch": format_modifier(params["pitch"], params["pitch"], "Hz"),
            "rate": format_modifier(params["rate"], params["rate"], "%"),
            "volume": format_modifier(params["volume"], params["volume"], "%")
        }

    async def generate_speech(self, text: str, emotion: str, score: float) -> str:
        """
        Generates SSML from text, calls edge-tts to synthesize audio, and returns the file path.
        """
        params = self._get_prosody_params(emotion, score)
        
        # Build raw text into edge-tts parameters
        # Edge-tts supports setting rate, pitch, and volume directly on the Communicate object, 
        # which internally constructs the SSML structure
        communicate = edge_tts.Communicate(
            text=text,
            voice=self.voice,
            rate=params["rate"],
            pitch=params["pitch"],
            volume=params["volume"]
        )
        
        filename = f"{uuid.uuid4().hex}.mp3"
        filepath = os.path.join(self.output_dir, filename)
        
        await communicate.save(filepath)
        return filepath
