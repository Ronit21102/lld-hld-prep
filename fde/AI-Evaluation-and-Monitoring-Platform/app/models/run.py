from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, Field

from .common import new_id, now
from .dataset import CheckType

RunStatus = Literal["pending", "running", "completed", "failed"]


class CheckResult(BaseModel):
    type: CheckType
    passed: bool
    score: float
    detail: str | None = None


class Result(BaseModel):
    id: str = Field(default_factory=new_id)
    run_id: str
    example_id: str
    input: dict[str, Any] = Field(default_factory=dict)
    expected: str | None = None
    output: str
    checks: list[CheckResult]
    passed: bool
    score: float
    latency_ms: float
    input_tokens: int = 0
    output_tokens: int = 0
    cost_usd: float = 0.0
    error: str | None = None


class RunSummary(BaseModel):
    total: int = 0
    passed: int = 0
    pass_rate: float = 0.0
    mean_score: float = 0.0
    p50_latency_ms: float = 0.0
    p95_latency_ms: float = 0.0
    total_cost_usd: float = 0.0
    errors: int = 0


class Run(BaseModel):
    id: str = Field(default_factory=new_id)
    dataset_id: str
    prompt_id: str
    model: str
    status: RunStatus = "pending"
    summary: RunSummary = Field(default_factory=RunSummary)
    created_at: datetime = Field(default_factory=now)
    finished_at: datetime | None = None
