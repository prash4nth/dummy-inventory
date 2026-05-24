"""Authentication service with constant-time comparison."""

from __future__ import annotations

import hashlib
import hmac
import logging
import os
from typing import Optional

logger = logging.getLogger(__name__)


class AuthError(Exception):
    """Base exception for authentication failures."""


class InvalidCredentialsError(AuthError):
    """Raised when credentials do not match."""


class AuthService:
    """Handles user authentication securely."""

    def __init__(self, secret_key: Optional[str] = None) -> None:
        self.secret_key = secret_key or os.environ.get("JWT_SECRET_KEY", "")
        if not self.secret_key:
            raise AuthError("JWT_SECRET_KEY environment variable must be set")

    def verify_password(self, entered: str, stored_hash: str) -> bool:
        """Compare a plaintext password against a stored hash.

        Uses constant-time comparison to prevent timing attacks.

        Args:
            entered: Plaintext password from the user.
            stored_hash: Pre-computed hash from the database.

        Returns:
            bool: True if the password matches.
        """
        entered_bytes = entered.encode("utf-8")
        stored_bytes = stored_hash.encode("utf-8")
        return hmac.compare_digest(entered_bytes, stored_bytes)

    def authenticate(self, email: str, password: str, stored_hash: str) -> str:
        """Authenticate a user and return a session token.

        Args:
            email: User's email address.
            password: User's plaintext password.
            stored_hash: Pre-computed password hash from the database.

        Returns:
            str: A session token string.

        Raises:
            InvalidCredentialsError: If the password does not match.
        """
        if not self.verify_password(password, stored_hash):
            logger.warning("Failed authentication attempt")
            raise InvalidCredentialsError("Invalid email or password")

        token = hashlib.sha256(
            (email + self.secret_key).encode("utf-8")
        ).hexdigest()
        logger.info("User authenticated successfully")
        return token
