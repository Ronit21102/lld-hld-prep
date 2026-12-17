import secrets

from fastapi import HTTPException, Security, status
from fastapi.security import APIKeyHeader

api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)


def verify_api_key(provided: str | None, expected: str | None) -> None:
    """No-op when no key is configured; constant-time compare otherwise."""
    if expected is None:
        return
    if not provided or not secrets.compare_digest(provided, expected):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "invalid or missing API key")


__all__ = ["api_key_header", "verify_api_key", "Security"]
