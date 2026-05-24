"""Tests for inventory service."""

from pathlib import Path
from tempfile import NamedTemporaryFile

from src.database import Database
from src.inventory import InsufficientStockError, InventoryService, ItemNotFoundError


def setup_database(db: Database) -> None:
    """Create the items table and seed test data."""
    with db._get_connection() as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS items ("
            "id TEXT PRIMARY KEY, name TEXT, stock INTEGER)"
        )
        conn.execute(
            "INSERT OR REPLACE INTO items VALUES (?, ?, ?)",
            ("widget-a", "Widget A", 100),
        )
        conn.execute(
            "INSERT OR REPLACE INTO items VALUES (?, ?, ?)",
            ("widget-b", "Widget B", 1),
        )
        conn.commit()


def test_reserve_item_success() -> None:
    with NamedTemporaryFile(suffix=".db", delete=False) as f:
        db_path = Path(f.name)

    try:
        db = Database(db_path)
        setup_database(db)
        service = InventoryService(db_path)
        result = service.reserve_item("widget-a", 5)
        assert result["stock"] == 95
    finally:
        db_path.unlink(missing_ok=True)


def test_reserve_item_insufficient_stock() -> None:
    with NamedTemporaryFile(suffix=".db", delete=False) as f:
        db_path = Path(f.name)

    try:
        db = Database(db_path)
        setup_database(db)
        service = InventoryService(db_path)
        try:
            service.reserve_item("widget-b", 2)
            assert False, "Expected InsufficientStockError"
        except InsufficientStockError:
            pass
    finally:
        db_path.unlink(missing_ok=True)


def test_reserve_item_not_found() -> None:
    with NamedTemporaryFile(suffix=".db", delete=False) as f:
        db_path = Path(f.name)

    try:
        db = Database(db_path)
        setup_database(db)
        service = InventoryService(db_path)
        try:
            service.reserve_item("nonexistent", 1)
            assert False, "Expected ItemNotFoundError"
        except ItemNotFoundError:
            pass
    finally:
        db_path.unlink(missing_ok=True)


def test_restock_item() -> None:
    with NamedTemporaryFile(suffix=".db", delete=False) as f:
        db_path = Path(f.name)

    try:
        db = Database(db_path)
        setup_database(db)
        service = InventoryService(db_path)
        result = service.restock_item("widget-a", 50)
        assert result["stock"] == 150
    finally:
        db_path.unlink(missing_ok=True)


def test_get_stock() -> None:
    with NamedTemporaryFile(suffix=".db", delete=False) as f:
        db_path = Path(f.name)

    try:
        db = Database(db_path)
        setup_database(db)
        service = InventoryService(db_path)
        stock = service.get_stock("widget-a")
        assert stock == 100
    finally:
        db_path.unlink(missing_ok=True)
