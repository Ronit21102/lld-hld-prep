"""Offline evaluation: dataset x prompt x model -> scored results + run summary."""
import statistics
from concurrent.futures import ThreadPoolExecutor

from app.core.exceptions import NotFoundError
from app.models import Dataset, Example, Prompt, Result, Run, RunSummary
from app.models.common import now
from app.repositories import DatasetRepository, PromptRepository, RunRepository
from app.schemas.run import RunComparison

from .check_service import CheckService, default_checks
from .llm_service import LLMProvider
from .stats import percentile


def summarize(results: list[Result]) -> RunSummary:
    if not results:
        return RunSummary()
    lat = [r.latency_ms for r in results]
    passed = sum(r.passed for r in results)
    return RunSummary(total=len(results), passed=passed, pass_rate=passed / len(results),
                      mean_score=statistics.fmean(r.score for r in results),
                      p50_latency_ms=percentile(lat, 50), p95_latency_ms=percentile(lat, 95),
                      total_cost_usd=sum(r.cost_usd for r in results),
                      errors=sum(1 for r in results if r.error))


def compare_runs(baseline: Run, candidate: Run) -> RunComparison:
    b, c = baseline.summary, candidate.summary
    return RunComparison(
        pass_rate_delta=c.pass_rate - b.pass_rate, mean_score_delta=c.mean_score - b.mean_score,
        p95_latency_delta_ms=c.p95_latency_ms - b.p95_latency_ms, cost_delta_usd=c.total_cost_usd - b.total_cost_usd,
        regressed=c.pass_rate < b.pass_rate or c.mean_score < b.mean_score - 1e-9)


class EvalService:
    def __init__(self, datasets: DatasetRepository, prompts: PromptRepository, runs: RunRepository,
                 provider: LLMProvider, judge_model: str = "gpt-4o-mini"):
        self.datasets, self.prompts, self.runs, self.provider = datasets, prompts, runs, provider
        self.checks = CheckService(provider, judge_model)

    # -- lookups ----------------------------------------------------------------
    def resolve(self, dataset: str, prompt: str) -> tuple[Dataset, Prompt]:
        ds, pr = self.datasets.resolve(dataset), self.prompts.resolve(prompt)
        if not ds:
            raise NotFoundError(f"dataset {dataset!r} not found")
        if not pr:
            raise NotFoundError(f"prompt {prompt!r} not found")
        return ds, pr

    def get_run(self, run_id: str) -> Run:
        run = self.runs.get(run_id)
        if not run:
            raise NotFoundError(f"run {run_id!r} not found")
        return run

    # -- execution --------------------------------------------------------------
    def create_pending(self, ds: Dataset, pr: Prompt, model: str) -> Run:
        return self.runs.save(Run(dataset_id=ds.id, prompt_id=pr.id, model=model))

    def evaluate_example(self, run: Run, prompt: Prompt, ex: Example) -> Result:
        user = prompt.template.format(**ex.input)
        try:
            c = self.provider.complete(run.model, prompt.system, user)
        except Exception as e:  # record provider failure, keep the run going
            return Result(run_id=run.id, example_id=ex.id, input=ex.input, expected=ex.expected, output="",
                          checks=[], passed=False, score=0.0, latency_ms=0.0, error=f"{type(e).__name__}: {e}")
        checks = [self.checks.run(ch, ex, c.text) for ch in default_checks(ex)]
        score = statistics.fmean(cr.score for cr in checks) if checks else 1.0
        return Result(run_id=run.id, example_id=ex.id, input=ex.input, expected=ex.expected, output=c.text, checks=checks,
                      passed=all(cr.passed for cr in checks), score=score, latency_ms=c.latency_ms,
                      input_tokens=c.input_tokens, output_tokens=c.output_tokens, cost_usd=c.cost_usd)

    def run(self, ds: Dataset, pr: Prompt, model: str, concurrency: int = 4, run: Run | None = None) -> Run:
        run = run or Run(dataset_id=ds.id, prompt_id=pr.id, model=model)
        run.status = "running"
        self.runs.save(run)
        try:
            with ThreadPoolExecutor(max_workers=concurrency) as pool:
                results = list(pool.map(lambda ex: self.evaluate_example(run, pr, ex), ds.examples))
            for r in results:
                self.runs.save_result(r)
            run.summary, run.status = summarize(results), "completed"
        except Exception:
            run.status = "failed"
            raise
        finally:
            run.finished_at = now()
            self.runs.save(run)
        return run

    def compare(self, run_id: str, baseline_id: str) -> RunComparison:
        return compare_runs(self.get_run(baseline_id), self.get_run(run_id))
