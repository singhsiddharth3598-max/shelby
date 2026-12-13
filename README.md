# Shadow AI — Stage 1 local prototype

A deliberately limited, offline-first prototype demonstrating two distinct response styles,
a debate workflow, synthesis, a FastAPI endpoint, and local SQLite conversation history.

**Important:** This is a deterministic/rule-based prototype, not a locally reasoning LLM.
It makes no network or external model calls. Stage 2 can replace the persona response
functions with an actual model and research tools.

## Requirements

- Python 3.12 or newer (3.11 may also work)
- Windows, macOS, or Linux

## Setup (Windows PowerShell)

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
python run.py
```

If PowerShell blocks activation, run this once in the current terminal:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Run

Open http://127.0.0.1:8000/docs and try `POST /debate`.
Example body:

```json
{
  "idea": "I want to start a medical tourism business connecting American patients with hospitals in India."
}
```

Health check: http://127.0.0.1:8000/health

## Tests

In a second terminal with the virtual environment activated:

```powershell
pytest -q
```

## Data

SQLite database is created automatically at `data/shadow_ai.db`.
Conversation history is local to this machine.

## Stage 1 boundaries

- No API key, LLM, internet search, telephony, microphone, speakers, IoT, or cloud deployment.
- The prototype uses simple rules and templates. It does not learn new facts from conversations.
- Do not use its output as factual, legal, medical, or financial advice.

## Stage 1 — Local Development

### Activate environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### Install dependencies

```powershell
pip install -r requirements.txt
```

### Run Shelby

```powershell
python run.py
```

### API documentation

```text
http://127.0.0.1:8000/docs
```

### Run all tests

```powershell
python -m pytest -v
```

### Run memory API tests

```powershell
python -m pytest tests/test_memory_api.py -v
```

### Validate Python syntax

```powershell
python -m compileall app tests
```

### Stage 1 architecture

See [Stage 1 Architecture](docs/STAGE_1_ARCHITECTURE.md).
