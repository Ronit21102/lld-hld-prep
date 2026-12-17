import sqlite3
from pathlib import Path

from .base import apply_migrations


class Database:
    """Thin wrapper around one sqlite3 connection shared by the repositories."""

    def __init__(self, path: str | Path):
        self.conn = sqlite3.connect(str(path), check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute("PRAGMA journal_mode=WAL")
        apply_migrations(self.conn)

    def close(self) -> None:
        self.conn.close()
