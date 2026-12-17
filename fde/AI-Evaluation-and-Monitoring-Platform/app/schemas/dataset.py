from datetime import datetime

from pydantic import BaseModel

from app.models import Example


class DatasetCreate(BaseModel):
    name: str
    examples: list[Example]


class DatasetListItem(BaseModel):
    id: str
    name: str
    version: int
    created_at: datetime
