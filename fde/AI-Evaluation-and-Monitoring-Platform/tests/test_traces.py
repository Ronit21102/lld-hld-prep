from datetime import datetime, timedelta, timezone

import pytest
from fastapi.testclient import TestClient

from app.core.config import get_settings
from app.main import create_app


def test_traces_metrics_alerts(client):
    now = datetime.now(timezone.utc)
    traces = [{"workflow": "bot", "model": "gpt-4o-mini", "latency_ms": 100 + i * 100,
               "input_tokens": 1000, "output_tokens": 500,
               "status": "error" if i == 0 else "ok", "timestamp": now.isoformat()} for i in range(10)]
    traces.append({"workflow": "bot", "model": "gpt-4o-mini", "latency_ms": 99999,
                   "timestamp": (now - timedelta(hours=2)).isoformat()})
    assert client.post("/traces/batch", json=traces).json() == {"ingested": 11}
    m = client.get("/metrics/bot", params={"window_minutes": 60}).json()
    assert m["count"] == 10 and m["error_rate"] == 0.1 and m["p95_latency_ms"] == 1000
    assert m["total_cost_usd"] == pytest.approx(10 * (1000 * 0.15 + 500 * 0.60) / 1e6)
    a = client.get("/alerts/bot", params={"max_error_rate": 0.05, "max_p95_ms": 500}).json()
    assert len(a["alerts"]) == 2
    assert client.get("/workflows").json() == ["bot"]
    assert len(client.get("/traces", params={"status": "error"}).json()) == 1


def test_single_trace_cost_override(client):
    t = client.post("/traces", json={"workflow": "w", "model": "x", "latency_ms": 1, "cost_usd": 0.5}).json()
    assert t["cost_usd"] == 0.5


def test_api_key_enforced(settings):
    settings.api_key = "secret"
    app = create_app()
    app.dependency_overrides[get_settings] = lambda: settings
    c = TestClient(app, base_url="http://test/api/v1")
    assert c.get("/health").status_code == 200
    assert c.get("/workflows").status_code == 401
    assert c.get("/workflows", headers={"X-API-Key": "secret"}).status_code == 200
