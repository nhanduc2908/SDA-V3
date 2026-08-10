"""Local Storage - Lưu trữ dữ liệu cục bộ dạng JSON files.

KHÔNG sử dụng CSDL. Dữ liệu được lưu dạng JSON file trong thư mục local.
Cung cấp CRUD, tìm kiếm, lọc và phân trang.
"""

from __future__ import annotations

import json
import threading
import uuid
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional

from database.constants import COLLECTION_META_FILE, DEFAULT_STORAGE_DIR, StorageMode
from database.exceptions import (
    DuplicateRecordError,
    RecordNotFoundError,
    StorageNotFoundError,
)

# ID mặc định
DEFAULT_ID_FIELD = "id"


@dataclass
class StorageFilter:
    """Bộ lọc dữ liệu khi truy vấn."""

    equals: Dict[str, Any] = field(default_factory=dict)
    contains: Dict[str, str] = field(default_factory=dict)
    custom: Optional[Callable[[Dict[str, Any]], bool]] = None

    def matches(self, record: Dict[str, Any]) -> bool:
        """Kiểm tra record có khớp bộ lọc không."""
        for field_name, value in self.equals.items():
            if record.get(field_name) != value:
                return False
        for field_name, sub in self.contains.items():
            field_value = record.get(field_name, "")
            if str(sub).lower() not in str(field_value).lower():
                return False
        if self.custom is not None and not self.custom(record):
            return False
        return True


