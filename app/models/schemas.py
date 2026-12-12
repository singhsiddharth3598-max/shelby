from pydantic import BaseModel, Field


class DebateRequest(BaseModel):
    idea: str = Field(min_length=1, max_length=4000)


class DebateResponse(BaseModel):
    conversation_id: int
    idea: str
    original: str
    shadow: str
    synthesis: str
    mode: str


class HealthResponse(BaseModel):
    status: str
    mode: str
