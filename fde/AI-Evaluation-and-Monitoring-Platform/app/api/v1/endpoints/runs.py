import logging
from typing import Annotated

from fastapi import APIRouter, BackgroundTasks, Depends

from app.core.config import Settings, get_settings
from app.dependencies.services import Eval
from app.models import Result, Run
from app.schemas.run import RunComparison, RunCreate
from app.services.eval_service import EvalService

log = logging.getLogger(__name__)
router = APIRouter(prefix="/runs", tags=["runs"])


def _run_in_background(svc: EvalService, run: Run, ds, pr, concurrency: int) -> None:
    try:
        svc.run(ds, pr, run.model, concurrency, run=run)
    except Exception:  # status already persisted as failed
        log.exception("background run %s failed", run.id)


@router.post("", response_model=Run, status_code=201)
def create_run(body: RunCreate, tasks: BackgroundTasks, svc: Eval,
               settings: Annotated[Settings, Depends(get_settings)]):
    ds, pr = svc.resolve(body.dataset_id, body.prompt_id)
    model = body.model or settings.default_model
    concurrency = body.concurrency or settings.eval_concurrency
    if body.background:
        run = svc.create_pending(ds, pr, model)
        tasks.add_task(_run_in_background, svc, run, ds, pr, concurrency)
        return run
    return svc.run(ds, pr, model, concurrency)


@router.get("", response_model=list[Run])
def list_runs(svc: Eval, dataset_id: str | None = None, limit: int = 50):
    return svc.runs.list(dataset_id, limit)


@router.get("/{run_id}", response_model=Run)
def get_run(run_id: str, svc: Eval):
    return svc.get_run(run_id)


@router.get("/{run_id}/results", response_model=list[Result])
def get_results(run_id: str, svc: Eval, failed_only: bool = False):
    svc.get_run(run_id)
    return svc.runs.list_results(run_id, failed_only)


@router.get("/{run_id}/compare/{baseline_id}", response_model=RunComparison)
def compare(run_id: str, baseline_id: str, svc: Eval):
    return svc.compare(run_id, baseline_id)
