"""
NAVIGATION SERVICE - Dịch vụ navigation tổng hợp

Cung cấp API cho GUI/WUI/Dashboard/Mobile lấy navigation/sidebar.
"""

from __future__ import annotations

import logging
from typing import Dict, Any, List, Optional
from datetime import datetime

from ..registry.navigation_registry import NavigationRegistry
from ..rbac.authorization import Authorization
from ..health.health_checker import HealthChecker
from .menu_builder import MenuBuilder
from .sidebar_builder import SidebarBuilder


class NavigationService:
    """Dịch vụ navigation."""

    def __init__(self, navigation_registry: NavigationRegistry = None,
                 authorization: Authorization = None,
                 health_checker: HealthChecker = None):
        self.logger = logging.getLogger(__name__)
        self.navigation_registry = navigation_registry or NavigationRegistry()
        self.authorization = authorization
        self.health_checker = health_checker
        self.menu_builder = MenuBuilder(self.navigation_registry)
        self.sidebar_builder = SidebarBuilder(
            navigation_registry, authorization, health_checker)

    def get_menu(self, role: str = "guest") -> List[Dict[str, Any]]:
        """Lấy menu theo role."""
        all_items = self.navigation_registry.get_all()
        if self.authorization:
            allowed = set(self.authorization.filter_systems(
                role, [i["system_id"] for i in all_items]))
            filters = {"system_ids": allowed}
        else:
            filters = None
        return self.menu_builder.build_menu(filters)

    def get_sidebar(self, role: str = "guest",
                    include_health: bool = True) -> Dict[str, Any]:
        """Lấy sidebar động."""
        return self.sidebar_builder.build(role=role, include_health=include_health)

    def get_navigation_items(self) -> List[Dict[str, Any]]:
        return self.navigation_registry.get_all()
