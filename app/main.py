
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.config import settings
from app.core.redis import create_redis_client
from app.database.base import Base
from app.database.session import engine
from app.models.document import Document
from app.routers import health, documents, tasks

from app.core.logging_config import setup_logging

setup_logging()

Base.metadata.create_all(bind=engine)


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.redis = create_redis_client()

    yield

    app.state.redis.close()


app = FastAPI(
    title=settings.APP_NAME,
    description="An API for uploading and processing documents asynchronously.",
    version="1.0.0",
    lifespan=lifespan
)


@app.get("/")
def root():
    return {
        "message": "Welcome to Async Document Processing API",
        "status": "running"
    }


app.include_router(health.router, prefix="/api/v1")
app.include_router(documents.router, prefix="/api/v1")
app.include_router(tasks.router, prefix="/api/v1")
