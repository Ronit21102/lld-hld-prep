from pydantic import BaseModel


class PromptCreate(BaseModel):
    name: str
    template: str
    system: str | None = None
