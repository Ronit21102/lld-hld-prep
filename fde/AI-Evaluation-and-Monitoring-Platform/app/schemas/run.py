from pydantic import BaseModel, Field


class RunCreate(BaseModel):
    dataset_id: str
    prompt_id: str
    model: str | None = None  # defaults to settings.default_model
    concurrency: int | None = Field(default=None, ge=1, le=32)
    background: bool = False


class RunComparison(BaseModel):
    pass_rate_delta: float
    mean_score_delta: float
    p95_latency_delta_ms: float
    cost_delta_usd: float
    regressed: bool
