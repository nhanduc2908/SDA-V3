"""
DEPENDENCY REGISTRY - Danh bạ dependency cho HUB Control Plane

Quản lý danh sách dependencies mà các hệ thống khai báo.
Cung cấp dữ liệu cho DependencyChecker phát hiện chu trình.
"""

from __future__ import annotations

import logging
from typing import Dict, Any, List, Set, Optional
from datetime import datetime

from ..contracts.system_contract import SystemContract


class DependencyRegistry:
    """Registry quản lý dependencies."""

    # Các hệ thống nền tảng (dependency phải hướng về đây)
    FOUNDATION = {"CORE", "DATABASE", "SHARED", "CONFIG", "API", "HUB"}

    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._dependencies: Dict[str, Set[str]] = {}  # system_id -> set dependency ids

    def register_from_contract(self, contract: SystemContract) -> bool:
        """Đăng ký dependencies từ contract."""
        if not contract or not contract.id:
            return False
        self._dependencies[contract.id] = set(contract.runtime.dependencies)
        return True

    def unregister_system(self, system_id: str):
        """Gỡ dependencies của một hệ thống."""
        self._dependencies.pop(system_id, None)

    def get(self, system_id: str) -> Set[str]:
        return self._dependencies.get(system_id, set())

    def get_all(self) -> Dict[str, Set[str]]:
        return {k: set(v) for k, v in self._dependencies.items()}

    def get_dependents(self, system_id: str) -> List[str]:
        """Lấy các hệ thống phụ thuộc vào system_id."""
        return [k for k, deps in self._dependencies.items() if system_id in deps]

    def get_invalid(self) -> Dict[str, List[str]]:
        """Các dependency không nằm trong danh sách hệ thống đã biết."""
        known = set(self._dependencies.keys()) | self.FOUNDATION
        invalid = {}
        for system_id, deps in self._dependencies.items():
            bad = [d for d in deps if d not in known]
            if bad:
                invalid[system_id] = bad
        return invalid

    def count(self) -> int:
        return len(self._dependencies)

    def summary(self) -> Dict[str, Any]:
        return {
            "total_systems": self.count(),
            "invalid_dependencies": self.get_invalid(),
            "timestamp": datetime.now().isoformat(),
        }