class LocalStorageCollection:
    """Một collection dữ liệu (tương đương 1 bảng) lưu trong 1 JSON file."""

    def __init__(self, name: str, data_dir: Path, id_field: str = DEFAULT_ID_FIELD) -> None:
        self.name = name
        self.id_field = id_field
        self._data_dir = data_dir
        self._file = data_dir / f"{name}.json"
        self._lock = threading.RLock()
        self._records: List[Dict[str, Any]] = []
        self._loaded = False

    # ------------------------------------------------------------------
    # Load / Save
    # ------------------------------------------------------------------
    def _ensure_loaded(self) -> None:
        if not self._loaded:
            self._load()
            self._loaded = True

    def _load(self) -> None:
        if self._file.exists():
            try:
                with self._file.open("r", encoding="utf-8") as f:
                    data = json.load(f)
                    self._records = data if isinstance(data, list) else []
            except (json.JSONDecodeError, OSError):
                self._records = []
        else:
            self._records = []

    def _save(self) -> None:
        self._data_dir.mkdir(parents=True, exist_ok=True)
        tmp_file = self._file.with_suffix(".tmp")
        with tmp_file.open("w", encoding="utf-8") as f:
            json.dump(self._records, f, ensure_ascii=False, indent=2)
        tmp_file.replace(self._file)

    # ------------------------------------------------------------------
    # CRUD
    # ------------------------------------------------------------------
    def insert(
        self, record: Dict[str, Any], mode: StorageMode = StorageMode.APPEND
    ) -> Dict[str, Any]:
        """Thêm bản ghi mới."""
        with self._lock:
            self._ensure_loaded()
            data = dict(record)
            if self.id_field not in data or not data[self.id_field]:
                data[self.id_field] = uuid.uuid4().hex

            existing_idx = self._find_index(data[self.id_field])
            if mode == StorageMode.APPEND and existing_idx is not None:
                raise DuplicateRecordError(
                    f"Record with {self.id_field}={data[self.id_field]} already exists",
                    details={"id_field": self.id_field, "id": data[self.id_field]},
                )
            if mode == StorageMode.OVERWRITE and existing_idx is not None:
                self._records[existing_idx] = data
                self._save()
                return data

            data.setdefault("_created_at", datetime.utcnow().isoformat())
            data["_updated_at"] = datetime.utcnow().isoformat()
            if existing_idx is not None:
                self._records[existing_idx] = data
            else:
                self._records.append(data)
            self._save()
            return data

    def get(self, record_id: str) -> Optional[Dict[str, Any]]:
        """Lấy bản ghi theo id."""
        with self._lock:
            self._ensure_loaded()
            idx = self._find_index(record_id)
            if idx is None:
                return None
            return dict(self._records[idx])

    def get_or_raise(self, record_id: str) -> Dict[str, Any]:
        """Lấy bản ghi theo id, ném lỗi nếu không tìm thấy."""
        rec = self.get(record_id)
        if rec is None:
            raise RecordNotFoundError(
                f"Record {record_id} not found in collection {self.name}",
                details={"collection": self.name, "id": record_id},
            )
        return rec

    def list(
        self,
        filters: Optional[StorageFilter] = None,
        page: int = 1,
        page_size: int = 100,
        sort_by: Optional[str] = None,
        descending: bool = False,
    ) -> List[Dict[str, Any]]:
        """Lấy danh sách bản ghi với lọc, phân trang, sắp xếp."""
        with self._lock:
            self._ensure_loaded()
            result = list(self._records)
            if filters is not None:
                result = [r for r in result if filters.matches(r)]
            if sort_by:
                result.sort(
                    key=lambda r: r.get(sort_by) or 0,
                    reverse=descending,
                )
            page = max(page, 1)
            page_size = max(1, min(page_size, 1000))
            start = (page - 1) * page_size
            return [dict(r) for r in result[start : start + page_size]]

    def update(self, record_id: str, updates: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Cập nhật bản ghi theo id."""
        with self._lock:
            self._ensure_loaded()
            idx = self._find_index(record_id)
            if idx is None:
                return None
            data = dict(self._records[idx])
            data.update(updates)
            data[self.id_field] = record_id
            data["_updated_at"] = datetime.utcnow().isoformat()
            self._records[idx] = data
            self._save()
            return dict(data)

    def delete(self, record_id: str) -> bool:
        """Xóa bản ghi theo id."""
        with self._lock:
            self._ensure_loaded()
            idx = self._find_index(record_id)
            if idx is None:
                return False
            self._records.pop(idx)
            self._save()
            return True

    def count(self, filters: Optional[StorageFilter] = None) -> int:
        """Đếm số bản ghi."""
        with self._lock:
            self._ensure_loaded()
            if filters is None:
                return len(self._records)
            return sum(1 for r in self._records if filters.matches(r))

    def clear(self) -> None:
        """Xóa toàn bộ dữ liệu."""
        with self._lock:
            self._records = []
            self._save()

    def import_records(
        self, records: List[Dict[str, Any]], mode: StorageMode = StorageMode.APPEND
    ) -> int:
        """Nhập hàng loạt bản ghi. Trả về số bản ghi thành công."""
        imported = 0
        with self._lock:
            for rec in records:
                try:
                    self.insert(rec, mode=mode)
                    imported += 1
                except DuplicateRecordError:
                    if mode == StorageMode.UPSERT:
                        rid = rec.get(self.id_field)
                        if rid:
                            self.update(str(rid), rec)
                            imported += 1
                    continue
        return imported

    def _find_index(self, record_id: Any) -> Optional[int]:
        for i, rec in enumerate(self._records):
            if rec.get(self.id_field) == record_id:
                return i
        return None

    @property
    def file_path(self) -> Path:
        return self._file

    @property
    def record_count(self) -> int:
        return self.count()


class LocalStorage:
    """Quản lý toàn bộ local storage - nhiều collection (JSON files)."""

    def __init__(self, storage_dir: Optional[Path] = None) -> None:
        self._storage_dir = Path(storage_dir) if storage_dir else DEFAULT_STORAGE_DIR
        self._data_dir = self._storage_dir / "data"
        self._data_dir.mkdir(parents=True, exist_ok=True)
        self._collections: Dict[str, LocalStorageCollection] = {}
        self._lock = threading.RLock()

    @property
    def storage_dir(self) -> Path:
        return self._storage_dir

    @property
    def data_dir(self) -> Path:
        return self._data_dir

    def collection(self, name: str, id_field: str = DEFAULT_ID_FIELD) -> LocalStorageCollection:
        """Lấy (hoặc tạo) một collection."""
        with self._lock:
            if name not in self._collections:
                self._collections[name] = LocalStorageCollection(name, self._data_dir, id_field)
            return self._collections[name]

    def get_collection(self, name: str) -> LocalStorageCollection:
        """Lấy collection, lỗi nếu không tồn tại."""
        with self._lock:
            if name not in self._collections:
                if not (self._data_dir / f"{name}.json").exists():
                    raise StorageNotFoundError(
                        f"Collection {name} not found",
                        details={"collection": name},
                    )
                self._collections[name] = LocalStorageCollection(name, self._data_dir)
            return self._collections[name]

    def list_collections(self) -> List[str]:
        """Danh sách các collection đã tồn tại trên disk."""
        if self._data_dir.exists():
            return sorted(
                p.stem for p in self._data_dir.glob("*.json") if p.stem != COLLECTION_META_FILE
            )
        return []

    def drop_collection(self, name: str) -> bool:
        """Xóa một collection."""
        with self._lock:
            self._collections.pop(name, None)
            file = self._data_dir / f"{name}.json"
            if file.exists():
                file.unlink()
                return True
            return False

    def get_stats(self) -> Dict[str, Any]:
        """Thống kê toàn bộ storage."""
        result: Dict[str, Any] = {"collections": {}, "total_records": 0}
        for name in self.list_collections():
            count = self.get_collection(name).count()
            result["collections"][name] = count
            result["total_records"] += count
        return result


# Singleton toàn cục
local_storage: LocalStorage = LocalStorage()
