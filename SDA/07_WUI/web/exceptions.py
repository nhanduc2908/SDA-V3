"""Exceptions — Các exception tùy chỉnh cho Web Application SDA."""

from __future__ import annotations

from typing import Any, Dict, Optional


class WebError(Exception):
    """Lỗi cơ bản của Web Application."""

    def __init__(
        self,
        message: str,
        error_code: str = "WEB_ERROR",
        details: Optional[Dict[str, Any]] = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.error_code = error_code
        self.details = details or {}

    def to_dict(self) -> Dict[str, Any]:
        """Chuyển lỗi thành dict cho API response."""
        return {
            "success": False,
            "error": {
                "code": self.error_code,
                "message": self.message,
                "details": self.details,
            },
        }


class ApiError(WebError):
    """Lỗi khi gọi API Gateway."""

    def __init__(
        self,
        message: str,
        status_code: int = 500,
        details: Optional[Dict[str, Any]] = None,
    ) -> None:
        super().__init__(message, "API_ERROR", details)
        self.status_code = status_code


class AuthError(WebError):
    """Lỗi xác thực."""

    def __init__(
        self,
        message: str = "Xác thực thất bại",
        status_code: int = 401,
        details: Optional[Dict[str, Any]] = None,
    ) -> None:
        super().__init__(message, "AUTH_ERROR", details)
        self.status_code = status_code


class ConfigError(WebError):
    """Lỗi cấu hình."""

    def __init__(
        self,
        message: str,
        details: Optional[Dict[str, Any]] = None,
    ) -> None:
        super().__init__(message, "CONFIG_ERROR", details)


class ValidationError(WebError):
    """Lỗi kiểm tra dữ liệu."""

    def __init__(
        self,
        message: str,
        details: Optional[Dict[str, Any]] = None,
    ) -> None:
        super().__init__(message, "VALIDATION_ERROR", details)
