
from app.voice.synthesis.kokoro_tts_provider import KokoroTTSProvider
from app.voice.synthesis.tts_engine import TTSEngine


def main():
    provider = KokoroTTSProvider(
        voice="bm_george",
        speed=0.95,
    )

    engine = TTSEngine(provider=provider)

    engine.speak(
        "Good evening, Sir. "
        "I am Shelby. All systems are operational. "
        "How may I assist you today?"
    )


if __name__ == "__main__":
    main()
