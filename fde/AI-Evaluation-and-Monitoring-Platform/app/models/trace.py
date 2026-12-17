from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, Field

from .common import new_id, now


class Trace(BaseModel):
    id: str = Field(default_factory=new_id)
    workflow: str
    model: str
    input: str | None = None
    output: str | None = None
    latency_ms: float
    input_tokens: int = 0
    output_tokens: int = 0
    cost_usd: float = 0.0
    status: Literal["ok", "error"] = "ok"
    error: str | None = None
    metadata: dict[str, Any] = Field(default_factory=dict)
    timestamp: datetime = Field(default_factory=now)


class WorkflowMetrics(BaseModel):
    workflow: str
    window_minutes: int
    count: int
    error_rate: float
    p50_latency_ms: float
    p95_latency_ms: float
    total_cost_usd: float
    avg_cost_usd: float
