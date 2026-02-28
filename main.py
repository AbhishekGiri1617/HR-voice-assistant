import os
from dotenv import load_dotenv
from utils import record_audio
from stt import transcribe_audio
from tts import speak
from graph import app
from evaluator import evaluate_candidate
from storage import save_candidate

load_dotenv()

state = {
    "messages": [],
    "name": "",
    "phone": "",
    "skills": [],
    "experience_years": 0,
    "finished": False
}

speak("Hello, welcome to our recruitment assistant. Are you looking for a job today?")

while True:
    audio_file = record_audio()
    user_text = transcribe_audio(audio_file)

    print("🧑 Candidate:", user_text)

    state["messages"].append({"role": "user", "content": user_text})

    state = app.invoke(state)

    assistant_reply = state["messages"][-1]["content"]
    speak(assistant_reply)

    if "thank you for your time" in assistant_reply.lower():
        break

evaluation = evaluate_candidate(state["messages"])
save_candidate(evaluation)

print("\n✅ Candidate Saved & Scored")