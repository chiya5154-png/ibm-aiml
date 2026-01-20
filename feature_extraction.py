import librosa
import numpy as np

def extract_features(audio, sr):
    return {
        "volume": float(np.mean(librosa.feature.rms(y=audio))),
        "tempo": float(librosa.beat.tempo(y=audio, sr=sr)[0]),
        "zero_crossing": float(np.mean(librosa.feature.zero_crossing_rate(audio)))
    }
