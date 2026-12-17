from fastapi import APIRouter, Depends

from app.dependencies.auth import require_api_key

from .endpoints import datasets, health, monitoring, prompts, runs, traces

api_router = APIRouter()
api_router.include_router(health.router)

protected = APIRouter(dependencies=[Depends(require_api_key)])
for r in (datasets.router, prompts.router, runs.router, traces.router, monitoring.router):
    protected.include_router(r)
api_router.include_router(protected)
