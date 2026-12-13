from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database.database import engine
from app.database.base import Base
from app.models import User

from app.core.config import settings
from app.routers import user


@asynccontextmanager
async def lifespan(_: FastAPI):
    """Create the configured database schema when the service starts."""
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="Reusable backend foundation for AI-powered applications",
    lifespan=lifespan,
)

app.include_router(user.router)

@app.get("/")
async def root() -> dict[str, str]:
    return {
        "message": "AI Backend Starter Kit is running!",
        "status": "success"
    }


@app.get("/health")
async def health_check() -> dict[str, str]:
    return {
        "status": "healthy"
    }
