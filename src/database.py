"""Database access layer with parameterized queries."""

from __future__ import annotations

import logging
import sqlite3
from pathlib import Path
from typing import Optional

logger = logging.getLogger(__name__)


class DatabaseError(Exception):
    """Base exception for database operations."""


class Database:
    """SQLite-backed item store with safe parameterized queries."""

    def __init__(self, db_path: Path) -> None:
        self.db_path = db_path

    def _get_connection(self) -> sqlite3.Connection:
        """Create a new database connection."""
        conn = sqlite3.connect(str(self.db_path))
        conn.row_factory = sqlite3.Row
        return conn

    def find(self, item_id: str) -> Optional[dict]:
        """Look up an item by its unique ID.

        Args:
            item_id: The item identifier.

        Returns:
            dict or None: The item record, or None if not found.
        """
        with self._get_connection() as conn:
            cursor = conn.execute(
                "SELECT * FROM items WHERE id = ?", (item_id,)
            )
            row = cursor.fetchone()
            if row is None:
                return None
            return dict(row)

    def update(self, item_id: str, data: dict) -> None:
        """Update fields on an existing item.

        Args:
            item_id: The item identifier.
            data: Key-value pairs to set.
        """
        if not data:
            return

        set_clause = ", ".join(f"{key} = ?" for key in data)
        values = list(data.values()) + [item_id]

        with self._get_connection() as conn:
            conn.execute(
                f"UPDATE items SET {set_clause} WHERE id = ?",
                values,
            )
            conn.commit()

    def insert(self, item_id: str, name: str, stock: int) -> None:
        """Insert a new item into the database.

        Args:
            item_id: Unique item identifier.
            name: Human-readable item name.
            stock: Initial stock quantity.
        """
        with self._get_connection() as conn:
            conn.execute(
                "INSERT INTO items (id, name, stock) VALUES (?, ?, ?)",
                (item_id, name, stock),
            )
            conn.commit()

    def list_all(self) -> list[dict]:
        """Return every item in the database.

        Returns:
            list[dict]: All item records.
        """
        with self._get_connection() as conn:
            cursor = conn.execute("SELECT * FROM items")
            return [dict(row) for row in cursor.fetchall()]
