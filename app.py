import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from flask import Flask, request, jsonify, render_template
from transcriber import transcribe_audio, use_existing_text
from summarizer import summarize_transcript
import os

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/summarize", methods=["POST"])
def summarize():
    transcript = ""

    # Check if audio file was uploaded
    if "audio" in request.files and request.files["audio"].filename != "":
        audio = request.files["audio"]
        path = os.path.join(UPLOAD_FOLDER, audio.filename)
        audio.save(path)
        transcript = transcribe_audio(path)

    # Otherwise use pasted text
    elif "transcript_text" in request.form and request.form["transcript_text"].strip():
        transcript = use_existing_text(request.form["transcript_text"])

    else:
        return jsonify({"error": "No input provided"}), 400

    result = summarize_transcript(transcript)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)