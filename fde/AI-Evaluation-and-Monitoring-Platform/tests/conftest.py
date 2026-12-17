import json

import pytest
from fastapi.testclient import TestClient

from app.core.config import Settings, get_settings
from app.db.session import Database
from app.dependencies.llm import get_provider
from app.main import create_app
from app.models import Check, Dataset, Example, Prompt
from app.repositories import DatasetRepository, PromptRepository, RunRepository, TraceRepository
from app.services.eval_service import EvalService
from app.services.llm_service import MockProvider

ANSWERS = {"capital of France": "The capital is Paris.", "2+2": "4", "json please": '{"a": 1}'}


def responder(user: str) -> str:
    return next((v for k, v in ANSWERS.items() if k in user), "unknown")


@pytest.fixture
def db(tmp_path):
    return Database(tmp_path / "test.db")


@pytest.fixture
def repos(db):
    c = db.conn
    return DatasetRepository(c), PromptRepository(c), RunRepository(c), TraceRepository(c)


@pytest.fixture
def make_eval(repos):
    ds, pr, runs, _ = repos
    return lambda provider: EvalService(ds, pr, runs, provider)


@pytest.fixture
def dataset():
    return Dataset(name="qa", examples=[
        Example(input={"q": "capital of France"}, expected="Paris", checks=[Check(type="contains")]),
        Example(input={"q": "2+2"}, expected="4"),
        Example(input={"q": "json please"}, checks=[Check(type="json_valid")]),
    ])


@pytest.fixture
def prompt():
    return Prompt(name="p", template="Q: {q}")


@pytest.fixture
def settings(tmp_path):
    return Settings(db_path=tmp_path / "api.db", provider="mock", api_key=None, _env_file=None)


@pytest.fixture
def client(settings):
    app = create_app()
    app.dependency_overrides[get_settings] = lambda: settings
    app.dependency_overrides[get_provider] = lambda: MockProvider(lambda u: "Paris")
    return TestClient(app, base_url="http://test/api/v1")
