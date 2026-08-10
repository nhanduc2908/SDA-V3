"""APIGateway - Cổng điều phối chính cho toàn bộ hệ thống API của SDA.

Tập trung routing, authentication.
Hỗ trợ 5 VERSION API (v1..v5). VERSION 5 sử dụng SECRET KEY.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass, field
from typing import Any, Awaitable, Callable, Dict, Optional

from api.auth import ApiCredential, AuthManager, AuthResult
from api.constants import API_PREFIX, API_VERSIONS, RouteMethod, SECRET_KEY_VERSION
from api.exceptions import (
    ApiGatewayException,
    AuthenticationError,
    InvalidVersionError,
    NotFoundError,
)
from api.rate_limiter import RateLimitPolicy, RateLimiter, rate_limiter
from api.router import APIRouter, Route, router as default_router

# Handler một request: nhận context, trả response
RequestHandler = Callable[[Dict[str, Any]], Awaitable[Dict[str, Any]]]


@dataclass
class GatewayConfig:
    """Cấu hình cho API Gateway."""

    prefix: str = API_PREFIX
    versions: list[str] = field(default_factory=lambda: API_VERSIONS)
    secret_key_version: str = SECRET_KEY_VERSION
    default_rate_limit: int = 100
    rate_limit_window: int = 60
    debug: bool = False


class APIGateway:
    """Cổng API Gateway - điều phối mọi request."""

    def __init__(
        self,
        auth_manager: Optional[AuthManager] = None,
        router: Optional[APIRouter] = None,
        config: Optional[GatewayConfig] = None,
    ) -> None:
        self._logger = logging.getLogger("sda.api.gateway")
        self._config = config or GatewayConfig()
        self._auth = auth_manager or AuthManager()
        self._router = router or default_router
        self._rate_limiter = rate_limiter
        self._rate_limiter.set_policy(
            RateLimitPolicy(
                limit=self._config.default_rate_limit,
                window_seconds=self._config.rate_limit_window,
            )
        )
        self._routes: Dict[str, Route] = {}

    # ------------------------------------------------------------------
    # Properties
    # ------------------------------------------------------------------
    @property
    def config(self) -> GatewayConfig:
        return self._config

    @property
    def auth(self) -> AuthManager:
        return self._auth

    @property
    def router(self) -> APIRouter:
        return self._router

    # ------------------------------------------------------------------
    # Đăng ký route
    # ------------------------------------------------------------------
    def register_route(
        self,
        path: str,
        target_service: str,
        version: str = "v1",
        method: RouteMethod = RouteMethod.GET,
        handler: Optional[RequestHandler] = None,
        auth_required: bool = True,
        rate_limit: Optional[int] = None,
    ) -> Route:
        """Đăng ký một route cho một phiên bản API."""
        route = self._router.register(
            path=path,
            target_service=target_service,
            version=version,
            method=method,
            handler=handler,
            auth_required=auth_required,
            rate_limit=rate_limit,
        )
        self._routes[route.full_path] = route
        return route

    # ------------------------------------------------------------------
    # Xử lý request (điều phối chính)
    # ------------------------------------------------------------------
    async def dispatch(
        self,
        version: str,
        path: str,
        method: str,
        headers: Optional[Dict[str, str]] = None,
        body: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """Điều phối một request đến đúng service.

        Quy trình:
          1. Kiểm tra phiên bản API hợp lệ
          2. Tìm route
          3. Xác thực (v5 = secret key, v1-v4 = api key)
          4. Rate limiting
          5. Gọi handler
        """
        headers = headers or {}
        body = body or {}

        # 1. Kiểm tra phiên bản
        if version not in self._config.versions:
            raise InvalidVersionError(
                f"Invalid API version: {version}",
                details={"version": version, "supported": self._config.versions},
            )

        # 2. Tìm route
        route = self._router.route_for(version, path, method.upper())
        if route is None:
            raise NotFoundError(
                f"Route not found: {method.upper()} /api/{version}/{path}",
                details={"version": version, "path": path, "method": method},
            )

        # 3. Xác thực
        auth_result: Optional[AuthResult] = None
        if route.auth_required:
            auth_result = self._auth.authenticate(headers, version)

        # 4. Rate limiting theo client
        client_key = auth_result.client_id if auth_result else f"anon:{version}"
        self._rate_limiter.check(client_key)

        # 5. Gọi handler
        if route.handler is None:
            # Không có handler -> trả về thông tin route
            return {
                "success": True,
                "message": f"Routed to {route.target_service}",
                "data": {
                    "service": route.target_service,
                    "version": version,
                    "path": path,
                    "method": method.upper(),
                    "auth": auth_result.to_dict() if auth_result else None,
                },
            }

        context = {
            "route": route,
            "version": version,
            "path": path,
            "method": method.upper(),
            "headers": headers,
            "body": body,
            "auth": auth_result.to_dict() if auth_result else None,
        }
        return await route.handler(context)

    # ------------------------------------------------------------------
    # Tiện ích
    # ------------------------------------------------------------------
    def list_routes(self) -> list[Dict[str, Any]]:
        """Danh sách tất cả route."""
        result = []
        for route in self._routes.values():
            result.append(
                {
                    "path": route.full_path,
                    "method": route.method.value,
                    "target_service": route.target_service,
                    "version": route.version,
                    "auth_required": route.auth_required,
                }
            )
        return result

    def list_versions(self) -> list[str]:
        """Danh sách phiên bản API."""
        return self._config.versions

    def health_check(self) -> Dict[str, Any]:
        """Kiểm tra sức khỏe gateway."""
        return {
            "status": "ok",
            "versions": self._config.versions,
            "secret_key_version": self._config.secret_key_version,
            "routes_count": len(self._routes),
            "routes": self.list_routes(),
        }


# Gateway singleton
gateway: APIGateway = APIGateway()
