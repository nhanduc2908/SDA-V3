"""Exceptions - Hệ thống ngoại lệ chuẩn cho toàn bộ hệ thống SDA."""

from typing import Any, Dict, Optional
from core.constants import HttpStatus


class CoreException(Exception):
    """Ngoại lệ cơ bản của hệ thống - tất cả ngoại lệ khác kế thừa từ đây."""

    status_code: int = HttpStatus.INTERNAL_SERVER_ERROR.value
    error_code: str = "CORE_ERROR"

    def __init__(
        self,
        message: str = "Core error",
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
        """Chuyển ngoại lệ thành dict chuẩn để trả về response."""
        return {
            "error_code": self.error_code,
            "message": self.message,
            "details": self.details,
            "status_code": self.status_code,
        }


class ConfigurationError(CoreException):
    """Ngoại lệ khi cấu hình không hợp lệ."""

    error_code = "CONFIG_ERROR"
    status_code = HttpStatus.INTERNAL_SERVER_ERROR.value

    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None) -> None:
        super().__init__(message=message, details=details)


class DependencyError(CoreException):
    """Ngoại lệ khi giải quyết dependency thất bại."""

    error_code = "DEPENDENCY_ERROR"
    status_code = HttpStatus.INTERNAL_SERVER_ERROR.value

    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None) -> None:
        super().__init__(message=message, details=details)


class EventBusError(CoreException):
    """Ngoại lệ khi xử lý event bus."""

    error_code = "EVENT_BUS_ERROR"
    status_code = HttpStatus.INTERNAL_SERVER_ERROR.value

    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None) -> None:
        super().__init__(message=message, details=details)


class ServiceError(CoreException):
    """Ngoại lệ chung cho lỗi nghiệp vụ."""

    error_code = "SERVICE_ERROR"
    status_code = HttpStatus.BAD_REQUEST.value

    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None) -> None:
        super().__init__(message=message, details=details)


class NotFoundError(ServiceError):
    """Ngoại lệ khi không tìm thấy tài nguyên."""

    error_code = "NOT_FOUND"
    status_code = HttpStatus.NOT_FOUND.value


class ValidationError(ServiceError):
    """Ngoại lệ khi dữ liệu đầu vào không hợp lệ."""

    error_code = "VALIDATION_ERROR"
    status_code = HttpStatus.BAD_REQUEST.value


class UnauthorizedError(ServiceError):
    """Ngoại lệ khi chưa xác thực."""

    error_code = "UNAUTHORIZED"
    status_code = HttpStatus.UNAUTHORIZED.value


class PermissionDeniedError(ServiceError):
    """Ngoại lệ khi không có quyền truy cập."""

    error_code = "PERMISSION_DENIED"
    status_code = HttpStatus.FORBIDDEN.value


class ConflictError(ServiceError):
    """Ngoại lệ khi có xung đột dữ liệu."""

    error_code = "CONFLICT"
    status_code = HttpStatus.CONFLICT.value

