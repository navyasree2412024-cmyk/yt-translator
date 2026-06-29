# VoxBridge - YouTube Video Translator
## Complete Setup Guide

---

## STEP 1 — Install Python
Make sure Python 3.9+ is installed.
Download from: https://www.python.org/downloads/

---

## STEP 2 — Install FFmpeg (Required for audio processing)

### Windows:
1. Download from: https://ffmpeg.org/download.html
2. Extract and add to system PATH
   OR use: `winget install ffmpeg`

### Mac:
```
brew install ffmpeg
```

### Linux (Ubuntu):
```
sudo apt install ffmpeg
```

---

## STEP 3 — Set up the project

Open terminal/command prompt in this folder and run:

```bash
# Create a virtual environment (recommended)
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install all dependencies
pip install -r requirements.txt
```

⚠️ NOTE: The first install may take 5-10 minutes.
Whisper model will be downloaded on first run (~140MB for 'base' model).

---

## STEP 4 — Run the app

```bash
python app.py
```

Then open your browser and go to:
**http://localhost:5000**

---

## HOW TO USE

1. Paste any YouTube video URL
2. Select the language you want to hear it in
3. Click "Translate Video"
4. Wait 1-3 minutes (depends on video length)
5. Listen to the translated audio!

---

## SUPPORTED LANGUAGES
English, Hindi, Telugu, Tamil, French, German, Spanish,
Chinese, Arabic, Japanese, Korean, Portuguese, Russian

---

## FREE TOOLS USED
- yt-dlp         → Download YouTube audio (free, open source)
- OpenAI Whisper → Speech-to-text transcription (free, runs locally)
- googletrans    → Translation (free Google Translate)
- gTTS           → Text-to-speech (free Google TTS)
- Flask          → Web server (free, open source)

---

## TROUBLESHOOTING

Problem: "ffmpeg not found"
Fix: Install FFmpeg and add to PATH (see Step 2)

Problem: Translation taking too long
Fix: Shorter videos work faster. Long videos (30+ min) may take 10+ minutes.

Problem: "ModuleNotFoundError"
Fix: Make sure you activated the virtual environment and ran pip install

Problem: googletrans error
Fix: Run: pip install googletrans==4.0.0rc1
