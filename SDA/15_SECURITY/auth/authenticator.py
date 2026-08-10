"""In-process authenticator used by the Security System."""

from __future__ import annotations

import logging
from datetime import datetime, timezone
from typing import Dict, Optional

from ..hashing import Hashing
from ..password_manager import PasswordManager


class Authenticator:
    """Authenticate users with salted password records and lockout counters."""

    def __init__(
        self,
        *,
        hasher: Optional[Hashing] = None,
        password_manager: Optional[PasswordManager] = None,
    ) -> None:
        self.logger = logging.getLogger(__name__)
        self._hasher = hasher or Hashing()
        self._password_manager = password_manager or PasswordManager(hasher=self._hasher)
        self._users: Dict[str, Dict] = {}

    @staticmethod
    def _utc_now() -> str:
        return datetime.now(timezone.utc).isoformat()

    def authenticate(self, username: str, password: str) -> Optional[Dict]:
        user = self._users.get(username)
        # Use the same outward result for unknown, inactive, locked, and wrong
        # credentials so callers do not gain an account-enumeration oracle.
        if user is None or not user.get("active", True):
            return None
        if self._password_manager.is_locked(username):
            return None
        if not self._hasher.verify_password(password, user["password_hash"]):
            self._password_manager.record_failed_attempt(username)
            self.logger.warning("Failed login attempt for user_id=%s", user.get("user_id"))
            return None

        self._password_manager.reset_failed_attempts(username)
        user["last_login"] = self._utc_now()
        return {
            "user_id": user["user_id"],
            "username": user["username"],
            "email": user.get("email"),
            "role": user.get("role", "user"),
            "last_login": user["last_login"],
        }

    def register(self, user_data: Dict) -> bool:
        username = str(user_data.get("username", "")).strip()
        password = user_data.get("password")
        if not username or not isinstance(password, str):
            return False
        if username in self._users:
            return False
        validation = self._password_manager.validate(password)
        if not validation["valid"]:
            return False

        self._users[username] = {
            "user_id": user_data.get("user_id") or username,
            "username": username,
            "password_hash": self._hasher.hash_password(password),
            "email": user_data.get("email"),
            "role": user_data.get("role", "user"),
            "created_at": self._utc_now(),
            "last_login": None,
            "active": bool(user_data.get("active", True)),
        }
        self._password_manager.add_to_history(username, password)
        self.logger.info("User registered: user_id=%s", self._users[username]["user_id"])
        return True

