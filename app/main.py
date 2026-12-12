
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException

from app.core.config import settings
from app.database.connection import initialize_database
from app.models.schemas import DebateRequest, DebateResponse, HealthResponse
from app.services.debate import run_debate


@asynccontextmanager
async def lifespan(app: FastAPI):
    initialize_database()
    yield


app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    lifespan=lifespan,
)


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(status="ok", mode="offline-rule-based")


@app.post("/debate", response_model=DebateResponse)
def debate(request: DebateRequest) -> DebateResponse:
    idea = request.idea.strip()

    if not idea:
        raise HTTPException(status_code=400, detail="Please provide an idea.")

    return run_debate(idea)
