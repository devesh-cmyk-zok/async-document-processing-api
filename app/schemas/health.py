from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: str
    message: str
    application: str
