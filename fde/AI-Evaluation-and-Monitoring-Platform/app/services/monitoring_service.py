"""Live-trace ingestion, windowed metrics and threshold alerts."""
from app.models import Trace, WorkflowMetrics
from app.repositories import TraceRepository
from app.schemas.trace import AlertThresholds, TraceCreate

from .llm_service import estimate_cost
from .stats import percentile


def compute_metrics(workflow: str, traces: list[Trace], window_minutes: int) -> WorkflowMetrics:
    n, lat, cost = len(traces), [t.latency_ms for t in traces], sum(t.cost_usd for t in traces)
    return WorkflowMetrics(workflow=workflow, window_minutes=window_minutes, count=n,
                           error_rate=(sum(t.status == "error" for t in traces) / n) if n else 0.0,
                           p50_latency_ms=percentile(lat, 50), p95_latency_ms=percentile(lat, 95),
                           total_cost_usd=cost, avg_cost_usd=(cost / n) if n else 0.0)


def check_alerts(m: WorkflowMetrics, th: AlertThresholds) -> list[str]:
    if m.count == 0:
        return []
    alerts = []
    if m.error_rate > th.max_error_rate:
        alerts.append(f"error_rate {m.error_rate:.1%} > {th.max_error_rate:.1%}")
    if m.p95_latency_ms > th.max_p95_ms:
        alerts.append(f"p95_latency {m.p95_latency_ms:.0f}ms > {th.max_p95_ms:.0f}ms")
    if m.avg_cost_usd > th.max_avg_cost_usd:
        alerts.append(f"avg_cost ${m.avg_cost_usd:.4f} > ${th.max_avg_cost_usd:.4f}")
    return alerts


class MonitoringService:
    def __init__(self, traces: TraceRepository):
        self.traces = traces

    def ingest(self, body: TraceCreate) -> Trace:
        data = body.model_dump(exclude_none=True)
        if body.cost_usd is None:
            data["cost_usd"] = estimate_cost(body.model, body.input_tokens, body.output_tokens)
        return self.traces.add(Trace(**data))

    def ingest_batch(self, bodies: list[TraceCreate]) -> int:
        return len([self.ingest(b) for b in bodies])

    def metrics(self, workflow: str, window_minutes: int = 60) -> WorkflowMetrics:
        return compute_metrics(workflow, self.traces.window(workflow, window_minutes), window_minutes)

    def alerts(self, workflow: str, window_minutes: int, th: AlertThresholds) -> tuple[WorkflowMetrics, list[str]]:
        m = self.metrics(workflow, window_minutes)
        return m, check_alerts(m, th)
