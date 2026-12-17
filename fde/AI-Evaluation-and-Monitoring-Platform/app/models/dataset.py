from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, Field

from .common import new_id, now

CheckType = Literal["exact_match", "contains", "json_valid", "llm_judge"]


class Check(BaseModel):
    type: CheckType
    value: str | None = None  # exact_match/contains: expected override; llm_judge: rubric
    case_sensitive: bool = False


class Example(BaseModel):
    id: str = Field(default_factory=new_id)
    input: dict[str, Any]
    expected: str | None = None
    checks: list[Check] = Field(default_factory=list)


class Dataset(BaseModel):
    id: str = Field(default_factory=new_id)
    name: str
    version: int = 1
    examples: list[Example]
    created_at: datetime = Field(default_factory=now)
