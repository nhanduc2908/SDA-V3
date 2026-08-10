"""Database System - Hệ thống quản lý dữ liệu của SDA.

KHÔNG sử dụng CSDL. Chỉ IMPORT dữ liệu và sử dụng LOCAL STORAGE (JSON files).
"""

__version__ = "1.0.0"
__author__ = "SDA Team"

from database.local_storage import (
    LocalStorage,
    LocalStorageCollection,
    StorageFilter,
)
from database.importer import (
    DataImporter,
    ImportResult,
    ImportFormat,
)
from database.manager import DatabaseManager

__all__ = [
    "LocalStorage",
    "LocalStorageCollection",
    "StorageFilter",
    "DataImporter",
    "ImportResult",
    "ImportFormat",
    "DatabaseManager",
]
