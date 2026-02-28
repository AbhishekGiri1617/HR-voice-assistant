from groq import Groq
import os

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def speak(text):
    print(f"\n🤖 HR Assistant: {text}\n")

    response = client.audio.speech.create(
        model="canopylabs/orpheus-v1-english",
        voice="autumn",
        input=text,
        response_format = "wav"
    )

    with open("response.mp3", "wb") as f:
        f.write(response.read())

    os.system("start response.mp3")  # Windows