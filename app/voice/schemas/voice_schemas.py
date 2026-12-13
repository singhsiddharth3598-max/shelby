from enum import Enum
from pydantic import BaseModel, Field

class VoiceState(str, Enum):
    STANDBY = "standby"
    ACTIVE = "active"

class VoiceStatusResponse(BaseModel):
    state: VoiceState
    wake_phrase: str = "Hey Shelby, wake up"
    sleep_phrases: list[str] = Field(default_factory=lambda: ["Hey Shelby, go to sleep", "stop listening"])

class TranscriptRequest(BaseModel):
    text: str = Field(min_length=1, max_length=4000)

class VoiceTurnResponse(BaseModel):
    transcript: str
    response: str
    conversation_id: int
    state: VoiceState
