from fastapi import FastAPI
from app.routers import health

app = FastAPI(
    title="Async Document Processing API",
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
