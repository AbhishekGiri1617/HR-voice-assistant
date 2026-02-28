import sounddevice as sd
from scipy.io.wavfile import write
import numpy as np
import uuid

def record_audio(duration=7, fs=10000):
    print("🎙 Recording...")
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1)
    sd.wait()
    filename = f"temp_{uuid.uuid4()}.wav"
    write(filename, fs, recording)
    return filename