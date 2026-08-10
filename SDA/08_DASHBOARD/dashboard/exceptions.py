"""Exceptions — Các ngoại lệ dùng chung cho Dashboard System SDA."""

from __future__ import annotations

from typing import Any, Dict, Optional


class DashboardError(Exception):
    """Lỗi cơ bản của Dashboard System."""

    def __init__(
        self,
        message: str = "Dashboard error",
        code: str = "DASHBOARD_ERROR",
        status_code: int = 500,
        details: Optional[Dict[str, Any]] = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.code = code
        self.status_code = status_code
        self.details = details or {}

    def to_dict(self) -> Dict[str, Any]:
        """Chuyển lỗi thành dict."""
        return {
            "success": False,
            "error": {
                "code": self.code,
                "message": self.message,
                "details": self.details,
            },
        }


class AuthError(DashboardError):
    """Lỗi xác thực."""

    def __init__(
        self,
        message: str = "Authentication failed",
        code: str = "AUTH_ERROR",
        status_code: int = 401,
    ) -> None:
        super().__init__(message=message, code=code, status_code=status_code)


class ConfigError(DashboardError):
    """Lỗi cấu hình."""

    def __init__(
        self,
        message: str = "Configuration error",
        code: str = "CONFIG_ERROR",
        status_code: int = 500,
    ) -> None:
        super().__init__(message=message, code=code, status_code=status_code)


class DataProviderError(DashboardError):
    """Lỗi data provider."""

    def __init__(
        self,
        message: str = "Data provider error",
        code: str = "DATA_PROVIDER_ERROR",
        status_code: int = 500,
    ) -> None:
        super().__init__(message=message, code=code, status_code=status_code)


class NotFoundError(DashboardError):
    """Không tìm thấy tài nguyên."""

    def __init__(
        self,
        message: str = "Resource not found",
        code: str = "NOT_FOUND",
        status_code: int = 404,
    ) -> None:
        super().__init__(message=message, code=code, status_code=status_code)


class ValidationError(DashboardError):
    """Lỗi validation dữ liệu."""

    def __init__(
        self,
        message: str = "Validation error",
        code: str = "VALIDATION_ERROR",
        status_code: int = 400,
        details: Optional[Dict[str, Any]] = None,
    ) -> None:
        super().__init__(
            message=message, code=code, status_code=status_code, details=details
        )
