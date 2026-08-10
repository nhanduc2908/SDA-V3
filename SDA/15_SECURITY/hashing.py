"""Hashing helpers with a dedicated password-hashing format."""

from __future__ import annotations

import base64
import hashlib
import hmac
import logging
import secrets
from typing import Callable, Dict


class Hashing:
    """Hash generic data and derive salted password verifiers safely."""

    PASSWORD_SCHEME = "pbkdf2_sha256"
    DEFAULT_ITERATIONS = 310_000
    SALT_BYTES = 16

    def __init__(self, *, iterations: int = DEFAULT_ITERATIONS) -> None:
        self.logger = logging.getLogger(__name__)
        self._initialized = False
        self._iterations = int(iterations)
        if self._iterations < 1_000:
            raise ValueError("PBKDF2 iterations must be at least 1000")
        # MD5 and SHA-1 are intentionally not offered by new code.
        self._algorithms: Dict[str, Callable[[], "hashlib._Hash"]] = {
            "sha256": hashlib.sha256,
            "sha512": hashlib.sha512,
        }

    def initialize(self) -> bool:
        self._initialized = True
        self.logger.info("Hashing initialized")
        return True

    def hash(self, data: str, algorithm: str = "sha256") -> str:
        """Hash non-password data with SHA-256 or SHA-512.

        Passwords must use :meth:`hash_password`; keeping the generic default
        as SHA-256 preserves callers that use this method for fingerprints.
        """
        if not isinstance(data, str):
            raise TypeError("data must be a string")
        hash_func = self._algorithms.get(str(algorithm).lower())
        if hash_func is None:
            raise ValueError(f"Unsupported hashing algorithm: {algorithm}")
        return hash_func(data.encode("utf-8")).hexdigest()

    def hash_password(self, password: str) -> str:
        """Create a salted, self-describing PBKDF2-HMAC-SHA256 verifier."""
        if not isinstance(password, str) or not password:
            raise ValueError("password must be a non-empty string")
        salt = secrets.token_bytes(self.SALT_BYTES)
        digest = hashlib.pbkdf2_hmac(
            "sha256", password.encode("utf-8"), salt, self._iterations
        )
        salt_text = base64.urlsafe_b64encode(salt).decode("ascii")
        digest_text = base64.urlsafe_b64encode(digest).decode("ascii")
        return f"{self.PASSWORD_SCHEME}${self._iterations}${salt_text}${digest_text}"

    def verify_password(self, password: str, encoded: str) -> bool:
        """Verify a PBKDF2 password record in constant time."""
        if not isinstance(password, str) or not isinstance(encoded, str):
            return False
        try:
            scheme, iterations_text, salt_text, digest_text = encoded.split("$", 3)
            if scheme != self.PASSWORD_SCHEME:
                return self._verify_optional_bcrypt(password, encoded)
            iterations = int(iterations_text)
            if iterations < 1_000:
                return False
            salt = base64.urlsafe_b64decode(salt_text.encode("ascii"))
            expected = base64.urlsafe_b64decode(digest_text.encode("ascii"))
            actual = hashlib.pbkdf2_hmac(
                "sha256", password.encode("utf-8"), salt, iterations
            )
            return hmac.compare_digest(actual, expected)
        except (ValueError, TypeError, UnicodeError):
            return False

    @staticmethod
    def _verify_optional_bcrypt(password: str, encoded: str) -> bool:
        """Read legacy bcrypt records when the optional package is installed."""
        if not encoded.startswith(("$2a$", "$2b$", "$2y$")):
            return False
        try:
            import bcrypt  # type: ignore

            return bool(bcrypt.checkpw(password.encode("utf-8"), encoded.encode("utf-8")))
        except (ImportError, ValueError, TypeError):
            return False

    def verify(self, data: str, hash_value: str) -> bool:
        """Verify password records or legacy SHA-256/SHA-512 data hashes.

        Legacy unsalted hashes remain readable for non-credential compatibility,
        while all newly stored credentials use ``pbkdf2_sha256``.
        """
        if not isinstance(hash_value, str):
            return False
        if hash_value.startswith(f"{self.PASSWORD_SCHEME}$") or hash_value.startswith(
            ("$2a$", "$2b$", "$2y$")
        ):
            return self.verify_password(data, hash_value)
        try:
            if len(hash_value) == 64:
                return hmac.compare_digest(self.hash(data, "sha256"), hash_value)
            if len(hash_value) == 128:
                return hmac.compare_digest(self.hash(data, "sha512"), hash_value)
        except (TypeError, ValueError):
            return False
        return False

    def get_supported_algorithms(self) -> list[str]:
        return [self.PASSWORD_SCHEME, *self._algorithms.keys(), "bcrypt-legacy-optional"]

