"""AuthMiddleware — Middleware xác thực cho Dashboard System SDA.

- Bảo vệ các trang web (session-based) — nếu chưa đăng nhập thì redirect về /login.
- Bảo vệ API (token-based) — nếu thiếu/không hợp lệ token thì trả 401 JSON.
"""

from __future__ import annotations

import logging
from typing import Optional

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import JSONResponse, RedirectResponse

logger = logging.getLogger("sda.dashboard.middleware.auth")

# Các đường dẫn công khai (không cần xác thực)
PUBLIC_PATHS = {
    "/login",
    "/health",
    "/static",
}

# Các tiền tố công khai
PUBLIC_PREFIXES = (
    "/static/",
    "/api/v1/auth/login",
    "/api/v1/auth/logout",
)

# Các đường dẫn API cần token
API_PREFIX = "/api/v1"

# Session cookie key
SESSION_KEY = "sda_dashboard_session"


class AuthMiddleware(BaseHTTPMiddleware):
    """Middleware xác thực người dùng."""

    async def dispatch(self, request: Request, call_next):
        path = request.url.path

        # 1. Cho phép các đường dẫn công khai
        if path in PUBLIC_PATHS or path.startswith(PUBLIC_PREFIXES):
            return await call_next(request)

        # 2. API requests — kiểm tra token
        if path.startswith(API_PREFIX):
            token = self._get_bearer_token(request)
            if not token:
                return JSONResponse(
                    status_code=401,
                    content={
                        "success": False,
                        "error": {
                            "code": "UNAUTHORIZED",
                            "message": "Yêu cầu xác thực (token missing)",
                        },
                    },
                )

            # Trong demo: token bắt đầu bằng "demo-token-" là hợp lệ
            if not token.startswith("demo-token-"):
                return JSONResponse(
                    status_code=401,
                    content={
                        "success": False,
                        "error": {
                            "code": "UNAUTHORIZED",
                            "message": "Token không hợp lệ",
                        },
                    },
                )

            return await call_next(request)

        # 3. Trang web — kiểm tra session
        session = request.cookies.get(SESSION_KEY)
        if not session:
            # Kiểm tra có phải request AJAX không
            if request.headers.get("X-Requested-With") == "XMLHttpRequest":
                return JSONResponse(
                    status_code=401,
                    content={"success": False, "message": "Phiên đăng nhập hết hạn"},
                )
            return RedirectResponse(url="/login", status_code=303)

        if not session.startswith("sda-session-"):
            if request.headers.get("X-Requested-With") == "XMLHttpRequest":
                return JSONResponse(
                    status_code=401,
                    content={"success": False, "message": "Phiên đăng nhập không hợp lệ"},
                )
            return RedirectResponse(url="/login", status_code=303)

        return await call_next(request)

    @staticmethod
    def _get_bearer_token(request: Request) -> Optional[str]:
        """Lấy token từ header Authorization: Bearer <token>."""
        auth_header = request.headers.get("Authorization", "")
        if auth_header.startswith("Bearer "):
            return auth_header[len("Bearer "):]
        return None
