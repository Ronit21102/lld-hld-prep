import json

from app.models import Check, Dataset, Example
from app.services.check_service import CheckService
from app.services.eval_service import compare_runs
from app.services.llm_service import MockProvider
from conftest import responder


def test_run_all_pass(make_eval, dataset, prompt):
    svc = make_eval(MockProvider(responder))
    ds, pr = svc.datasets.add(dataset), svc.prompts.add(prompt)
    run = svc.run(ds, pr, "gpt-4o-mini", concurrency=2)
    assert run.status == "completed"
    assert (run.summary.total, run.summary.passed, run.summary.pass_rate) == (3, 3, 1.0)
    assert run.summary.total_cost_usd > 0
    assert len(svc.runs.list_results(run.id)) == 3
    assert svc.get_run(run.id).summary.passed == 3


def test_failures_and_regression(make_eval, dataset, prompt):
    good_svc = make_eval(MockProvider(responder))
    ds, pr = good_svc.datasets.add(dataset), good_svc.prompts.add(prompt)
    good = good_svc.run(ds, pr, "gpt-4o-mini")
    bad = make_eval(MockProvider(lambda u: "nope")).run(ds, pr, "gpt-4o-mini")
    assert bad.summary.passed == 0
    failed = good_svc.runs.list_results(bad.id, failed_only=True)
    assert len(failed) == 3 and failed[0].checks[0].detail
    cmp = compare_runs(good, bad)
    assert cmp.regressed and cmp.pass_rate_delta == -1.0
    assert good_svc.compare(bad.id, good.id).regressed


def test_provider_error_recorded(make_eval, dataset, prompt):
    def boom(_):
        raise RuntimeError("rate limited")
    svc = make_eval(MockProvider(boom))
    run = svc.run(svc.datasets.add(dataset), svc.prompts.add(prompt), "gpt-4o-mini")
    assert run.status == "completed" and run.summary.errors == 3 and run.summary.passed == 0


def test_llm_judge_check():
    judge = MockProvider(lambda u: json.dumps({"score": 0.8, "reason": "good"}))
    res = CheckService(judge).run(Check(type="llm_judge", value="rubric"), Example(input={"q": "x"}), "answer")
    assert res.passed and res.score == 0.8 and res.detail == "good"
    assert "RUBRIC:\nrubric" in judge.calls[0][2]


def test_llm_judge_unparseable():
    res = CheckService(MockProvider(lambda u: "meh")).run(Check(type="llm_judge"), Example(input={}), "x")
    assert not res.passed and "unparseable" in res.detail


def test_versioning_and_resolve(repos):
    datasets = repos[0]
    a = datasets.add(Dataset(name="qa", examples=[]))
    b = datasets.add(Dataset(name="qa", examples=[]))
    assert (a.version, b.version) == (1, 2)
    assert datasets.latest("qa").id == b.id
    assert datasets.resolve(a.id).id == a.id and datasets.resolve("qa").id == b.id
