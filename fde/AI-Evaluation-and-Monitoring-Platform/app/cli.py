"""CLI entry point: evalmon dataset add | prompt add | run | report | runs | serve."""
import json
from pathlib import Path

import typer

from app.core.config import get_settings
from app.core.exceptions import AppError
from app.db.session import Database
from app.models import Dataset, Example, Prompt, Run
from app.repositories import DatasetRepository, PromptRepository, RunRepository
from app.services.eval_service import EvalService
from app.services.llm_service import build_provider

app = typer.Typer(no_args_is_help=True, help="Minimal AI evaluation & monitoring platform")
dataset_app = typer.Typer(help="Manage datasets")
prompt_app = typer.Typer(help="Manage prompts")
app.add_typer(dataset_app, name="dataset")
app.add_typer(prompt_app, name="prompt")


def _svc() -> EvalService:
    s = get_settings()
    conn = Database(s.db_path).conn
    return EvalService(DatasetRepository(conn), PromptRepository(conn), RunRepository(conn),
                       build_provider(s.provider, s.openai_api_key), s.judge_model)


def _load_examples(path: Path) -> list[Example]:
    return [Example.model_validate(json.loads(l)) for l in path.read_text().splitlines() if l.strip()]


def _print_summary(r: Run) -> None:
    s = r.summary
    typer.echo(f"run {r.id} [{r.status}] model={r.model}")
    typer.echo(f"  pass {s.passed}/{s.total} ({s.pass_rate:.1%})  mean_score={s.mean_score:.3f}  "
               f"p50={s.p50_latency_ms:.0f}ms p95={s.p95_latency_ms:.0f}ms  cost=${s.total_cost_usd:.4f}  "
               f"errors={s.errors}")


@dataset_app.command("add")
def dataset_add(name: str, file: Path):
    """Add a dataset version from a JSONL file (one example per line)."""
    ds = _svc().datasets.add(Dataset(name=name, examples=_load_examples(file)))
    typer.echo(f"dataset {ds.name} v{ds.version} id={ds.id} ({len(ds.examples)} examples)")


@dataset_app.command("list")
def dataset_list():
    for d in _svc().datasets.list():
        typer.echo(f"{d['id']}  {d['name']} v{d['version']}  {d['created_at']}")


@prompt_app.command("add")
def prompt_add(name: str, template: str, system: str | None = typer.Option(None)):
    """Add a prompt version. TEMPLATE uses {field} placeholders from example input."""
    p = _svc().prompts.add(Prompt(name=name, template=template, system=system))
    typer.echo(f"prompt {p.name} v{p.version} id={p.id}")


@app.command()
def run(dataset: str, prompt: str, model: str | None = None, concurrency: int | None = None,
        baseline: str | None = typer.Option(None, help="run id to compare against")):
    """Run an evaluation. DATASET/PROMPT are names (latest version) or ids."""
    s, svc = get_settings(), _svc()
    try:
        ds, pr = svc.resolve(dataset, prompt)
        r = svc.run(ds, pr, model or s.default_model, concurrency or s.eval_concurrency)
        _print_summary(r)
        if baseline:
            typer.echo(svc.compare(r.id, baseline).model_dump_json(indent=2))
    except AppError as e:
        raise typer.BadParameter(e.message)


@app.command()
def report(run_id: str, failed_only: bool = False):
    """Show per-example results for a run."""
    svc = _svc()
    try:
        _print_summary(svc.get_run(run_id))
    except AppError as e:
        raise typer.BadParameter(e.message)
    for res in svc.runs.list_results(run_id, failed_only):
        detail = "; ".join(f"{c.type}:{c.score:.2f}" + (f" ({c.detail})" if c.detail else "") for c in res.checks)
        err = f"  ERROR {res.error}" if res.error else ""
        q = next(iter(res.input.values()), res.input) if len(res.input) == 1 else res.input
        exp = f"  expected={res.expected!r}" if res.expected is not None else ""
        typer.echo(f"  [{'PASS' if res.passed else 'FAIL'}] {res.example_id}  in={str(q)[:50]!r}{exp}  "
                   f"out={res.output[:60]!r}  {detail}{err}")


@app.command()
def runs(dataset: str | None = None):
    """List recent runs."""
    for r in _svc().runs.list(dataset):
        _print_summary(r)


@app.command()
def serve(host: str = "127.0.0.1", port: int = 8000, reload: bool = False):
    """Start the HTTP API."""
    import uvicorn
    uvicorn.run("app.main:app", host=host, port=port, reload=reload)


if __name__ == "__main__":
    app()
