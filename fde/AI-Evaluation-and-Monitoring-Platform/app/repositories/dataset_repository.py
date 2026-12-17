from app.models import Dataset

from .base import VersionedRepository


class DatasetRepository(VersionedRepository[Dataset]):
    table, model = "datasets", Dataset
