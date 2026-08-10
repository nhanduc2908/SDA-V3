"""Data Importer - Nhập dữ liệu từ file vào Local Storage.

Hỗ trợ import từ JSON, CSV, YAML.
KHÔNG sử dụng CSDL - dữ liệu nhập được lưu vào local JSON files.
"""

from __future__ import annotations

import csv
import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional

import yaml

from database.constants import ImportFormat, ImportStatus, StorageMode
from database.exceptions import ImportError, InvalidFormatError
from database.local_storage import LocalStorage

# Các đuôi file được hỗ trợ
SUPPORTED_EXTENSIONS: Dict[str, ImportFormat] = {
    ".json": ImportFormat.JSON,
    ".yaml": ImportFormat.YAML,
    ".yml": ImportFormat.YAML,
    ".csv": ImportFormat.CSV,
}


@dataclass
class ImportConfig:
    """Cấu hình cho quá trình import."""

    collection_name: str
    id_field: str = "id"
    mode: StorageMode = StorageMode.APPEND
    clear_before_import: bool = False
    column_mapping: Dict[str, str] = field(default_factory=dict)
    transform: Optional[Callable[[Dict[str, Any]], Dict[str, Any]]] = None
    max_records: Optional[int] = None


@dataclass
class ImportResult:
    """Kết quả của quá trình import."""

    success: bool = True
    status: ImportStatus = ImportStatus.SUCCESS
    total_rows: int = 0
    imported_count: int = 0
    error_count: int = 0
    errors: List[Dict[str, Any]] = field(default_factory=list)
    message: str = ""

    def to_dict(self) -> Dict[str, Any]:
        return {
            "success": self.success,
            "status": self.status.value,
            "total_rows": self.total_rows,
            "imported_count": self.imported_count,
            "error_count": self.error_count,
            "errors": self.errors[:50],
            "message": self.message,
        }


class DataImporter:
    """Nhập dữ liệu từ file vào Local Storage."""

    def __init__(self, storage: LocalStorage) -> None:
        self._storage = storage

    # ------------------------------------------------------------------
    # Entry point
    # ------------------------------------------------------------------
    def import_file(self, file_path: str | Path, config: ImportConfig) -> ImportResult:
        """Import dữ liệu từ một file vào collection."""
        path = Path(file_path)
        if not path.exists():
            raise ImportError(f"File not found: {path}")

        fmt = self._detect_format(path)
        records = self._read_file(path, fmt, config)

        if config.transform:
            records = [config.transform(r) for r in records if r]

        if config.max_records is not None:
            records = records[: config.max_records]

        return self._import_records(records, config)

    def import_data(
        self,
        data: List[Dict[str, Any]],
        collection_name: str,
        id_field: str = "id",
        mode: StorageMode = StorageMode.APPEND,
    ) -> ImportResult:
        """Import dữ liệu trực tiếp (list of dict) vào collection."""
        config = ImportConfig(
            collection_name=collection_name,
            id_field=id_field,
            mode=mode,
        )
        return self._import_records(data, config)

    # ------------------------------------------------------------------
    # Các loại file
    # ------------------------------------------------------------------
    def import_json(self, file_path: str | Path, config: ImportConfig) -> ImportResult:
        return self.import_file(file_path, config)

    def import_csv(self, file_path: str | Path, config: ImportConfig) -> ImportResult:
        return self.import_file(file_path, config)

    def import_yaml(self, file_path: str | Path, config: ImportConfig) -> ImportResult:
        return self.import_file(file_path, config)

    # ------------------------------------------------------------------
    # Nội bộ
    # ------------------------------------------------------------------
    def _detect_format(self, path: Path) -> ImportFormat:
        ext = path.suffix.lower()
        if ext not in SUPPORTED_EXTENSIONS:
            raise InvalidFormatError(
                f"Unsupported file format: {ext}",
                details={
                    "file": str(path),
                    "supported": list(SUPPORTED_EXTENSIONS.keys()),
                },
            )
        return SUPPORTED_EXTENSIONS[ext]

    def _read_file(self, path: Path, fmt: ImportFormat, config: ImportConfig) -> List[Dict[str, Any]]:
        try:
            if fmt == ImportFormat.JSON:
                return self._read_json(path)
            if fmt == ImportFormat.CSV:
                return self._read_csv(path, config)
            if fmt == ImportFormat.YAML:
                return self._read_yaml(path)
        except InvalidFormatError:
            raise
        except Exception as exc:
            raise ImportError(f"Failed to read file {path}: {exc}") from exc
        raise InvalidFormatError(f"Unsupported format: {fmt.value}")

    def _read_json(self, path: Path) -> List[Dict[str, Any]]:
        with path.open("r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, dict):
            if "data" in data and isinstance(data["data"], list):
                return [dict(r) for r in data["data"] if isinstance(r, dict)]
            return [dict(data)]
        if isinstance(data, list):
            return [dict(r) for r in data if isinstance(r, dict)]
        raise InvalidFormatError("JSON must be an object or array of objects")

    def _read_csv(self, path: Path, config: ImportConfig) -> List[Dict[str, Any]]:
        mapping = config.column_mapping
        records: List[Dict[str, Any]] = []
        with path.open("r", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            for row in reader:
                record: Dict[str, Any] = {}
                for col, value in row.items():
                    if col is None:
                        continue
                    target = mapping.get(col, col)
                    record[target] = value
                records.append(record)
        return records

    def _read_yaml(self, path: Path) -> List[Dict[str, Any]]:
        with path.open("r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
        if isinstance(data, list):
            return [dict(r) for r in data if isinstance(r, dict)]
        if isinstance(data, dict):
            if "data" in data and isinstance(data["data"], list):
                return [dict(r) for r in data["data"] if isinstance(r, dict)]
        raise InvalidFormatError("YAML must be a list of objects")

    def _import_records(self, records: List[Dict[str, Any]], config: ImportConfig) -> ImportResult:
        collection = self._storage.collection(config.collection_name, id_field=config.id_field)

        if config.clear_before_import:
            collection.clear()

        result = ImportResult(total_rows=len(records))

        for i, record in enumerate(records):
            try:
                collection.insert(record, mode=config.mode)
                result.imported_count += 1
            except Exception as exc:
                result.error_count += 1
                result.success = False
                error_msg = getattr(exc, "message", None) or str(exc)
                result.errors.append({"row": i + 1, "error": error_msg})

        if result.error_count > 0 and result.imported_count > 0:
            result.status = ImportStatus.SUCCESS_WITH_ERRORS
            result.message = (
                f"Imported {result.imported_count}/{result.total_rows}, "
                f"{result.error_count} errors"
            )
        elif result.error_count == result.total_rows and result.total_rows > 0:
            result.status = ImportStatus.FAILED
            result.message = f"Import failed: all {result.error_count} rows had errors"
        else:
            result.status = ImportStatus.SUCCESS
            result.message = f"Imported {result.imported_count} records successfully"

        return result
