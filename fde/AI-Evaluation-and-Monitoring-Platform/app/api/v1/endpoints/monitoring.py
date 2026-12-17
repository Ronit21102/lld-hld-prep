from typing import Annotated

from fastapi import APIRouter, Depends

from app.dependencies.services import Monitoring
from app.models import WorkflowMetrics
from app.schemas.trace import AlertResponse, AlertThresholds

router = APIRouter(tags=["monitoring"])


@router.get("/workflows", response_model=list[str])
def list_workflows(svc: Monitoring):
    return svc.traces.workflows()


@router.get("/metrics/{workflow}", response_model=WorkflowMetrics)
def metrics(workflow: str, svc: Monitoring, window_minutes: int = 60):
    return svc.metrics(workflow, window_minutes)


@router.get("/alerts/{workflow}", response_model=AlertResponse)
def alerts(workflow: str, svc: Monitoring, th: Annotated[AlertThresholds, Depends()], window_minutes: int = 60):
    m, a = svc.alerts(workflow, window_minutes, th)
    return AlertResponse(metrics=m, alerts=a)
