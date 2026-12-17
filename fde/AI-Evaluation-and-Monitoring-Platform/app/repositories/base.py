import sqlite3
from typing import Generic, TypeVar

from pydantic import BaseModel

T = TypeVar("T", bound=BaseModel)


class BaseRepository(Generic[T]):
    table: str
    model: type[T]

    def __init__(self, conn: sqlite3.Connection):
        self.conn = conn

    def _upsert(self, cols: dict) -> None:
        keys, qs = ", ".join(cols), ", ".join("?" for _ in cols)
        with self.conn:
            self.conn.execute(f"INSERT OR REPLACE INTO {self.table} ({keys}) VALUES ({qs})", tuple(cols.values()))

    def _rows(self, sql: str, args: tuple = ()) -> list[T]:
        return [self.model.model_validate_json(r["body"]) for r in self.conn.execute(sql, args)]

    def get(self, id: str) -> T | None:
        row = self.conn.execute(f"SELECT body FROM {self.table} WHERE id=?", (id,)).fetchone()
        return self.model.model_validate_json(row["body"]) if row else None


class VersionedRepository(BaseRepository[T]):
    """Entities identified by (name, version); `add` assigns the next version."""

    def next_version(self, name: str) -> int:
        row = self.conn.execute(f"SELECT MAX(version) v FROM {self.table} WHERE name=?", (name,)).fetchone()
        return (row["v"] or 0) + 1

    def add(self, obj: T) -> T:
        obj.version = self.next_version(obj.name)  # type: ignore[attr-defined]
        self._upsert(dict(id=obj.id, name=obj.name, version=obj.version,  # type: ignore[attr-defined]
                          body=obj.model_dump_json(), created_at=obj.created_at.isoformat()))  # type: ignore[attr-defined]
        return obj

    def latest(self, name: str) -> T | None:
        rows = self._rows(f"SELECT body FROM {self.table} WHERE name=? ORDER BY version DESC LIMIT 1", (name,))
        return rows[0] if rows else None

    def resolve(self, name_or_id: str) -> T | None:
        return self.latest(name_or_id) or self.get(name_or_id)

    def list(self) -> list[dict]:
        rows = self.conn.execute(f"SELECT id, name, version, created_at FROM {self.table} ORDER BY created_at")
        return [dict(r) for r in rows]
