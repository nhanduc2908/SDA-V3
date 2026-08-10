"""Exceptions - Ngoại lệ cho Database System."""

from typing import Any, Dict, Optional


class DatabaseException(Exception):
    """Ngoại lệ cơ bản của Database System."""

    error_code = "DATABASE_ERROR"

    def __init__(
        self,
        message: str,
        details: Optional[Dict[str, Any]] = None,
        error_code: Optional[str] = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.details = details or {}
        if error_code:  # pragma: no branch
            self.error_code = error_code

    def to_dict(self) -> Dict[str, Any]:
        return {
            "error_code": self.error_code,
            "message": self.message,
            "details": self.details,
        }


class StorageNotFoundError(DatabaseException):
    """Không tìm thấy collection/storage."""

    error_code = "STORAGE_NOT_FOUND"


class RecordNotFoundError(DatabaseException):
    """Không tìm thấy bản ghi."""

    error_code = "RECORD_NOT_FOUND"


class DuplicateRecordError(DatabaseException):
    """Bản ghi trùng lặp."""

    error_code = "DUPLICATE_RECORD"


class ImportError(DatabaseException):
    """Lỗi khi import dữ liệu."""

    error_code = "IMPORT_ERROR"


class InvalidFormatError(ImportError):
    """Định dạng file không hợp lệ."""

    error_code = "INVALID_FORMAT"


class ValidationError(DatabaseException):
    """Dữ liệu không hợp lệ."""

    error_code = "VALIDATION_ERROR"
