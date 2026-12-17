from datetime import datetime, timedelta, timezone

from app.models import Trace

from .base import BaseRepository


class TraceRepository(BaseRepository[Trace]):
    table, model = "traces", Trace

    def add(self, t: Trace) -> Trace:
        self._upsert(dict(id=t.id, workflow=t.workflow, model=t.model, status=t.status, latency_ms=t.latency_ms,
                          cost_usd=t.cost_usd, timestamp=t.timestamp.isoformat(), body=t.model_dump_json()))
        return t

    def list(self, workflow: str | None = None, since: datetime | None = None,
             status: str | None = None, limit: int = 100) -> list[Trace]:
        clauses, args = [], []
        for col, val in (("workflow", workflow), ("status", status)):
            if val:
                clauses.append(f"{col}=?"); args.append(val)
        if since:
            clauses.append("timestamp>=?"); args.append(since.isoformat())
        where = f" WHERE {' AND '.join(clauses)}" if clauses else ""
        return self._rows(f"SELECT body FROM traces{where} ORDER BY timestamp DESC LIMIT ?", (*args, limit))

    def window(self, workflow: str, minutes: int) -> list[Trace]:
        since = datetime.now(timezone.utc) - timedelta(minutes=minutes)
        return self.list(workflow=workflow, since=since, limit=1_000_000)

    def workflows(self) -> list[str]:
        return [r["workflow"] for r in self.conn.execute("SELECT DISTINCT workflow FROM traces ORDER BY 1")]
