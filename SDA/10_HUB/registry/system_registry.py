"""
SYSTEM REGISTRY - Danh bạ hệ thống cho HUB Control Plane

Quản lý danh sách các hệ thống SDA đã được đăng ký, cùng trạng thái
của chúng (registered, running, degraded, stopped...).
"""

from __future__ import annotations

import logging
from typing import Dict, Any, Optional, List
from datetime import datetime

from ..contracts.system_contract import SystemContract


SYSTEM_STATUS = ["registered", "running", "degraded", "stopped", "disabled", "error"]


class SystemRegistry:
    """Registry quản lý các hệ thống đã đăng ký."""

    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._systems: Dict[str, Dict[str, Any]] = {}

    def register(self, contract: SystemContract) -> bool:
        """Đăng ký một hệ thống từ SystemContract."""
        if not contract or not contract.id:
            return False

        self._systems[contract.id] = {
            "contract": contract,
            "status": "registered",
            "registered_at": datetime.now().isoformat(),
            "last_health": None,
            "health_status": "unknown",
        }
        self.logger.info(f"✅ System registered: {contract.id}")
        return True

    def unregister(self, system_id: str) -> bool:
        """Gỡ đăng ký hệ thống."""
        if system_id in self._systems:
            del self._systems[system_id]
            self.logger.info(f"System unregistered: {system_id}")
            return True
        return False

    def get(self, system_id: str) -> Optional[Dict[str, Any]]:
        """Lấy thông tin hệ thống."""
        return self._systems.get(system_id)

    def get_contract(self, system_id: str) -> Optional[SystemContract]:
        entry = self._systems.get(system_id)
        return entry["contract"] if entry else None

    def get_all(self) -> List[Dict[str, Any]]:
        """Lấy tất cả hệ thống."""
        return list(self._systems.values())

    def get_all_contracts(self) -> List[SystemContract]:
        return [e["contract"] for e in self._systems.values()]

    def get_ids(self) -> List[str]:
        return list(self._systems.keys())

    def count(self) -> int:
        return len(self._systems)

    def set_status(self, system_id: str, status: str) -> bool:
        if system_id not in self._systems:
            return False
        if status not in SYSTEM_STATUS:
            return False
        self._systems[system_id]["status"] = status
        return True

    def get_status(self, system_id: str) -> Optional[str]:
        entry = self._systems.get(system_id)
        return entry["status"] if entry else None

    def set_health(self, system_id: str, health_status: str) -> bool:
        if system_id not in self._systems:
            return False
        self._systems[system_id]["health_status"] = health_status
        self._systems[system_id]["last_health"] = datetime.now().isoformat()
        return True

    def get_by_group(self, group: str) -> List[Dict[str, Any]]:
        return [
            e for e in self._systems.values()
            if e["contract"].group == group
        ]

    def get_groups(self) -> Dict[str, int]:
        groups: Dict[str, int] = {}
        for e in self._systems.values():
            g = e["contract"].group or "other"
            groups[g] = groups.get(g, 0) + 1
        return groups

    def summary(self) -> Dict[str, Any]:
        """Thống kê tổng quan registry."""
        status_counts: Dict[str, int] = {}
        for e in self._systems.values():
            st = e["status"]
            status_counts[st] = status_counts.get(st, 0) + 1
        return {
            "total": self.count(),
            "statuses": status_counts,
            "groups": self.get_groups(),
            "timestamp": datetime.now().isoformat(),
        }
