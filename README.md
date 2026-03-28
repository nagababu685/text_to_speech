# The Empathy Engine
A dynamic Text-to-Speech service that brings emotional depth to synthesized speech.

## Description
Standard Text-to-Speech (TTS) systems often sound robotic and lack the emotional nuance required to build trust and rapport in human-AI interactions. The Empathy Engine bridges this gap by automatically detecting the sentiment and underlying emotion in a given text and dynamically adjusting vocal parameters (pitch, rate, and volume) to match that emotion.

## Features & Deliverables Met
- **Core Requirement: Text Input:** A REST API (`/api/synthesize`) and a responsive web frontend accept user text.
- **Core Requirement: Emotion Detection:** Uses Hugging Face's `transformers` library (`bhadresh-savani/distilbert-base-uncased-emotion`) to classify text into 6 granular emotions (Joy, Anger, Fear, Sadness, Surprise, Love) plus a Neutral fallback.
- **Core Requirement: Vocal Parameter Modulation:** Modulates Rate (speed), Pitch (tone), and Volume via the `edge-tts` API simultaneously based on detected emotion.
- **Bonus: Granular Emotions:** Supports 6 specific emotions rather than just positive/neutral/negative.
- **Bonus: Intensity Scaling:** Modulations are scaled by the confidence of the emotion detection algorithm. A higher confidence produces a more intense voice change.
- **Bonus: Web Interface:** Includes a beautiful frontend using glassmorphism and modern gradient animations built on top of FastAPI to quickly test inputs and hear the dynamically generated audio.
- **Audio Output:** Provides immediate playback of high-quality `.mp3` files via the browser and API.

## Design Choices & Emotion-to-Voice Mapping
We use the `edge-tts` library to hook into Microsoft Edge's Neural TTS models because it offers natively configurable parameters through Python variables without needing an explicit API key subscription. The backend maps emotional states to discrete audio shifts mimicking how a real person sounds when feeling those emotions.

**Mapping Logic:**
* **Joy**: `+15% Rate`, `+10Hz Pitch`, `+10% Volume` — Faster, higher tone to simulate excitement.
* **Anger**: `+10% Rate`, `-15Hz Pitch`, `+20% Volume` — Quick, low, and loud.
* **Fear**: `+20% Rate`, `+20Hz Pitch`, `-10% Volume` — Very fast with a high pitch, softer volume.
* **Sadness**: `-20% Rate`, `-15Hz Pitch`, `-10% Volume` — Slowed down, lower pitch, quiet.
* **Surprise**: `+10% Rate`, `+30Hz Pitch`, `+0% Volume` — Noticeably higher pitch shift.
* **Love**: `-10% Rate`, `-5Hz Pitch`, `neutral Volume` — Slightly slower and softer tone.

## Setup & Running the Service
Follow these steps to set up and run the service locally:

### 1. Prerequisites
- Python 3.8+ (Development used Python 3.12)
- It's recommended to use a virtual environment.

### 2. Installation
Clone this repository and open a terminal in the project directory, then run:

```bash
# Create and activate a virtual environment (Windows)
python -m venv venv
.\venv\Scripts\activate

# Install the required dependencies
pip install -r requirements.txt
```

*(Note: The first time you run the application, the Hugging Face emotion classification model (`distilbert`) will download automatically. This might take a few moments depending on your network).*

### 3. Run the Service
Start the FastAPI server via Uvicorn:
```bash
uvicorn main:app --reload
```

### 4. Open the Interface
Open a web browser and navigate to: `http://localhost:8000/`

Enter any phrase into the text box and click "Generate Neural Speech" to see and immediately hear the dynamically adjusted TTS output!
