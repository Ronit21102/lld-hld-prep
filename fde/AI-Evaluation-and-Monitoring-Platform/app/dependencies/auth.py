from typing import Annotated

from fastapi import Depends, Security

from app.core.config import Settings, get_settings
from app.core.security import api_key_header, verify_api_key


def require_api_key(settings: Annotated[Settings, Depends(get_settings)],
                    key: Annotated[str | None, Security(api_key_header)]) -> None:
    verify_api_key(key, settings.api_key)
