
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class DocumentResponse(BaseModel):
    id: int
    filename: str
    status: str
    task_id: Optional[str] = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class DocumentTextResponse(BaseModel):
    id: int
    filename: str
    status: str
    extracted_text: str

    model_config = ConfigDict(from_attributes=True)
