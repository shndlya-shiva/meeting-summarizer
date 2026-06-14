import google.generativeai as genai
import json
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.0-flash")

def summarize_transcript(transcript_text):
    prompt = f"""
    You are an expert meeting analyst. Analyze the following meeting transcript and return ONLY a JSON object with this exact structure, no markdown, no extra text:

    {{
        "summary": "2-3 sentence overview of the meeting",
        "key_decisions": ["decision 1", "decision 2"],
        "action_items": [
            {{"task": "task description", "owner": "person name or Team", "deadline": "mentioned deadline or TBD"}}
        ],
        "topics_discussed": ["topic 1", "topic 2"],
        "meeting_mood": "Productive / Tense / Neutral / Inconclusive",
        "follow_up_needed": true
    }}

    Transcript: 
    {transcript_text}
    """

    response = model.generate_content(prompt)
    raw = response.text
    clean = raw.replace("```json", "").replace("```", "").strip()
    return json.loads(clean)