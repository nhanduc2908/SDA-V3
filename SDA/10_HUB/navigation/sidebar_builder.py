"""
SIDEBAR BUILDER - Sinh dữ liệu sidebar động

Kết hợp:
- Navigation Registry (menu)
- RBAC (lọc quyền)
- Health (lọc/đánh dấu trạng thái)

Tạo ra cấu trúc sidebar sẵn cho GUI/WUI/Dashboard/Mobile.
"""

from __future__ import annotations

import logging
from typing import Dict, Any, List, Optional
from datetime import datetime

from ..registry.navigation_registry import NavigationRegistry
from ..rbac.authorization import Authorization
from ..health.health_checker import HealthChecker


class SidebarBuilder:
    """Xây dựng sidebar động."""

    HEALTH_ICON = {
        "online": "🟢",
        "degraded": "🟡",
        "offline": "🔴",
        "unknown": "⚪",
    }

    def __init__(self, navigation_registry: NavigationRegistry = None,
                 authorization: Authorization = None,
                 health_checker: HealthChecker = None):
        self.logger = logging.getLogger(__name__)
        self.navigation_registry = navigation_registry or NavigationRegistry()
        self.authorization = authorization
        self.health_checker = health_checker

    def _health_icon(self, system_id: str) -> str:
        if not self.health_checker:
            return ""
        status = self.health_checker.get_status(system_id)
        return self.HEALTH_ICON.get(status, "")

    def build(self, role: str = "guest",
              include_health: bool = True,
              include_overview: bool = True) -> Dict[str, Any]:
        """Xây dựng cấu trúc sidebar."""
        from .menu_builder import MenuBuilder
        menu_builder = MenuBuilder(self.navigation_registry)

        all_items = self.navigation_registry.get_all()

        # 1) Lọc theo RBAC
        if self.authorization:
            allowed_ids = set(self.authorization.filter_systems(
                role, [i["system_id"] for i in all_items]))
            all_items = [i for i in all_items if i["system_id"] in allowed_ids]

        # 2) Xây menu theo nhóm
        menu = []
        group_order = self.navigation_registry.get_group_order()
        groups = {}
        for item in all_items:
            gkey = item["group"] or "other"
            groups.setdefault(gkey, []).append(item)

        for gkey in group_order:
            if gkey not in groups:
                continue
            g_items = sorted(groups[gkey], key=lambda x: x.get("order", 999))
            group_items = []
            for it in g_items:
                entry = {
                    "system_id": it["system_id"],
                    "label": it["label"],
                    "icon": it["icon"],
                    "route": it["route"],
                }
                if include_health:
                    entry["health"] = self._health_icon(it["system_id"])
                group_items.append(entry)
            menu.append({
                "key": gkey,
                "label": MenuBuilder.GROUP_META.get(gkey, {"label": gkey.upper(), "icon": "📁"})["label"],
                "icon": MenuBuilder.GROUP_META.get(gkey, {"label": "", "icon": "📁"})["icon"],
                "items": group_items,
            })

        sidebar = {
            "role": role,
            "menu": menu,
            "total_systems": sum(len(g["items"]) for g in menu),
            "timestamp": datetime.now().isoformat(),
        }
        if include_overview:
            sidebar["overview"] = {"label": "Overview", "icon": "🏠", "route": "/"}
        return sidebar
