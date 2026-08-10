"""Auth - Hệ thống xác thực cho API Gateway.

Hỗ trợ 5 phiên bản API (v1..v5):
- v1, v2, v3, v4: dùng API Key
- v5: dùng SECRET KEY (KHÔNG dùng API key - bảo mật hơn)
"""

from __future__ import annotations

import hashlib
import hmac
import secrets
import threading
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from typing import Any, Dict, Optional

from api.constants import (
    API_VERSIONS,
    HEADER_API_KEY,
    HEADER_AUTHORIZATION,
    HEADER_SECRET_KEY,
    SECRET_KEY_VERSION,
)
from api.exceptions import AuthenticationError, ForbiddenError, UnauthorizedError


@dataclass
class ApiCredential:
    """Thông tin xác thực của một client."""

    client_id: str
    name: str
    api_key: str = field(default="")
    secret_key: str = field(default="")
    allowed_versions: list[str] = field(default_factory=lambda: API_VERSIONS)
    rate_limit: int = 100
    is_active: bool = True


@dataclass
class AuthResult:
    """Kết quả xác thực thành công."""

    client_id: str
    name: str
    version: str
    auth_type: str
    authenticated: bool = True

    def to_dict(self) -> Dict[str, Any]:
        return {
            "client_id": self.client_id,
            "name": self.name,
            "version": self.version,
            "auth_type": self.auth_type,
            "authenticated": self.authenticated,
        }


class Authenticator(ABC):
    """Lớp trừu tượng cho các phương thức xác thực."""

    name: str = "base"

    @abstractmethod
    def authenticate(
        self, request_headers: Dict[str, str], version: str
    ) -> AuthResult:
        """Xác thực yêu cầu. Ném AuthenticationError nếu thất bại."""
        raise NotImplementedError


class ApiKeyAuthenticator(Authenticator):
    """Xác thực bằng API Key (dùng cho v1, v2, v3, v4)."""

    name = "api_key"

    def __init__(self, credentials: Dict[str, ApiCredential]) -> None:
        self._credentials = credentials

    def authenticate(
        self, request_headers: Dict[str, str], version: str
    ) -> AuthResult:
        api_key = request_headers.get(HEADER_API_KEY)
        if not api_key:
            raise UnauthorizedError("Missing API Key header", details={"header": HEADER_API_KEY})

        credential = self._find_by_api_key(api_key)
        if credential is None:
            raise UnauthorizedError("Invalid API Key")

        if not credential.is_active:
            raise ForbiddenError("API Key is inactive")

        if version not in credential.allowed_versions:
            raise ForbiddenError(
                f"API Key not allowed for version {version}",
                details={"version": version},
            )

        return AuthResult(
            client_id=credential.client_id,
            name=credential.name,
            version=version,
            auth_type=self.name,
        )

    def _find_by_api_key(self, api_key: str) -> Optional[ApiCredential]:
        for credential in self._credentials.values():
            # So sánh an toàn (constant time)
            if hmac.compare_digest(credential.api_key, api_key):
                return credential
        return None


class SecretKeyAuthenticator(Authenticator):
    """Xác thực bằng SECRET KEY (chỉ dùng cho v5).

    Đây là phiên bản bí mật - chỉ client có secret key mới truy cập được.
    """

    name = "secret_key"

    def __init__(self, secret_map: Dict[str, str]) -> None:
        # client_id -> secret_key
        self._secret_map = secret_map

    def authenticate(
        self, request_headers: Dict[str, str], version: str
    ) -> AuthResult:
        if version != SECRET_KEY_VERSION:
            raise AuthenticationError(
                f"Secret key auth only for {SECRET_KEY_VERSION}",
                details={"current_version": version},
            )

        secret_key = request_headers.get(HEADER_SECRET_KEY)
        if not secret_key:
            raise UnauthorizedError(
                f"Missing Secret Key header for {SECRET_KEY_VERSION}",
                details={"header": HEADER_SECRET_KEY},
            )

        client_id = self._find_client_by_secret(secret_key)
        if client_id is None:
            raise UnauthorizedError("Invalid Secret Key")

        return AuthResult(
            client_id=client_id,
            name=f"secret::{client_id}",
            version=version,
            auth_type=self.name,
        )

    def _find_client_by_secret(self, secret_key: str) -> Optional[str]:
        for client_id, stored_secret in self._secret_map.items():
            if hmac.compare_digest(stored_secret, secret_key):
                return client_id
        return None


