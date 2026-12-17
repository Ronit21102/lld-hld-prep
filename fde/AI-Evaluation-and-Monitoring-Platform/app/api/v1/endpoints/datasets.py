from fastapi import APIRouter

from app.core.exceptions import NotFoundError
from app.dependencies.db import DatasetRepo
from app.models import Dataset
from app.schemas.dataset import DatasetCreate, DatasetListItem

router = APIRouter(prefix="/datasets", tags=["datasets"])


@router.post("", response_model=Dataset, status_code=201)
def create_dataset(body: DatasetCreate, repo: DatasetRepo):
    return repo.add(Dataset(name=body.name, examples=body.examples))


@router.get("", response_model=list[DatasetListItem])
def list_datasets(repo: DatasetRepo):
    return repo.list()


@router.get("/{dataset_id}", response_model=Dataset)
def get_dataset(dataset_id: str, repo: DatasetRepo):
    ds = repo.get(dataset_id)
    if not ds:
        raise NotFoundError("dataset not found")
    return ds
