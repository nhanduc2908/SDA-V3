"""Password policy, secure generation, lockout counters, and history."""

from __future__ import annotations

import logging
import re
import secrets
import string
from typing import Any, Dict, List, Optional

from .hashing import Hashing


class PasswordManager:
    """Manage password policy without retaining plaintext passwords."""

    SPECIAL_CHARACTERS = "!@#$%^&*()"

    def __init__(self, *, hasher: Optional[Hashing] = None) -> None:
        self.logger = logging.getLogger(__name__)
        self._initialized = False
        self._hasher = hasher or Hashing()
        self._password_history: Dict[str, List[str]] = {}
        self._failed_attempts: Dict[str, int] = {}

        self._min_length = 8
        self._require_uppercase = True
        self._require_lowercase = True
        self._require_numbers = True
        self._require_special = True
        self._max_attempts = 5

    def initialize(self) -> bool:
        self._initialized = True
        self.logger.info("PasswordManager initialized")
        return True

    def validate(self, password: str) -> Dict[str, Any]:
        errors: List[str] = []
        if not isinstance(password, str):
            return {"valid": False, "errors": ["Password must be a string"]}
        if len(password) < self._min_length:
            errors.append(f"Password must be at least {self._min_length} characters")
        if self._require_uppercase and not re.search(r"[A-Z]", password):
            errors.append("Password must contain at least one uppercase letter")
        if self._require_lowercase and not re.search(r"[a-z]", password):
            errors.append("Password must contain at least one lowercase letter")
        if self._require_numbers and not re.search(r"[0-9]", password):
            errors.append("Password must contain at least one number")
        if self._require_special and not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
            errors.append("Password must contain at least one special character")
        if self.check_common_password(password):
            errors.append("Password is too common")
        return {"valid": not errors, "errors": errors}

    @staticmethod
    def _secure_shuffle(values: List[str]) -> str:
        # Fisher-Yates using secrets.randbelow avoids the predictable PRNG used
        # by random.shuffle/random.sample.
        for index in range(len(values) - 1, 0, -1):
            swap_index = secrets.randbelow(index + 1)
            values[index], values[swap_index] = values[swap_index], values[index]
        return "".join(values)

    def generate(self, length: int = 12, include_special: bool = True) -> str:
        """Generate a cryptographically strong password satisfying requested classes."""
        try:
            requested_length = int(length)
        except (TypeError, ValueError) as exc:
            raise ValueError("length must be an integer") from exc

        required_sets = [string.ascii_uppercase, string.ascii_lowercase, string.digits]
        if include_special:
            required_sets.append(self.SPECIAL_CHARACTERS)
        if requested_length < max(self._min_length, len(required_sets)):
            raise ValueError(
                f"length must be at least {max(self._min_length, len(required_sets))}"
            )

        alphabet = string.ascii_letters + string.digits
        if include_special:
            alphabet += self.SPECIAL_CHARACTERS
        characters = [secrets.choice(character_set) for character_set in required_sets]
        characters.extend(
            secrets.choice(alphabet) for _ in range(requested_length - len(characters))
        )
        return self._secure_shuffle(characters)

    def record_failed_attempt(self, username: str) -> Dict[str, Any]:
        normalized = str(username)
        self._failed_attempts[normalized] = self._failed_attempts.get(normalized, 0) + 1
        attempts = self._failed_attempts[normalized]
        return {
            "attempts": attempts,
            "max_attempts": self._max_attempts,
            "locked": attempts >= self._max_attempts,
        }

    def reset_failed_attempts(self, username: str) -> None:
        if username in self._failed_attempts:
            self._failed_attempts[username] = 0

    def is_locked(self, username: str) -> bool:
        return self._failed_attempts.get(username, 0) >= self._max_attempts

    @staticmethod
    def check_common_password(password: str) -> bool:
        common_passwords = {
            "password",
            "123456",
            "admin",
            "qwerty",
            "welcome",
            "password123",
            "letmein",
            "iloveyou",
            "abc123",
            "monkey",
        }
        return isinstance(password, str) and password.casefold() in common_passwords

    def check_password_history(self, username: str, password: str) -> bool:
        """Return True when a plaintext candidate matches a stored verifier."""
        return any(
            self._hasher.verify_password(password, encoded)
            for encoded in self._password_history.get(username, [])
        )

    def add_to_history(self, username: str, password: str) -> None:
        """Store only a salted verifier and retain at most ten entries."""
        history = self._password_history.setdefault(username, [])
        history.append(self._hasher.hash_password(password))
        if len(history) > 10:
            del history[:-10]

