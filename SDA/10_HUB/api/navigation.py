"""
NAVIGATION API - API cho navigation/sidebar

Tương ứng GET /api/hub/navigation
"""

from __future__ import annotations

import logging
from typing import Dict, Any, List, Optional


class NavigationAPI:
    """API truy cập navigation."""

    def __init__(self, navigation_service=None):
        self.logger = logging.getLogger(__name__)
        self.navigation_service = navigation_service

    def get_navigation(self, role: str = "guest") -> Dict[str, Any]:
        """Lấy menu navigation theo role."""
        if not self.navigation_service:
            return {"success": False, "error": "Navigation chưa sẵn sàng", "menu": []}
        menu = self.navigation_service.get_menu(role)
        return {"success": True, "role": role, "menu": menu}

    def get_sidebar(self, role: str = "guest", include_health: bool = True) -> Dict[str, Any]:
        """Lấy sidebar động."""
        if not self.navigation_service:
            return {"success": False, "error": "Navigation chưa sẵn sàng"}
        sidebar = self.navigation_service.get_sidebar(role, include_health)
        return {"success": True, "sidebar": sidebar}

    def get_items(self) -> Dict[str, Any]:
        """Lấy tất cả navigation items."""
        if not self.navigation_service:
            return {"success": False, "error": "Navigation chưa sẵn sàng", "items": []}
        return {"success": True, "items": self.navigation_service.get_navigation_items()}
