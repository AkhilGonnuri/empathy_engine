from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel
import os
import asyncio

from backend.emotion_analyzer import EmotionAnalyzer
from backend.tts_engine import TTSEngine

app = FastAPI(title="The Empathy Engine API")

# Initialize models and engines
# Note: we initialize the model here so it's loaded once upon startup
print("Initializing Emotion Analyzer... (This may take a moment to download the model if first run)")
analyzer = EmotionAnalyzer()
tts = TTSEngine(output_dir="output_audio")

# Define the request body schema
class SynthesisRequest(BaseModel):
    text: str

@app.post("/api/synthesize")
async def synthesize_text(req: SynthesisRequest):
    if not req.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty.")
        
    try:
        # 1. Analyze Emotion
        analysis = analyzer.analyze(req.text)
        emotion = analysis["emotion"]
        score = analysis["score"]
        
        # 2. Generate Audio
        audio_path = await tts.generate_speech(req.text, emotion, score)
        
        # 3. Return metadata along with the audio file location
        # The frontend will fetch the audio file from the static mount below
        return {
            "status": "success",
            "emotion": emotion,
            "intensity": score,
            "message": "Audio synthesized successfully.",
            "audio_url": f"/{audio_path}"
        }
    except Exception as e:
        print("Error during synthesis:", str(e))
        raise HTTPException(status_code=500, detail=str(e))

# Ensure output directory exists before mounting
os.makedirs("output_audio", exist_ok=True)
app.mount("/output_audio", StaticFiles(directory="output_audio"), name="output_audio")

# Mount frontend
app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")
