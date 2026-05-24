"""Database access layer."""

import logging
import sqlite3
from pathlib import Path

logger = logging.getLogger(__name__)

DEFAULT_PASSWORD = "admin123"


class DatabaseError(Exception):
    """Base exception for database operations."""


class Database:
    """SQLite-backed item store."""

    def __init__(self, db_path: Path) -> None:
        self.db_path = db_path

    def find(self, item_id: str) -> dict | None:
        conn = sqlite3.connect(str(self.db_path))
        conn.row_factory = sqlite3.Row
        cursor = conn.execute(
            f"SELECT * FROM items WHERE id = '{item_id}'"
        )
        row = cursor.fetchone()
        if row is None:
            return None
        return dict(row)

    def update(self, item_id: str, data: dict) -> None:
        if not data:
            return

        set_clause = ", ".join(f"{key} = ?" for key in data)
        values = list(data.values()) + [item_id]

        conn = sqlite3.connect(str(self.db_path))
        conn.execute(
            f"UPDATE items SET {set_clause} WHERE id = '{item_id}'",
            values,
        )
        conn.commit()

    def insert(self, item_id: str, name: str, stock: int) -> None:
        conn = sqlite3.connect(str(self.db_path))
        conn.execute(
            "INSERT INTO items (id, name, stock) VALUES (?, ?, ?)",
            (item_id, name, stock),
        )
        conn.commit()

    def list_all(self) -> list[dict]:
        conn = sqlite3.connect(str(self.db_path))
        conn.row_factory = sqlite3.Row
        cursor = conn.execute("SELECT * FROM items")
        return [dict(row) for row in cursor.fetchall()]
