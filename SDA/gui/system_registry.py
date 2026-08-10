# ============================================================
# system_registry.py - REGISTRY QUẢN LÝ 43 HỆ THỐNG SDA
# ============================================================

import os
import socket
from pathlib import Path
from datetime import datetime
from .systems_config import SYSTEMS, SYSTEM_GROUPS, HUB_SYSTEM

# Thư mục gốc SDA
ROOT = Path(__file__).resolve().parent.parent


class SystemRegistry:
    """Registry quản lý và kiểm tra trạng thái 43 hệ thống SDA"""

    def __init__(self):
        self.systems = {}
        self._load()

    def _load(self):
        """Nạp toàn bộ 43 hệ thống vào registry"""
        for sys_data in SYSTEMS:
            sys_data = dict(sys_data)
            sys_data["status"] = self._detect_status(sys_data)
            sys_data["online"] = self._check_port(sys_data.get("port", 0))
            self.systems[sys_data["code"]] = sys_data

    def _detect_status(self, sys_data):
        """Xác định trạng thái hệ thống dựa trên thư mục/phim tạp"""
        path = ROOT / sys_data.get("path", "")
        if not path.exists():
            return "missing"
        files = list(path.rglob("*")) if path.is_dir() else []
        if not files:
            return "empty"
        return "present"

    def _check_port(self, port, timeout=0.3):
        """Kiểm tra cổng có đang mở không"""
        if not port or port <= 0:
            return False
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(timeout)
            result = sock.connect_ex(("127.0.0.1", port))
            sock.close()
            return result == 0
        except Exception:
            return False

    def get_all(self):
        """Lấy tất cả hệ thống"""
        return list(self.systems.values())

    def get_by_code(self, code):
        """Lấy hệ thống theo mã"""
        return self.systems.get(code)

    def get_by_group(self, group):
        """Lấy hệ thống theo nhóm"""
        return [s for s in self.systems.values() if s["group"] == group]

    def get_groups(self):
        """Lấy danh sách nhóm"""
        return SYSTEM_GROUPS

    def get_stats(self):
        """Lấy thống kê tổng quan"""
        total = len(self.systems)
        present = sum(1 for s in self.systems.values() if s["status"] == "present")
        empty = sum(1 for s in self.systems.values() if s["status"] == "empty")
        missing = sum(1 for s in self.systems.values() if s["status"] == "missing")
        online = sum(1 for s in self.systems.values() if s["online"])
        groups = {}
        for s in self.systems.values():
            g = s["group"]
            groups.setdefault(g, {"total": 0, "present": 0})
            groups[g]["total"] += 1
            if s["status"] == "present":
                groups[g]["present"] += 1
        return {
            "total": total,
            "present": present,
            "empty": empty,
            "missing": missing,
            "online": online,
            "groups": groups,
        }

    def get_hub(self):
        """Lấy thông tin HUB"""
        info = dict(HUB_SYSTEM)
        info["status"] = self._detect_status(HUB_SYSTEM)
        info["online"] = self._check_port(HUB_SYSTEM.get("port", 0))
        return info

    def refresh(self):
        """Làm mới trạng thái"""
        for code, sys_data in self.systems.items():
            sys_data["status"] = self._detect_status(sys_data)
            sys_data["online"] = self._check_port(sys_data.get("port", 0))
        return self.get_stats()


# Singleton
_registry = None


def get_registry():
    global _registry
    if _registry is None:
        _registry = SystemRegistry()
    return _registry
