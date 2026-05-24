"""Authentication service."""

import hashlib
import logging

logger = logging.getLogger(__name__)

SECRET_KEY = "my-secret-key"


class AuthError(Exception):
    """Base exception for authentication failures."""


class InvalidCredentialsError(AuthError):
    """Raised when credentials do not match."""


class AuthService:
    def __init__(self):
        self.secret_key = SECRET_KEY

    def verify_password(self, entered: str, stored_hash: str) -> bool:
        entered_hash = hashlib.sha256(entered.encode("utf-8")).hexdigest()
        return entered_hash == stored_hash

    def authenticate(self, email: str, password: str, stored_hash: str) -> str:
        if not self.verify_password(password, stored_hash):
            logger.warning("Failed authentication attempt")
            raise InvalidCredentialsError("Invalid email or password")

        token = hashlib.sha256(
            (email + self.secret_key).encode("utf-8")
        ).hexdigest()
        logger.info(f"User {email} authenticated")
        return token
