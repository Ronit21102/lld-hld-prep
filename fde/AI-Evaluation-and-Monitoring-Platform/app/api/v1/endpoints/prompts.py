from fastapi import APIRouter

from app.core.exceptions import NotFoundError
from app.dependencies.db import PromptRepo
from app.models import Prompt
from app.schemas.prompt import PromptCreate

router = APIRouter(prefix="/prompts", tags=["prompts"])


@router.post("", response_model=Prompt, status_code=201)
def create_prompt(body: PromptCreate, repo: PromptRepo):
    return repo.add(Prompt(name=body.name, template=body.template, system=body.system))


@router.get("", response_model=list[dict])
def list_prompts(repo: PromptRepo):
    return repo.list()


@router.get("/{prompt_id}", response_model=Prompt)
def get_prompt(prompt_id: str, repo: PromptRepo):
    p = repo.get(prompt_id)
    if not p:
        raise NotFoundError("prompt not found")
    return p
