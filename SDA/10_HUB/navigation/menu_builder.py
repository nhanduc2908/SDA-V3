"""
MENU BUILDER - Xây dựng cây menu từ Navigation Registry

Chuyển các navigation items thành cây menu phân cấp theo nhóm.
"""

from __future__ import annotations

import logging
from typing import Dict, Any, List
from datetime import datetime

from ..registry.navigation_registry import NavigationRegistry


class MenuBuilder:
    """Xây dựng menu từ registry navigation."""

    # Thứ tự và icon cho các nhóm chuẩn
    GROUP_META = {
        "core":       {"label": "Hệ thống lõi",      "icon": "🏗️"},
        "interface":  {"label": "Giao diện",         "icon": "🖥️"},
        "security":   {"label": "Bảo mật",           "icon": "🛡️"},
        "data":       {"label": "Dữ liệu",           "icon": "📊"},
        "document":   {"label": "Tài liệu",          "icon": "📂"},
        "workflow":   {"label": "Quy trình",         "icon": "🔄"},
        "monitoring": {"label": "Giám sát",          "icon": "📡"},
        "integration":{"label": "Tích hợp",          "icon": "🔌"},
        "admin":      {"label": "Quản trị",          "icon": "🛠️"},
        "support":    {"label": "Phụ trợ",           "icon": "🧪"},
        "platform":   {"label": "Platform Intelligence", "icon": "🧠"},
        "secureops":  {"label": "Secure Operations", "icon": "🔐"},
        "doctintel":  {"label": "Document Intelligence", "icon": "🧬"},
        "ctrlops":    {"label": "Control Operations", "icon": "🎛️"},
        "sva":        {"label": "Validation & Assurance", "icon": "✅"},
    }

    def __init__(self, navigation_registry: NavigationRegistry = None):
        self.logger = logging.getLogger(__name__)
        self.navigation_registry = navigation_registry or NavigationRegistry()

    def build_menu(self, filters: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        """Xây cây menu. filters có thể là {'role': str} để lọc theo quyền."""
        filters = filters or {}
        items = self.navigation_registry.get_all()

        # Lọc theo system_id nếu có
        if filters.get("system_ids"):
            allowed = set(filters["system_ids"])
            items = [i for i in items if i["system_id"] in allowed]

        # Nhóm theo group
        groups = {}
        for item in items:
            gkey = item["group"] or "other"
            groups.setdefault(gkey, []).append(item)

        # Sắp xếp nhóm theo thứ tự chuẩn
        group_order = self.navigation_registry.get_group_order()
        ordered_groups = [g for g in group_order if g in groups]

        menu = []
        for gkey in ordered_groups:
            g_meta = self.GROUP_META.get(gkey, {"label": gkey.upper(), "icon": "📁"})
            g_items = sorted(groups[gkey], key=lambda x: x.get("order", 999))
            menu.append({
                "key": gkey,
                "label": g_meta["label"],
                "icon": g_meta["icon"],
                "items": g_items,
            })
        return menu

    def build_flat(self, filters: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        """Xây danh sách phẳng (không nhóm)."""
        filters = filters or {}
        items = self.navigation_registry.get_all()
        if filters.get("system_ids"):
            allowed = set(filters["system_ids"])
            items = [i for i in items if i["system_id"] in allowed]
        return sorted(items, key=lambda x: x.get("order", 999))
