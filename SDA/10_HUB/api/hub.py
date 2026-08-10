"""
HUB API - Facade API tổng hợp cho Control Plane

Cung cấp một điểm truy cập thống nhất cho tất cả API:
- /api/hub/systems
- /api/hub/navigation
- /api/hub/health
- /api/hub/events
- /api/hub/permissions
"""

from __future__ import annotations

import logging
from typing import Dict, Any, List, Optional


class HubAPI:
    """Facade API cho toàn bộ HUB."""

    def __init__(self, systems=None, navigation=None, health=None,
                 events=None, permission_registry=None):
        self.logger = logging.getLogger(__name__)
        self.systems = systems
        self.navigation = navigation
        self.health = health
        self.events = events
        self.permission_registry = permission_registry

    def routes(self) -> Dict[str, Any]:
        """Liệt kê các route có sẵn."""
        return {
            "success": True,
            "routes": [
                "/api/hub/systems",
                "/api/hub/systems/{id}",
                "/api/hub/navigation",
                "/api/hub/navigation/sidebar",
                "/api/hub/health",
                "/api/hub/events",
                "/api/hub/permissions",
            ],
        }

    # ---- Permissions ----
    def list_permissions(self, role: str = None) -> Dict[str, Any]:
        """Liệt kê permissions."""
        if not self.permission_registry:
            return {"success": False, "error": "Permission registry chưa sẵn sàng"}
        perms = self.permission_registry.get_all()
        if role:
            perms = [p for p in perms if self.permission_registry.get_role_permissions(role)]
        return {
            "success": True,
            "count": len(perms),
            "permissions": perms,
            "roles": self.permission_registry.get_roles(),
        }

    def get_status(self) -> Dict[str, Any]:
        """Tổng trạng thái HUB API."""
        result = {
            "success": True,
            "components": {
                "systems": self.systems is not None,
                "navigation": self.navigation is not None,
                "health": self.health is not None,
                "events": self.events is not None,
                "permissions": self.permission_registry is not None,
            },
            "routes": self.routes().get("routes"),
        }
        return result
