"""
NAVIGATION REGISTRY - Danh bạ navigation cho HUB Control Plane

Quản lý các mục menu/navigation được sinh từ SystemContract của
các hệ thống đã đăng ký.
"""

from __future__ import annotations

import logging
from typing import Dict, Any, List, Optional
from datetime import datetime

from ..contracts.system_contract import SystemContract


class NavigationRegistry:
    """Registry quản lý navigation/menu."""

    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._items: Dict[str, Dict[str, Any]] = {}

    def register_from_contract(self, contract: SystemContract) -> bool:
        """Đăng ký navigation item từ SystemContract."""
        if not contract or not contract.id:
            return False
        nav = contract.navigation
        self._items[contract.id] = {
            "system_id": contract.id,
            "label": nav.label or contract.name,
            "icon": nav.icon or contract.icon or "📦",
            "route": nav.route or f"/{contract.id.lower()}",
            "parent": nav.parent or contract.group.upper(),
            "order": nav.order,
            "group": contract.group,
            "enabled": contract.enabled,
        }
        return True

    def unregister(self, system_id: str) -> bool:
        if system_id in self._items:
            del self._items[system_id]
            return True
        return False

    def get(self, system_id: str) -> Optional[Dict[str, Any]]:
        return self._items.get(system_id)

    def get_all(self) -> List[Dict[str, Any]]:
        return list(self._items.values())

    def get_by_parent(self, parent: str) -> List[Dict[str, Any]]:
        return [i for i in self._items.values() if i["parent"] == parent]

    def get_groups(self) -> List[str]:
        groups = sorted({i["group"] for i in self._items.values()})
        return groups

    def get_group_order(self) -> List[str]:
        """Thứ tự nhóm theo định nghĩa chuẩn."""
        order = [
            "core", "interface", "security", "data", "document",
            "workflow", "monitoring", "integration", "admin", "support",
            "platform", "secureops", "doctintel", "ctrlops", "sva",
        ]
        present = {i["group"] for i in self._items.values()}
        return [g for g in order if g in present] + [g for g in present if g not in order]

    def count(self) -> int:
        return len(self._items)

    def summary(self) -> Dict[str, Any]:
        return {
            "total": self.count(),
            "groups": self.get_groups(),
            "timestamp": datetime.now().isoformat(),
        }
