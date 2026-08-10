"""Constants - Hằng số cho Database System (local storage)."""

from enum import Enum
from pathlib import Path

# Thư mục lưu trữ dữ liệu mặc định
DEFAULT_STORAGE_DIR = Path(__file__).resolve().parent.parent / "storage"

# Thư mục dữ liệu nhập vào
DEFAULT_IMPORT_DIR = DEFAULT_STORAGE_DIR / "import"

# Thư mục dữ liệu collection
DEFAULT_DATA_DIR = DEFAULT_STORAGE_DIR / "data"

# File metadata của collection
COLLECTION_META_FILE = "collection.json"


class ImportFormat(str, Enum):
    """Định dạng dữ liệu nhập hỗ trợ."""

    JSON = "json"
    CSV = "csv"
    EXCEL = "xlsx"
    XML = "xml"
    YAML = "yaml"


class ImportStatus(str, Enum):
    """Trạng thái kết quả import."""

    SUCCESS = "success"
    SUCCESS_WITH_ERRORS = "success_with_errors"
    FAILED = "failed"


class StorageMode(str, Enum):
    """Chế độ ghi dữ liệu."""

    APPEND = "append"  # Thêm mới
    OVERWRITE = "overwrite"  # Ghi đè
    UPSERT = "upsert"  # Thêm hoặc cập nhật theo id


# Giới hạn
MAX_FILE_SIZE_MB = 100
MAX_IMPORT_ROWS = 100_000
