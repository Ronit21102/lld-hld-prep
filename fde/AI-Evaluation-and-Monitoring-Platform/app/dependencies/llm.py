from functools import lru_cache
from typing import Annotated

from fastapi import Depends

from app.core.config import Settings, get_settings
from app.services.llm_service import LLMProvider, build_provider


@lru_cache
def _provider(kind: str, api_key: str | None) -> LLMProvider:
    return build_provider(kind, api_key)


def get_provider(settings: Annotated[Settings, Depends(get_settings)]) -> LLMProvider:
    return _provider(settings.provider, settings.openai_api_key)


Provider = Annotated[LLMProvider, Depends(get_provider)]
