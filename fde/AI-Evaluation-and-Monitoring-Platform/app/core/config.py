from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="EVALMON_", env_file=".env", extra="ignore")

    app_name: str = "evalmon"
    db_path: Path = Path("evalmon.db")
    provider: Literal["openai", "mock"] = "openai"
    openai_api_key: str | None = None  # falls back to OPENAI_API_KEY inside the provider
    default_model: str = "gpt-4o-mini"
    judge_model: str = "gpt-4o-mini"
    eval_concurrency: int = 4
    api_key: str | None = None  # if set, clients must send X-API-Key
    cors_origins: list[str] = ["http://localhost:5173"]


@lru_cache
def get_settings() -> Settings:
    return Settings()
