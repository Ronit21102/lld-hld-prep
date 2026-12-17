from datetime import datetime

from pydantic import BaseModel, Field

from .common import new_id, now


class Prompt(BaseModel):
    id: str = Field(default_factory=new_id)
    name: str
    version: int = 1
    system: str | None = None
    template: str  # str.format template, e.g. "Q: {question}"
    created_at: datetime = Field(default_factory=now)
