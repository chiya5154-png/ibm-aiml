import sounddevice as sd
import numpy as np

def record_audio(duration=5, fs=22050):
    print("Recording...")
    audio = sd.rec(int(duration * fs), samplerate=fs, channels=1)
    sd.wait()
    print("Recording finished.")
    return audio.flatten(), fs
