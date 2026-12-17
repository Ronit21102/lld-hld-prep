# evalmon — minimal AI evaluation & monitoring platform

Two halves sharing one SQLite store:

1. **Offline evaluation** — versioned datasets + prompts, run against a model, scored by
   automated checks (`exact_match`, `contains`, `json_valid`, `llm_judge`), summarized
   (pass rate, score, p50/p95 latency, cost) and compared against a baseline run.
2. **Live monitoring** — ingest production traces, compute per-workflow metrics over a
   time window, and fire threshold alerts on error rate / p95 latency / cost.

## Setup

```bash
python3 -m venv .venv && .venv/bin/pip install -e ".[dev]"
cp .env.example .env                  # set OPENAI_API_KEY, or EVALMON_PROVIDER=mock for offline
```

All settings are read from env / `.env` with the `EVALMON_` prefix (see `app/core/config.py`).

## Offline eval (CLI)

```bash
evalmon dataset add qa examples/qa.jsonl
evalmon prompt add answer "{question}" --system "Answer concisely."
evalmon run qa answer --model gpt-4o-mini            # prints run id + summary
evalmon report <run_id> --failed-only
evalmon prompt add answer "Think step by step, then answer: {question}"   # -> v2
evalmon run qa answer --baseline <run_id>            # regression diff vs baseline
```

Dataset JSONL format (one example per line):

```json
{"input": {"question": "..."}, "expected": "Paris", "checks": [{"type": "contains"}]}
{"input": {"question": "..."}, "checks": [{"type": "llm_judge", "value": "rubric text"}]}
```

If `checks` is omitted and `expected` is present, `exact_match` is used.

## API

```bash
evalmon serve            # http://127.0.0.1:8000/docs  (all routes under /api/v1)
```

Set `EVALMON_API_KEY` to require an `X-API-Key` header on every route except `/health`.

| Method | Path | Purpose |
|---|---|---|
| POST | `/datasets`, `/prompts` | create a new version |
| POST | `/runs` | run eval (`background: true` to poll later) |
| GET | `/runs/{id}`, `/runs/{id}/results?failed_only=1` | results |
| GET | `/runs/{id}/compare/{baseline_id}` | regression check |
| POST | `/traces`, `/traces/batch` | ingest production traces |
| GET | `/metrics/{workflow}?window_minutes=60` | count, error rate, p50/p95, cost |
| GET | `/alerts/{workflow}` | threshold alerts |

Example trace:

```bash
curl -X POST localhost:8000/api/v1/traces -H 'content-type: application/json' -d '{
  "workflow": "support-bot", "model": "gpt-4o-mini", "latency_ms": 820,
  "input_tokens": 1200, "output_tokens": 300, "status": "ok"}'
```

Cost is estimated from `providers.PRICING` when not supplied.

## Tests

```bash
.venv/bin/pytest
```

## Layout

```
app/
  main.py                    create_app(): FastAPI + exception handlers + /api/v1 router
  api/v1/router.py           aggregates endpoints; applies API-key dependency
  api/v1/endpoints/          datasets, prompts, runs, traces, monitoring, health (thin HTTP layer)
  core/config.py             Settings (pydantic-settings, EVALMON_* env)
  core/security.py           API-key verification
  core/exceptions.py         AppError/NotFoundError -> JSON error responses
  models/                    domain models (Dataset, Prompt, Run, Result, Trace, ...)
  schemas/                   request/response bodies (DatasetCreate, RunCreate, TraceCreate, ...)
  services/eval_service.py   offline eval loop, summary, baseline comparison
  services/check_service.py  exact_match / contains / json_valid / llm_judge
  services/monitoring_service.py  trace ingest, windowed metrics, alerts
  services/llm_service.py    LLMProvider protocol, OpenAIProvider, MockProvider, pricing
  repositories/              one repository per entity over a shared sqlite3 connection
  db/session.py, db/base.py  Database wrapper; applies migrations/*.sql
  dependencies/              FastAPI Depends wiring (db, llm, services, auth)
  cli.py                     typer CLI (uses the same services as the API)
migrations/001_initial.sql
tests/
```

Request flow: endpoint -> service -> repository -> sqlite. Endpoints never touch SQL;
services never import FastAPI.

## Where this goes next

- Queue-backed runs (Redis/Celery or SQS) instead of in-process threads; per-provider rate limiting
- Postgres + object storage for traces; sampling and PII redaction at ingest
- Human-review queue fed by low-confidence `llm_judge` results and sampled production traces
- Convert flagged traces into dataset examples (close the loop prod -> eval set)
- Scheduled regression runs on prompt/model change with pass/fail gates
