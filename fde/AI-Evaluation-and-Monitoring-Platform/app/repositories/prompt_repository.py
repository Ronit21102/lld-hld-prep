from app.models import Prompt

from .base import VersionedRepository


class PromptRepository(VersionedRepository[Prompt]):
    table, model = "prompts", Prompt
