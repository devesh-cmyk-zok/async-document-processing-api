
from fastapi import FastAPI

from app.core.config import settings
from app.database.base import Base
from app.database.session import engine
from app.models.document import Document

from app.routers import health, documents


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title=settings.APP_NAME,
    description="An API for uploading and processing documents asynchronously.",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to Async Document Processing API",
        "status": "running"
    }


app.include_router(
    health.router,
    prefix="/api/v1"
)

app.include_router(
    documents.router,
    prefix="/api/v1"
)
