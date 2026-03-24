# The Empathy Engine 🎙️

A cutting-edge service that dynamically modulates the vocal characteristics of synthesized speech based on the detected emotion of the source text. 

The Empathy Engine successfully bridges the gap between text-based sentiment and expressive human-like audio output. Standard monotonically delivered text-to-speech gets upgraded to a vibrant, emotionally resonant sound capable of demonstrating true empathy.

## Features & Implemented Objectives

This project meets the core requirements and successfully tackles **all Bonus Objectives & Stretch Goals**:

- **Emotion Detection:** Analyzes input string and classifies it into 7 granular emotions using Hugging Face's `distilroberta-base`.
- **Vocal Parameter Modulation:** Alters TTS **rate**, **pitch**, and **volume** automatically based on the detected emotion.
- **Granular Emotions (Bonus):** Supports nuanced emotional states (Joy, Anger, Sadness, Surprise, Fear, Disgust, Neutral).
- **Intensity Scaling (Bonus):** Scales the degree of modulation relative to the neural network's confidence score (intensity) for realistic human inflection.
- **SSML Integration (Bonus):** Modulates native SSML prosody parameters by programmatically generating tags with the `edge-tts` API.
- **Web Interface (Bonus):** Features a sleek, modern, glassmorphism UI powered by HTML/CSS and driven by a Python FastAPI backend.
- **Audio Output:** Generates and serves a playable `.mp3` audio file.

---

## Setup & Running the Application

### Prerequisites
- Python 3.9+ 
- `pip` package manager

### Installation

1. Clone the repository and navigate into the directory:
   ```bash
   cd empathy_engine
   ```
2. Create and activate a Virtual Environment (Optional but recommended):
   ```bash
   # Windows
   python -m venv venv
   .\venv\Scripts\activate
   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   *Note: Upon the first run, the transformers library will download the pre-trained DistilRoBERTa model. This may take a minute.*

### Running the Application

1. Start the FastAPI development server from the root of the project:
   ```bash
   uvicorn backend.app:app --reload
   ```
2. Open your web browser and navigate to:
   ```
   http://localhost:8000
   ```
3. Type a sentence into the beautiful web interface, click "Generate Voice", and hear the empathy.

---

## Design Choices: Emotion-to-Voice Mapping

The logic mapping detected emotions to voice parameters utilizes **Intensity Scaling**. The underlying AI model returns a confidence score (`0.0` to `1.0`), which serves as the "intensity" scaler.

Using `edge-tts` (which interfaces with Microsoft's neural TTS engine and supports dynamic SSML modification), the system modifies the `<prosody>` tag adjusting **pitch**, **rate**, and **volume**.

Here is the underlying logic mapping:

| Emotion | Pitch Effect | Rate Effect | Volume Effect | Vocal Characteristic |
|---------|--------------|-------------|---------------|----------------------|
| **Neutral** | 0Hz | +0% | +0% | Standard, objective delivery. |
| **Joy** | +20Hz | +15% | +10% | Higher pitch, faster speech, louder. Sounds energetic and happy. |
| **Anger** | -10Hz | +15% | +20% | Slightly deeper, faster speed, significantly louder. Sounds aggressive. |
| **Sadness** | -20Hz | -20% | -10% | Deep pitch, slowed pacing, slightly quieter. Reflects lethargy or sympathy. |
| **Surprise** | +30Hz | +10% | +10% | Noticeably higher pitch, slightly faster, abrupt. |
| **Fear** | +40Hz | +20% | +0% | Very high pitch, very fast rate. Simulates panic or urgency. |
| **Disgust** | -15Hz | -15% | -5% | Deeper, slower delivery. |

*(All maximum effect values are scaled linearly by the model's confidence probability.)*

### Why `edge-tts` over `pyttsx3`?
While local offline tools like `pyttsx3` are sufficient, they often struggle natively with seamless pitch modulation across all environments (SAPI5 on Windows requires complex XML mapping which lacks universal support). Using `edge-tts` allows us to securely synthesize extremely expressive and realistic neural voices while flawlessly satisfying the **SSML Integration** bonus parameter out of the box.

---

*Thank you for exploring The Empathy Engine.*
