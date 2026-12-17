from functools import lru_cache
from typing import Annotated

from fastapi import Depends

from app.core.config import Settings, get_settings
from app.db.session import Database
from app.repositories import DatasetRepository, PromptRepository, RunRepository, TraceRepository


@lru_cache
def _database(path: str) -> Database:
    return Database(path)


def get_db(settings: Annotated[Settings, Depends(get_settings)]) -> Database:
    return _database(str(settings.db_path))


DB = Annotated[Database, Depends(get_db)]


def get_dataset_repo(db: DB) -> DatasetRepository:
    return DatasetRepository(db.conn)


def get_prompt_repo(db: DB) -> PromptRepository:
    return PromptRepository(db.conn)


def get_run_repo(db: DB) -> RunRepository:
    return RunRepository(db.conn)


def get_trace_repo(db: DB) -> TraceRepository:
    return TraceRepository(db.conn)


DatasetRepo = Annotated[DatasetRepository, Depends(get_dataset_repo)]
PromptRepo = Annotated[PromptRepository, Depends(get_prompt_repo)]
RunRepo = Annotated[RunRepository, Depends(get_run_repo)]
TraceRepo = Annotated[TraceRepository, Depends(get_trace_repo)]
