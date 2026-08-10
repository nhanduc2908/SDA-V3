"""Router - Điều phối (routing) request đến các service qua API Gateway."""

from __future__ import annotations

import logging
from dataclasses import dataclass, field
from typing import Any, Awaitable, Callable, Dict, Optional

from api.constants import API_PREFIX, API_VERSIONS, RouteMethod
from api.exceptions import InvalidVersionError, NotFoundError

# Handler nhận request, trả về response
Handler = Callable[[Dict[str, Any]], Awaitable[Dict[str, Any]]]


@dataclass
class Route:
    """Một route đăng ký trong gateway."""

    path: str
    target_service: str
    method: RouteMethod = RouteMethod.GET
    version: str = "v1"
    handler: Optional[Handler] = None

    # Metadata
    auth_required: bool = True
    rate_limit: Optional[int] = None

    @property
    def full_path(self) -> str:
        """Đường dẫn đầy đủ: /api/{version}/{path}"""
        return f"{API_PREFIX}/{self.version}/{self.path.lstrip('/')}"


class APIRouter:
    """Router quản lý các route cho 5 phiên bản API."""

    def __init__(self) -> None:
        self._logger = logging.getLogger("sda.api.router")
        self._routes: Dict[str, Route] = {}
        self._lock = False  # (simple; không cần lock cho demo)

    def register(
        self,
        path: str,
        target_service: str,
        version: str = "v1",
        method: RouteMethod = RouteMethod.GET,
        handler: Optional[Handler] = None,
        auth_required: bool = True,
        rate_limit: Optional[int] = None,
    ) -> Route:
        """Đăng ký một route."""
        if version not in API_VERSIONS:
            raise InvalidVersionError(
                f"Invalid API version: {version}",
                details={"version": version, "supported": API_VERSIONS},
            )

        route = Route(
            path=path,
            target_service=target_service,
            method=method,
            version=version,
            handler=handler,
            auth_required=auth_required,
            rate_limit=rate_limit,
        )
        key = self._route_key(version, method, path)
        self._routes[key] = route
        self._logger.info("Registered route: %s -> %s", route.full_path, target_service)
        return route

    def route_for(self, version: str, path: str, method: str) -> Optional[Route]:
        """Tìm route khớp với path."""
        # Tìm route chính xác trước
        key = self._route_key(version, method, path)
        route = self._routes.get(key)
        if route:
            return route
        # Fallback: phù hợp pattern {param}
        return self._match_pattern(version, path, method)

    def route_for_version(self, version: str) -> list[Route]:
        """Danh sách route của một phiên bản."""
        return [r for r in self._routes.values() if r.version == version]

    def list_versions(self) -> list[str]:
        """Danh sách phiên bản có route."""
        return sorted({r.version for r in self._routes.values()})

    def _match_pattern(self, version: str, path: str, method: str) -> Optional[Route]:
        path_parts = path.strip("/").split("/")
        for route in self._routes.values():
            if route.version != version or route.method.value != method:
                continue
            route_parts = route.path.strip("/").split("/")
            if len(route_parts) != len(path_parts):
                continue
            match = True
            for rp, pp in zip(route_parts, path_parts):
                if rp.startswith("{") and rp.endswith("}"):
                    continue
                if rp != pp:
                    match = False
                    break
            if match:
                return route
        return None

    @staticmethod
    def _route_key(version: str, method: RouteMethod | str, path: str) -> str:
        method_val = method.value if isinstance(method, RouteMethod) else method
        return f"{version}:{method_val}:{path.strip('/')}"


# Router singleton
router: APIRouter = APIRouter()
