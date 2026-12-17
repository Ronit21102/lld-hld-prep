from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, Field

from app.models import WorkflowMetrics


class TraceCreate(BaseModel):
    workflow: str
    model: str
    latency_ms: float
    input: str | None = None
    output: str | None = None
    input_tokens: int = 0
    output_tokens: int = 0
    cost_usd: float | None = None  # estimated from pricing when omitted
    status: Literal["ok", "error"] = "ok"
    error: str | None = None
    metadata: dict[str, Any] = Field(default_factory=dict)
    timestamp: datetime | None = None


class BatchIngestResponse(BaseModel):
    ingested: int


class AlertThresholds(BaseModel):
    max_error_rate: float = 0.05
    max_p95_ms: float = 5000
    max_avg_cost_usd: float = 0.05


class AlertResponse(BaseModel):
    metrics: WorkflowMetrics
    alerts: list[str]
