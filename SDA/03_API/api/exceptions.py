"""Exceptions - Ngoại lệ cho API Gateway."""

from typing import Any, Dict, Optional


class ApiGatewayException(Exception):
    """Ngoại lệ cơ bản của API Gateway."""

    error_code = "API_ERROR"
    status_code = 500

    def __init__(
        self,
        message: str,
        details: Optional[Dict[str, Any]] = None,
        status_code: Optional[int] = None,
        error_code: Optional[str] = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.details = details or {}
        if status_code is not None:
            self.status_code = status_code
        if error_code is not None:
            self.error_code = error_code

    def to_dict(self) -> Dict[str, Any]:
        return {
            "error_code": self.error_code,
            "message": self.message,
            "details": self.details,
            "status_code": self.status_code,
        }


class AuthenticationError(ApiGatewayException):
    """Xác thực thất bại."""

    error_code = "AUTH_ERROR"
    status_code = 401


class UnauthorizedError(ApiGatewayException):
    """Chưa xác thực."""

    error_code = "UNAUTHORIZED"
    status_code = 401


class ForbiddenError(ApiGatewayException):
    """Không có quyền truy cập."""

    error_code = "FORBIDDEN"
    status_code = 403


class NotFoundError(ApiGatewayException):
    """Không tìm thấy route."""

    error_code = "ROUTE_NOT_FOUND"
    status_code = 404


class RateLimitExceededError(ApiGatewayException):
    """Vượt quá giới hạn tốc độ."""

    error_code = "RATE_LIMIT_EXCEEDED"
    status_code = 429


class InvalidVersionError(ApiGatewayException):
    """Phiên bản API không hợp lệ."""

    error_code = "INVALID_VERSION"
    status_code = 404