class TokenAuthenticator(Authenticator):
    """Xác thực bằng Bearer token (tùy chọn)."""

    name = "token"

    def __init__(self) -> None:
        self._tokens: Dict[str, Dict[str, Any]] = {}
        self._lock = threading.Lock()

    def issue_token(self, client_id: str, ttl_seconds: int = 3600) -> str:
        """Cấp token mới."""
        token = secrets.token_urlsafe(32)
        with self._lock:
            self._tokens[token] = {
                "client_id": client_id,
                "expires_at": datetime.utcnow() + timedelta(seconds=ttl_seconds),
            }
        return token

    def revoke_token(self, token: str) -> None:
        with self._lock:
            self._tokens.pop(token, None)

    def authenticate(
        self, request_headers: Dict[str, str], version: str
    ) -> AuthResult:
        auth_header = request_headers.get(HEADER_AUTHORIZATION, "")
        if not auth_header.startswith("Bearer "):
            raise UnauthorizedError("Missing Bearer token")

        token = auth_header[7:]
        with self._lock:
            info = self._tokens.get(token)
            if info is None:
                raise UnauthorizedError("Invalid token")
            if info["expires_at"] < datetime.utcnow():
                self._tokens.pop(token, None)
                raise UnauthorizedError("Token expired")

        return AuthResult(
            client_id=info["client_id"],
            name=info["client_id"],
            version=version,
            auth_type=self.name,
        )


class AuthManager:
    """Quản lý xác thực cho toàn bộ API Gateway.

    Routing theo phiên bản:
    - v1, v2, v3, v4 -> API Key
    - v5 -> SECRET KEY (bí mật)
    """

    def __init__(
        self,
        api_keys: Optional[Dict[str, ApiCredential]] = None,
        secret_keys: Optional[Dict[str, str]] = None,
    ) -> None:
        self._credentials: Dict[str, ApiCredential] = api_keys or {}
        self._secret_map: Dict[str, str] = secret_keys or {}

        self._api_key_auth = ApiKeyAuthenticator(self._credentials)
        self._secret_key_auth = SecretKeyAuthenticator(self._secret_map)
        self._token_auth = TokenAuthenticator()

    def authenticate(self, headers: Dict[str, str], version: str) -> AuthResult:
        """Xác thực theo phiên bản API."""
        # v5 : SECRET KEY
        if version == SECRET_KEY_VERSION:
            return self._secret_key_auth.authenticate(headers, version)
        # v1-v4 : API Key
        return self._api_key_auth.authenticate(headers, version)

    def register_credential(self, credential: ApiCredential) -> None:
        """Đăng ký API credential cho v1-v4."""
        self._credentials[credential.client_id] = credential

    def register_secret_key(self, client_id: str, secret_key: str) -> None:
        """Đăng ký secret key cho v5."""
        self._secret_map[client_id] = secret_key

    def issue_token(self, client_id: str, ttl_seconds: int = 3600) -> str:
        """Cấp bearer token."""
        return self._token_auth.issue_token(client_id, ttl_seconds)

    @staticmethod
    def generate_api_key() -> str:
        """Tạo API Key ngẫu nhiên."""
        return secrets.token_hex(16)

    @staticmethod
    def generate_secret_key() -> str:
        """Tạo SECRET KEY ngẫu nhiên (dùng cho v5)."""
        return secrets.token_hex(32)

    @staticmethod
    def hash_secret(secret: str) -> str:
        """Băm secret key (SHA-256)."""
        return hashlib.sha256(secret.encode()).hexdigest()
