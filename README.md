# 🎙️ AI Meeting Summarizer

An AI-powered web application that automatically summarizes meeting transcripts or audio recordings into structured summaries, action items, key decisions, and more — built for the hackathon!

---

## 🚀 Features

- 📝 **Smart Summarization** — Converts long meeting transcripts into concise 2-3 sentence summaries
- ✅ **Action Items Extraction** — Automatically identifies tasks with owner names and deadlines
- 🎯 **Key Decisions** — Highlights the most important decisions made in the meeting
- 💬 **Topics Discussed** — Lists all major topics covered
- 🧠 **Meeting Mood Detection** — Classifies the meeting as Productive, Tense, Neutral, or Inconclusive
- 🎙️ **Audio Support** — Upload `.mp3`, `.wav`, or `.m4a` files for automatic transcription
- 📋 **Text Input** — Paste any existing transcript directly into the app

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, Flask |
| AI Summarization | Google Gemini API / Claude API |
| Audio Transcription | OpenAI Whisper |
| Frontend | HTML, CSS, JavaScript |
| Environment Management | python-dotenv |

---

## 📁 Project Structure

```
meeting-summarizer/
├── app.py              # Main Flask server
├── summarizer.py       # AI summarization logic
├── transcriber.py      # Audio transcription logic
├── .env                # API keys (never pushed to GitHub)
├── .env.example        # Template for environment variables
├── .gitignore          # Files ignored by Git
├── requirements.txt    # Python dependencies
└── templates/
    └── index.html      # Frontend UI
```

---

## ⚙️ Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/meeting-summarizer.git
cd meeting-summarizer
```

### 2. Install Python dependencies

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install flask openai python-dotenv pydub SpeechRecognition streamlit anthropic google-generativeai
```

### 3. Set up environment variables

Copy the example file and add your API keys:

```bash
cp .env.example .env
```

Open `.env` and fill in your keys:

```
GEMINI_API_KEY=your_gemini_api_key_here
OPENAI_API_KEY=your_openai_api_key_here
```

### 4. Run the app

```bash
python app.py
```

### 5. Open in browser

```
http://127.0.0.1:5000
```

---

## 🔑 Getting API Keys

| Service | Link | Cost |
|---|---|---|
| Google Gemini | [aistudio.google.com](https://aistudio.google.com) | Free tier available |
| OpenAI (Whisper) | [platform.openai.com](https://platform.openai.com) | Pay as you go |
| Anthropic Claude | [console.anthropic.com](https://console.anthropic.com) | Free credits on signup |

---

## 🧪 Testing the App

Paste this sample transcript to test without an audio file:

> John: Let's finalize the logo by Friday. Sarah: Agreed. I'll send the design files to the client today. John: Also we need to push the app release to next Monday. Sarah: Okay I'll update the dev team. We also discussed the budget — keeping it under 50k for now.

---

## 📊 How It Works

```
User pastes text / uploads audio
        ↓
app.py receives the input
        ↓
transcriber.py converts audio → text (if audio uploaded)
        ↓
summarizer.py sends transcript to AI
        ↓
AI returns structured JSON (summary, tasks, decisions)
        ↓
index.html displays results as clean cards
```

---

## 🙌 Team

Built with ❤️ during a 24-hour hackathon.

---

## 📄 License

MIT License — free to use and modify.
