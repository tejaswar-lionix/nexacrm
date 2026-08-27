"""API Key management with hashing."""
import hashlib
import secrets
from typing import Optional
from uuid import UUID, uuid4
from datetime import datetime, timezone
from app.core.logging import get_logger

logger = get_logger("api_keys")


class APIKeyManager:
    """Manages API key lifecycle."""

    def generate_key(self) -> tuple:
        """Generate a new API key pair (raw_key, hashed_key)."""
        raw_key = f"ncr_{secrets.token_urlsafe(48)}"
        hashed = self.hash_key(raw_key)
        return raw_key, hashed

    def hash_key(self, raw_key: str) -> str:
        return hashlib.sha256(raw_key.encode()).hexdigest()

    def verify_key(self, raw_key: str, hashed_key: str) -> bool:
        return hmac.compare_digest(self.hash_key(raw_key), hashed_key)


api_key_manager = APIKeyManager()
