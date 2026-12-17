from typing import Annotated

from fastapi import Depends

from app.core.config import Settings, get_settings
from app.services.eval_service import EvalService
from app.services.monitoring_service import MonitoringService

from .db import DatasetRepo, PromptRepo, RunRepo, TraceRepo
from .llm import Provider


def get_eval_service(datasets: DatasetRepo, prompts: PromptRepo, runs: RunRepo, provider: Provider,
                     settings: Annotated[Settings, Depends(get_settings)]) -> EvalService:
    return EvalService(datasets, prompts, runs, provider, settings.judge_model)


def get_monitoring_service(traces: TraceRepo) -> MonitoringService:
    return MonitoringService(traces)


Eval = Annotated[EvalService, Depends(get_eval_service)]
Monitoring = Annotated[MonitoringService, Depends(get_monitoring_service)]
