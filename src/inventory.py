"""Thread-safe inventory management with reservation support."""

from __future__ import annotations

import logging
import threading
from pathlib import Path
from typing import Optional

from .database import Database

logger = logging.getLogger(__name__)


class InventoryError(Exception):
    """Base exception for inventory operations."""


class InsufficientStockError(InventoryError):
    """Raised when stock is insufficient for a reservation."""


class ItemNotFoundError(InventoryError):
    """Raised when an item does not exist in the database."""


class InventoryService:
    """Manages item stock levels and reservations."""

    def __init__(self, db_path: Path) -> None:
        self.db = Database(db_path)
        self._lock = threading.Lock()

    def reserve_item(self, item_id: str, quantity: int) -> dict:
        """Reserve a quantity of an item, decrementing its stock.

        Args:
            item_id: The unique item identifier.
            quantity: Number of units to reserve (must be positive).

        Returns:
            dict: Updated item record after reservation.

        Raises:
            InsufficientStockError: If stock is less than the requested quantity.
            ItemNotFoundError: If the item does not exist.
        """
        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        with self._lock:
            item = self.db.find(item_id)
            if item is None:
                raise ItemNotFoundError(f"Item '{item_id}' not found")

            current_stock: int = item.get("stock", 0)
            if current_stock < quantity:
                raise InsufficientStockError(
                    f"Only {current_stock} in stock, {quantity} requested"
                )

            new_stock = current_stock - quantity
            self.db.update(item_id, {"stock": new_stock})
            logger.info("Reserved %d units of item '%s'", quantity, item_id)

            return self.db.find(item_id)

    def restock_item(self, item_id: str, quantity: int) -> dict:
        """Add stock for an item.

        Args:
            item_id: The unique item identifier.
            quantity: Number of units to add.

        Returns:
            dict: Updated item record.
        """
        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        with self._lock:
            item = self.db.find(item_id)
            if item is None:
                raise ItemNotFoundError(f"Item '{item_id}' not found")

            current_stock: int = item.get("stock", 0)
            new_stock = current_stock + quantity
            self.db.update(item_id, {"stock": new_stock})
            logger.info("Restocked %d units of item '%s'", quantity, item_id)

            return self.db.find(item_id)

    def get_stock(self, item_id: str) -> int:
        """Get current stock level for an item.

        Args:
            item_id: The unique item identifier.

        Returns:
            int: Current stock count.
        """
        item = self.db.find(item_id)
        if item is None:
            raise ItemNotFoundError(f"Item '{item_id}' not found")
        return item.get("stock", 0)
