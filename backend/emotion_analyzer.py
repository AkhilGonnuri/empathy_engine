import random

class EmotionAnalyzer:
    def __init__(self):
        print("Mock EmotionAnalyzer loaded for fast testing.")
        
    def analyze(self, text: str):
        """
        Analyzes the text and returns a dictionary with the primary emotion and its score (intensity).
        """
        text_lower = text.lower()
        if "best day" in text_lower or "joy" in text_lower:
            return {"emotion": "joy", "score": 0.95}
        elif "hate" in text_lower or "angry" in text_lower:
            return {"emotion": "anger", "score": 0.88}
        elif "sad" in text_lower or "cry" in text_lower:
            return {"emotion": "sadness", "score": 0.82}
            
        emotions = ["neutral", "surprise", "fear", "disgust"]
        return {
            "emotion": random.choice(emotions),
            "score": random.uniform(0.5, 0.9)
        }
