from fastapi import APIRouter

from app.dependencies.services import Monitoring
from app.models import Trace
from app.schemas.trace import BatchIngestResponse, TraceCreate

router = APIRouter(prefix="/traces", tags=["traces"])


@router.post("", response_model=Trace, status_code=201)
def ingest_trace(body: TraceCreate, svc: Monitoring):
    return svc.ingest(body)


@router.post("/batch", response_model=BatchIngestResponse, status_code=201)
def ingest_traces(bodies: list[TraceCreate], svc: Monitoring):
    return BatchIngestResponse(ingested=svc.ingest_batch(bodies))


@router.get("", response_model=list[Trace])
def list_traces(svc: Monitoring, workflow: str | None = None, status: str | None = None, limit: int = 100):
    return svc.traces.list(workflow=workflow, status=status, limit=limit)
