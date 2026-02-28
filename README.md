# 🎙️ HR Voice Assistant (LangGraph + GPT-OSS-120B)

A real-time AI-powered HR voice assistant that conducts candidate screening through conversation, evaluates responses intelligently, and stores structured candidate data in JSON format.

## 🚀 Features

* 🎤 Real-time microphone recording (terminal-based)
* 🗣️ Speech-to-Text using Groq Whisper
* 🧠 Conversational intelligence via GPT-OSS-120B
* 🧭 Stateful workflow powered by LangGraph
* 📦 Structured validation using Pydantic
* 🏆 AI-based candidate scoring (communication + technical + overall)
* 💾 Automatic JSON storage of evaluated candidates

---

## 🏗️ Tech Stack

* LangChain
* LangGraph
* GPT-OSS-120B
* Groq (Whisper STT + TTS)
* Pydantic
* Python (Terminal-based)

---

## 📂 How It Works

1. Assistant greets candidate
2. Collects name, phone, skills, and experience
3. Asks candidate to rate their skills
4. Evaluates conversation quality
5. Generates structured candidate profile
6. Saves results in `candidates.json`

---

## ▶️ Run Locally

```bash
pip install -r requirements.txt
python main.py
```

Make sure to set in .env file:

* `GROQ_API_KEY` 

---

## 📊 Sample Output

```json
{
  "name": "John Doe",
  "communication_score": 8,
  "technical_score": 9,
  "overall_score": 85,
  "summary": "Strong backend developer with solid Python experience."
}
```
---

**Built as a stateful, multi-modal AI screening system demonstrating real-world conversational agent orchestration.**
