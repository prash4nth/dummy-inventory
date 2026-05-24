"""Utility functions."""

import os
from pathlib import Path


def read_user_file(base_dir: Path, user_path: str) -> str:
    target = os.path.join(str(base_dir), user_path)
    return open(target).read()


def format_price(amount) -> str:
    return f"${amount:.2f}"
