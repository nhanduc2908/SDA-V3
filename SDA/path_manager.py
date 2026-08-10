# ============================================================
# path_manager.py - QUẢN LÝ ĐƯỜNG DẪN TẬP TRUNG CHO SDA
# Giúp hệ thống chạy ổn định từ bất kỳ thư mục nào
# ============================================================

import os
import sys
from pathlib import Path


class PathManager:
    """Quản lý đường dẫn tập trung cho toàn bộ hệ thống SDA."""

    def __init__(self):
        # Thư mục gốc SDA = thư mục chứa path_manager.py
        self._root = Path(__file__).resolve().parent
        self._initialized = False

    def initialize(self, mount_cwd=True):
        """Khởi tạo Path Manager: thêm SDA root vào sys.path và (tùy chọn) chuyển CWD."""
        self._initialized = True
        if str(self._root) not in sys.path:
            sys.path.insert(0, str(self._root))
        # Thêm thư mục gui để import trực tiếp nếu cần
        gui_dir = self._root / "gui"
        if str(gui_dir) not in sys.path:
            sys.path.insert(0, str(gui_dir))
        if mount_cwd:
            try:
                os.chdir(self._root)
            except OSError:
                pass
        return self

    @property
    def root(self) -> Path:
        return self._root

    def get_path(self, relative: str) -> Path:
        """Chuyển đường dẫn tương đối thành tuyệt đối dựa trên root SDA."""
        return self._root / relative

    def file_exists(self, relative: str) -> bool:
        """Kiểm tra file tồn tại (tương đối với root SDA)."""
        return self.get_path(relative).exists()

    def ensure_dir(self, relative: str) -> Path:
        """Tạo thư mục nếu chưa có, trả về đường dẫn tuyệt đối."""
        path = self.get_path(relative)
        path.mkdir(parents=True, exist_ok=True)
        return path

    def read_json(self, relative, default=None):
        """Đọc file JSON an toàn, trả về default nếu lỗi/thiếu."""
        import json
        path = self.get_path(relative)
        if not path.exists():
            return default
        try:
            with open(path, "r", encoding="utf-8-sig") as f:
                return json.load(f)
        except Exception:
            return default

    def write_json(self, relative, data):
        """Ghi file JSON an toàn, tự tạo thư mục."""
        import json
        path = self.get_path(relative)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return path


# Singleton
_path_manager = None


def get_path_manager() -> PathManager:
    """Lấy instance PathManager toàn cục."""
    global _path_manager
    if _path_manager is None:
        _path_manager = PathManager()
    return _path_manager


# Helper nhanh dùng chung
def initialize_paths(mount_cwd=True):
    """Khởi tạo toàn cục chỉ một lần."""
    pm = get_path_manager()
    if not pm._initialized:
        pm.initialize(mount_cwd=mount_cwd)
    return pm

