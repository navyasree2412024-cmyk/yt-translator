from flask import Flask, request, jsonify, send_file, render_template
import yt_dlp
import whisper
from deep_translator import GoogleTranslator
from gtts import gTTS
import os
import uuid

app = Flask(__name__)
AUDIO_DIR = "static/audio"
os.makedirs(AUDIO_DIR, exist_ok=True)

print("Loading Whisper model... (this may take a minute on first run)")
model = whisper.load_model("base")
print("Whisper model loaded!")

LANGUAGES = {
    "en": "English",
    "hi": "Hindi",
    "te": "Telugu",
    "ta": "Tamil",
    "fr": "French",
    "de": "German",
    "es": "Spanish",
    "zh-CN": "Chinese",
    "ar": "Arabic",
    "ja": "Japanese",
    "ko": "Korean",
    "pt": "Portuguese",
    "ru": "Russian",
}

@app.route("/")
def index():
    return render_template("index.html", languages=LANGUAGES)

@app.route("/translate", methods=["POST"])
def translate_video():
    data = request.json
    youtube_url = data.get("url", "").strip()
    target_lang = data.get("target_lang", "en")

    if not youtube_url:
        return jsonify({"error": "Please provide a YouTube URL"}), 400

    job_id = str(uuid.uuid4())[:8]
    raw_audio_path = f"{AUDIO_DIR}/{job_id}_raw.mp3"
    output_audio_path = f"{AUDIO_DIR}/{job_id}_translated.mp3"

    try:
        print(f"[{job_id}] Downloading audio...")
        ydl_opts = {
            "format": "bestaudio/best",
            "outtmpl": f"{AUDIO_DIR}/{job_id}_raw.%(ext)s",
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "128",
            }],
            "quiet": True,
        }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(youtube_url, download=True)
            video_title = info.get("title", "Unknown Video")

        print(f"[{job_id}] Transcribing audio...")
        result = model.transcribe(raw_audio_path)
        original_text = result["text"]
        detected_lang = result["language"]
        print(f"[{job_id}] Detected language: {detected_lang}")

        print(f"[{job_id}] Translating to {target_lang}...")
        translated_text = GoogleTranslator(source='auto', target=target_lang).translate(original_text)

        print(f"[{job_id}] Generating speech...")
        tts = gTTS(text=translated_text, lang=target_lang, slow=False)
        tts.save(output_audio_path)

        if os.path.exists(raw_audio_path):
            os.remove(raw_audio_path)

        print(f"[{job_id}] Done!")
        return jsonify({
            "success": True,
            "job_id": job_id,
            "video_title": video_title,
            "detected_language": LANGUAGES.get(detected_lang, detected_lang),
            "original_text": original_text[:500] + ("..." if len(original_text) > 500 else ""),
            "translated_text": translated_text[:500] + ("..." if len(translated_text) > 500 else ""),
            "audio_url": f"/static/audio/{job_id}_translated.mp3"
        })

    except Exception as e:
        for f in [raw_audio_path, output_audio_path]:
            if os.path.exists(f):
                os.remove(f)
        print(f"[{job_id}] Error: {str(e)}")
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)