"""Utility functions with proper input validation."""

from __future__ import annotations

from pathlib import Path


def read_user_file(base_dir: Path, user_filename: str) -> str:
    """Read a user-specified file safely within the base directory.

    Args:
        base_dir: The allowed root directory for file access.
        user_filename: The filename provided by the user.

    Returns:
        str: The file contents.

    Raises:
        ValueError: If the resolved path escapes base_dir.
    """
    resolved = (base_dir / user_filename).resolve()
    if not str(resolved).startswith(str(base_dir.resolve())):
        raise ValueError("Path traversal detected")

    return resolved.read_text(encoding="utf-8")


def format_price(amount: float) -> str:
    """Format a monetary amount as a currency string.

    Args:
        amount: The raw price value.

    Returns:
        str: Formatted price, e.g. "$12.99".
    """
    return f"${amount:.2f}"
