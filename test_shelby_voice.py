
import wave
import sounddevice as sd
from piper import PiperVoice

MODEL_PATH = "models/voices/en_GB-alan-medium.onnx"

print("Loading Shelby's voice...")

voice = PiperVoice.load(MODEL_PATH)

print("Generating speech...")

with wave.open("shelby_test.wav", "wb") as wav_file:
    voice.synthesize_wav(
        "Good evening, Sir. All systems are operational. How may I assist you?",
        wav_file,
    )

print("Playing Shelby's voice...")

with wave.open("shelby_test.wav", "rb") as wav_file:
    sample_rate = wav_file.getframerate()
    channels = wav_file.getnchannels()
    audio = wav_file.readframes(wav_file.getnframes())

import numpy as np

audio_array = np.frombuffer(audio, dtype=np.int16)

if channels > 1:
    audio_array = audio_array.reshape(-1, channels)

sd.play(audio_array, samplerate=sample_rate)
sd.wait()

print("Shelby has finished speaking.")
