"""Token issuance and verification for the Security System.

The implementation deliberately uses only the Python standard library.  It
produces compact HS256 JWTs, but unlike the previous implementation it never
ships with a built-in signing secret.  A secret must be injected explicitly or
provided through an environment variable.
"""

from __future__ import annotations

import base64
import hashlib
import hmac
import json
import logging
import os
import time
import uuid
from typing import Any, Callable, Dict, Optional, Union


class TokenConfigurationError(ValueError):
    """Raised when token signing is requested without a safe configuration."""


class TokenManager:
    """Issue, verify, refresh, and revoke HS256 access/refresh tokens."""

    ENV_SECRET_NAMES = (
        "SDA_JWT_SECRET_KEY",
        "JWT_SECRET_KEY",
        "SDA_SECRET_KEY",
        "SECRET_KEY",
    )
    MIN_SECRET_BYTES = 32

    def __init__(
        self,
        secret_key: Optional[Union[str, bytes]] = None,
        *,
        access_token_expiry: int = 3600,
        refresh_token_expiry: int = 86400 * 7,
        issuer: str = "sda",
        audience: str = "sda",
        clock: Callable[[], float] = time.time,
    ) -> None:
        self.logger = logging.getLogger(__name__)
        self._clock = clock
        self._secret_key = self._resolve_secret(secret_key)
        self._algorithm = "HS256"
        self._access_token_expiry = self._positive_seconds(
            access_token_expiry, "access_token_expiry"
        )
        self._refresh_token_expiry = self._positive_seconds(
            refresh_token_expiry, "refresh_token_expiry"
        )
        self._issuer = str(issuer).strip()
        self._audience = str(audience).strip()
        if not self._issuer or not self._audience:
            raise TokenConfigurationError("issuer and audience are required")
        self._revoked: Dict[str, int] = {}
        # Retained for callers which check the old initialization flag.
        self._initialized = False

    @classmethod
    def _resolve_secret(cls, supplied: Optional[Union[str, bytes]]) -> bytes:
        value = supplied
        if value is None:
            for name in cls.ENV_SECRET_NAMES:
                candidate = os.getenv(name)
                if candidate:
                    value = candidate
                    break
        if value is None:
            raise TokenConfigurationError(
                "JWT signing secret is required; inject secret_key or set "
                + "/".join(cls.ENV_SECRET_NAMES)
            )
        if isinstance(value, str):
            value = value.encode("utf-8")
        if not isinstance(value, bytes):
            raise TokenConfigurationError("JWT signing secret must be str or bytes")
        if len(value) < cls.MIN_SECRET_BYTES:
            raise TokenConfigurationError(
                f"JWT signing secret must contain at least {cls.MIN_SECRET_BYTES} bytes"
            )
        return value

    @staticmethod
    def _positive_seconds(value: int, name: str) -> int:
        try:
            seconds = int(value)
        except (TypeError, ValueError) as exc:
            raise TokenConfigurationError(f"{name} must be an integer") from exc
        if seconds <= 0:
            raise TokenConfigurationError(f"{name} must be greater than zero")
        return seconds

    @staticmethod
    def _b64encode(data: bytes) -> str:
        return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")

    @staticmethod
    def _b64decode(value: str) -> bytes:
        padding = "=" * (-len(value) % 4)
        return base64.urlsafe_b64decode((value + padding).encode("ascii"))

    def initialize(self) -> bool:
        self._initialized = True
        self.logger.info("TokenManager initialized")
        return True

    def _encode(self, payload: Dict[str, Any]) -> str:
        header = {"alg": self._algorithm, "typ": "JWT"}
        header_part = self._b64encode(
            json.dumps(header, separators=(",", ":"), sort_keys=True).encode("utf-8")
        )
        payload_part = self._b64encode(
            json.dumps(payload, separators=(",", ":"), sort_keys=True).encode("utf-8")
        )
        signing_input = f"{header_part}.{payload_part}".encode("ascii")
        signature = hmac.new(self._secret_key, signing_input, hashlib.sha256).digest()
        return f"{header_part}.{payload_part}.{self._b64encode(signature)}"

    def _decode(self, token: str, *, verify_expiry: bool = True) -> Optional[Dict[str, Any]]:
        if not isinstance(token, str) or token.count(".") != 2:
            return None
        try:
            header_part, payload_part, signature_part = token.split(".")
            signing_input = f"{header_part}.{payload_part}".encode("ascii")
            expected = hmac.new(self._secret_key, signing_input, hashlib.sha256).digest()
            supplied = self._b64decode(signature_part)
            if not hmac.compare_digest(expected, supplied):
                return None

            header = json.loads(self._b64decode(header_part).decode("utf-8"))
            payload = json.loads(self._b64decode(payload_part).decode("utf-8"))
            if header != {"alg": self._algorithm, "typ": "JWT"}:
                return None
            if not isinstance(payload, dict):
                return None
            if payload.get("iss") != self._issuer or payload.get("aud") != self._audience:
                return None

            now = int(self._clock())
            exp = payload.get("exp")
            iat = payload.get("iat")
            if not isinstance(exp, int) or not isinstance(iat, int):
                return None
            if iat > now + 60:
                return None
            if verify_expiry and exp <= now:
                return None
            jti = payload.get("jti")
            if not isinstance(jti, str) or not jti or self._is_jti_revoked(jti, now):
                return None
            return payload
        except (ValueError, TypeError, UnicodeError, json.JSONDecodeError):
            return None

    def _cleanup_revoked(self, now: Optional[int] = None) -> None:
        current = int(self._clock()) if now is None else now
        expired = [jti for jti, expiry in self._revoked.items() if expiry <= current]
        for jti in expired:
            self._revoked.pop(jti, None)

    def _is_jti_revoked(self, jti: str, now: Optional[int] = None) -> bool:
        self._cleanup_revoked(now)
        return jti in self._revoked

    def _payload(
        self,
        user_id: str,
        token_type: str,
        lifetime: int,
        data: Optional[Dict[str, Any]],
    ) -> Dict[str, Any]:
        subject = str(user_id).strip()
        if not subject:
            raise ValueError("user_id is required")
        now = int(self._clock())
        payload: Dict[str, Any] = {
            "sub": subject,
            # Keep the historical key for backward-compatible consumers.
            "user_id": subject,
            "type": token_type,
            "jti": str(uuid.uuid4()),
            "iat": now,
            "exp": now + lifetime,
            "iss": self._issuer,
            "aud": self._audience,
        }
        if data:
            payload["data"] = dict(data)
        return payload

    def generate(self, user_id: str, data: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Create a short-lived access token and a rotating refresh token."""
        access_payload = self._payload(
            user_id, "access", self._access_token_expiry, data
        )
        refresh_payload = self._payload(
            user_id, "refresh", self._refresh_token_expiry, data
        )
        return {
            "access_token": self._encode(access_payload),
            "refresh_token": self._encode(refresh_payload),
            "token_type": "Bearer",
            "expires_in": self._access_token_expiry,
        }

    def verify(self, token: str, expected_type: Optional[str] = None) -> Optional[Dict[str, Any]]:
        """Verify signature, issuer, audience, expiry, revocation, and type."""
        payload = self._decode(token)
        if payload is None:
            return None
        token_type = payload.get("type")
        if token_type not in {"access", "refresh"}:
            return None
        if expected_type is not None and token_type != expected_type:
            return None
        return payload

    def refresh(self, refresh_token: str) -> Optional[Dict[str, Any]]:
        """Rotate a refresh token; the previous refresh token becomes unusable."""
        payload = self.verify(refresh_token, expected_type="refresh")
        if payload is None:
            return None
        self._revoke_payload(payload)
        return self.generate(payload["user_id"], payload.get("data"))

    def _revoke_payload(self, payload: Dict[str, Any]) -> bool:
        jti = payload.get("jti")
        exp = payload.get("exp")
        if not isinstance(jti, str) or not isinstance(exp, int):
            return False
        self._revoked[jti] = exp
        self.logger.info("Token revoked: jti=%s", jti)
        return True

    def revoke(self, token: str) -> bool:
        """Revoke a valid token by identifier without retaining the raw token."""
        payload = self._decode(token, verify_expiry=False)
        return self._revoke_payload(payload) if payload else False

    def get_user_id(self, token: str) -> Optional[str]:
        """Return a user only for an access token, never for a refresh token."""
        payload = self.verify(token, expected_type="access")
        return payload.get("user_id") if payload else None

    def is_blacklisted(self, token: str) -> bool:
        """Compatibility alias for checking whether a token has been revoked."""
        payload = self._decode(token, verify_expiry=False)
        if payload is None:
            return False
        return self._is_jti_revoked(payload["jti"])

