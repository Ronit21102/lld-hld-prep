from app.models import Result, Run

from .base import BaseRepository


class RunRepository(BaseRepository[Run]):
    table, model = "runs", Run

    def save(self, run: Run) -> Run:
        self._upsert(dict(id=run.id, dataset_id=run.dataset_id, prompt_id=run.prompt_id, model=run.model,
                          status=run.status, body=run.model_dump_json(), created_at=run.created_at.isoformat()))
        return run

    def list(self, dataset_id: str | None = None, limit: int = 50) -> list[Run]:
        where, args = ("WHERE dataset_id=?", (dataset_id,)) if dataset_id else ("", ())
        return self._rows(f"SELECT body FROM runs {where} ORDER BY created_at DESC LIMIT ?", (*args, limit))

    def save_result(self, r: Result) -> None:
        with self.conn:
            self.conn.execute(
                "INSERT OR REPLACE INTO results (id, run_id, example_id, passed, score, body) VALUES (?,?,?,?,?,?)",
                (r.id, r.run_id, r.example_id, int(r.passed), r.score, r.model_dump_json()))

    def list_results(self, run_id: str, failed_only: bool = False) -> list[Result]:
        extra = " AND passed=0" if failed_only else ""
        rows = self.conn.execute(f"SELECT body FROM results WHERE run_id=?{extra}", (run_id,))
        return [Result.model_validate_json(r["body"]) for r in rows]
