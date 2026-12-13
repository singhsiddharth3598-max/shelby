import numpy as np
import sounddevice as sd

from app.voice.activation.voice_state_manager import VoiceStateManager
from app.voice.conversation.voice_orchestrator import VoiceOrchestrator
from app.voice.synthesis.kokoro_tts_provider import KokoroTTSProvider
from app.voice.synthesis.tts_engine import TTSEngine
from app.voice.transcription.faster_whisper_provider import (
    FasterWhisperSTTProvider,
)
from app.voice.transcription.stt_engine import STTEngine


MICROPHONE_DEVICE = 1
SPEAKER_DEVICE = 3
SAMPLE_RATE = 16000
RECORD_SECONDS = 8


def main():
    print("\nInitializing Shelby...")

    sd.default.device = (MICROPHONE_DEVICE, SPEAKER_DEVICE)

    print("Loading speech recognition...")
    stt_engine = STTEngine(
        FasterWhisperSTTProvider(
            model_name="base.en",
            device="cpu",
            compute_type="int8",
        )
    )

    print("Loading Shelby's voice...")
    tts_engine = TTSEngine(
        KokoroTTSProvider(
            voice="bm_george",
            speed=0.95,
        )
    )

    state_manager = VoiceStateManager()
    state_manager.wake()

    orchestrator = VoiceOrchestrator(
        state_manager=state_manager,
        stt_engine=stt_engine,
        tts_engine=tts_engine,
    )

    print("\nShelby is ready, Sir.")
    tts_engine.speak(
        "Good evening, Sir. I am Shelby. "
        "All systems are operational. How may I assist you?"
    )

    while True:
        try:
            print("\nPress ENTER to speak, or type 'exit' to leave.")
            command = input("> ").strip().lower()

            if command == "exit":
                tts_engine.speak("Certainly, Sir. Until next time.")
                break

            print(f"\nListening for {RECORD_SECONDS} seconds...")

            audio = sd.rec(
                int(RECORD_SECONDS * SAMPLE_RATE),
                samplerate=SAMPLE_RATE,
                channels=1,
                dtype="float32",
                device=MICROPHONE_DEVICE,
            )
            sd.wait()

            audio = np.squeeze(audio)

            print("\nShelby is transcribing...")
            transcript = stt_engine.transcribe(audio)

            if not transcript:
                print("I couldn't hear anything clearly, Sir.")
                tts_engine.speak(
                    "I beg your pardon, Sir. "
                    "I couldn't quite catch that."
                )
                continue

            print(f"\nYou: {transcript}")

            result = orchestrator.handle_text(transcript)

            if result["type"] == "turn":
                print(f"\nShelby: {result['response']}")
            elif result.get("response"):
                print(f"\nShelby: {result['response']}")
                tts_engine.speak(result["response"])
            else:
                print("\nShelby is standing by.")

        except KeyboardInterrupt:
            print("\n\nConversation interrupted.")
            break
        except Exception as error:
            print(f"\nAn error occurred: {error}")
            break

    print("\nShelby session ended.")


if __name__ == "__main__":
    main()