# Shelby Voice Engine Setup

## Requirements

- Windows 10 or later
- Python 3.12
- Working microphone and speakers
- Internet access for initial package and model downloads

## Installation

Clone the repository and open its directory.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Install the Microsoft Visual C++ Redistributable (x64) if required by native audio or inference dependencies.

## Voice configuration

- Speech-to-text: Faster-Whisper
- Recognition model: base.en
- Inference: CPU, int8
- Text-to-speech: Kokoro
- Voice: bm_george
- Speech speed: 0.95
- Audio sample rate: 16,000 Hz for recording; 24,000 Hz for Kokoro playback.

Whisper downloads its model automatically on first use.
Kokoro downloads or initializes its required model and voice assets on first use.

## Audio devices

The current development machine uses:

- Microphone device index: 1
- Speaker device index: 3

Device indices can differ between computers. Check available devices with:

```powershell
python -c "import sounddevice as sd; print(sd.query_devices())"
```

Update MICROPHONE_DEVICE and SPEAKER_DEVICE in shelby_live.py.

## Start Shelby

```powershell
python shelby_live.py
```

Press ENTER to record an eight-second audio segment.
Type `exit` to close the session.

## Run tests

```powershell
python -m pytest -q
```

Voice model files and generated audio recordings are not stored in Git.
They are downloaded or generated locally.
