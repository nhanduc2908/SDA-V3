"""Database Manager - Quản lý chung cho Database System.

Kết hợp LocalStorage và DataImporter để cung cấp API thống nhất.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from database.constants import ImportFormat, StorageMode
from database.importer import DataImporter, ImportConfig, ImportResult
from database.local_storage import (
    LocalStorage,
    LocalStorageCollection,
    StorageFilter,
    local_storage,
)


class DatabaseManager:
    """Trình quản lý thống nhất cho Database System (local storage)."""

    def __init__(self, storage: Optional[LocalStorage] = None) -> None:
        self._storage = storage or local_storage
        self._importer = DataImporter(self._storage)

    @property
    def storage(self) -> LocalStorage:
        return self._storage

    @property
    def importer(self) -> DataImporter:
        return self._importer

    # ------------------------------------------------------------------
    # Collection
    # ------------------------------------------------------------------
    def collection(self, name: str, id_field: str = "id") -> LocalStorageCollection:
        """Lấy (hoặc tạo) một collection."""
        return self._storage.collection(name, id_field=id_field)

    def list_collections(self) -> List[str]:
        """Danh sách collection đã tồn tại."""
        return self._storage.list_collections()

    def drop_collection(self, name: str) -> bool:
        """Xóa một collection."""
        return self._storage.drop_collection(name)

    # ------------------------------------------------------------------
    # CRUD (delegate tới collection)
    # ------------------------------------------------------------------
    def insert(
        self, collection_name: str, record: Dict[str, Any],
        mode: StorageMode = StorageMode.APPEND, id_field: str = "id",
    ) -> Dict[str, Any]:
        """Thêm bản ghi vào collection."""
        return self._storage.collection(collection_name, id_field).insert(record, mode=mode)

    def get(self, collection_name: str, record_id: str, id_field: str = "id") -> Optional[Dict[str, Any]]:
        """Lấy bản ghi theo id."""
        return self._storage.collection(collection_name, id_field).get(record_id)

    def list(
        self,
        collection_name: str,
        filters: Optional[StorageFilter] = None,
        page: int = 1,
        page_size: int = 100,
        id_field: str = "id",
    ) -> List[Dict[str, Any]]:
        """Danh sách bản ghi."""
        return self._storage.collection(collection_name, id_field).list(
            filters=filters, page=page, page_size=page_size
        )

    def update(
        self, collection_name: str, record_id: str, updates: Dict[str, Any], id_field: str = "id"
    ) -> Optional[Dict[str, Any]]:
        """Cập nhật bản ghi."""
        return self._storage.collection(collection_name, id_field).update(record_id, updates)

    def delete(self, collection_name: str, record_id: str, id_field: str = "id") -> bool:
        """Xóa bản ghi."""
        return self._storage.collection(collection_name, id_field).delete(record_id)

    def count(self, collection_name: str, id_field: str = "id") -> int:
        """Đếm số bản ghi."""
        return self._storage.collection(collection_name, id_field).count()

    # ------------------------------------------------------------------
    # Import
    # ------------------------------------------------------------------
    def import_file(self, file_path: str, config: ImportConfig) -> ImportResult:
        """Import dữ liệu từ file."""
        return self._importer.import_file(file_path, config)

    def import_data(
        self,
        data: List[Dict[str, Any]],
        collection_name: str,
        id_field: str = "id",
        mode: StorageMode = StorageMode.APPEND,
    ) -> ImportResult:
        """Import dữ liệu trực tiếp."""
        return self._importer.import_data(data, collection_name, id_field=id_field, mode=mode)

    def import_json(self, file_path: str, config: ImportConfig) -> ImportResult:
        """Import từ file JSON."""
        return self._importer.import_json(file_path, config)

    def import_csv(self, file_path: str, config: ImportConfig) -> ImportResult:
        """Import từ file CSV."""
        return self._importer.import_csv(file_path, config)

    def import_yaml(self, file_path: str, config: ImportConfig) -> ImportResult:
        """Import từ file YAML."""
        return self._importer.import_yaml(file_path, config)

    # ------------------------------------------------------------------
    # Thống kê
    # ------------------------------------------------------------------
    def get_stats(self) -> Dict[str, Any]:
        """Thống kê toàn bộ storage."""
        return self._storage.get_stats()


# Manager singleton
db: DatabaseManager = DatabaseManager()
