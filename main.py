from audio_input import record_audio
from feature_extraction import extract_features
from rule_engine import sound_to_code

audio, sr = record_audio()
features = extract_features(audio, sr)

print("\nExtracted Features:")
print(features)

generated_code = sound_to_code(features)

print("\nGenerated Code:\n")
print(generated_code)
