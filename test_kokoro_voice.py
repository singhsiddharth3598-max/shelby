
import numpy as np
import sounddevice as sd
import soundfile as sf
from kokoro import KPipeline

TEXT = (
    "Good evening, Sir. All systems are operational. "
    "I've reviewed the available information and I'm ready "
    "to assist you. What shall we work on today?"
)

VOICES = [
    ("bm_george", "George"),
    ("bm_lewis", "Lewis"),
    ("bm_daniel", "Daniel"),
]

print("Initializing Kokoro British English pipeline...")
pipeline = KPipeline(lang_code="b")

for voice_id, voice_name in VOICES:
    print(f"\nGenerating voice: {voice_name} ({voice_id})")

    chunks = []

    for _, _, audio in pipeline(TEXT, voice=voice_id, speed=0.95):
        if hasattr(audio, "cpu"):
            audio = audio.cpu().numpy()

        chunks.append(np.asarray(audio, dtype=np.float32))

    if not chunks:
        print(f"No audio generated for {voice_name}")
        continue

    audio_data = np.concatenate(chunks)

    filename = f"shelby_{voice_id}.wav"
    sf.write(filename, audio_data, 24000)

    print(f"Playing {voice_name}...")

    sd.play(audio_data, samplerate=24000)
    sd.wait()

    print(f"Saved: {filename}")

print("\nAll voice auditions completed.")
