from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from pydantic import BaseModel

from app.database import Base, SessionLocal, engine
from app.routers.questions import router as questions_router
from app.routers.sessions import router as sessions_router
from app.seed import seed_questions


class HealthResponse(BaseModel):
    status: str
    service: str


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    Base.metadata.create_all(bind=engine)

    with SessionLocal() as database_session:
        seed_questions(database_session)

    yield


app = FastAPI(
    title="English Practice API",
    description="A backend service for interactive English practice sessions.",
    version="0.1.0",
    lifespan=lifespan,
)

app.include_router(sessions_router)
app.include_router(questions_router)


@app.get("/", include_in_schema=False)
def root() -> dict[str, str]:
    return {
        "message": "English Practice API",
        "documentation": "/docs",
    }


@app.get("/health", response_model=HealthResponse, tags=["System"])
def health_check() -> HealthResponse:
    return HealthResponse(
        status="ok",
        service="English Practice API",
    )