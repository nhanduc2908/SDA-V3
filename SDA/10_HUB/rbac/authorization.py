"""
AUTHORIZATION - Engine phân quyền cho RBAC

Kiểm tra quyền truy cập của user/role đối với resource/action.
"""

from __future__ import annotations

import logging
from typing import Dict, Any, List, Optional, Set
from datetime import datetime

from ..registry.permission_registry import PermissionRegistry
from .role_manager import RoleManager


class Authorization:
    """Engine phân quyền."""

    # Ánh xạ hệ thống -> prefix permission nhóm
    SYSTEM_GROUP_PREFIX = {
        "CORE": "CORE", "DATABASE": "CORE", "API": "CORE", "SHARED": "CORE", "CONFIG": "CORE",
        "GUI": "UI", "WUI": "UI", "DASHBOARD": "UI", "MOBILE": "UI",
        "SOC": "SEC", "SECURITY": "SEC", "UMS": "SEC", "AMS": "SEC", "AUD": "SEC", "LOG": "SEC",
        "DBADC": "DATA", "SDAIS": "DATA", "ANALYTICS": "DATA", "SEARCH": "DATA",
        "DMS": "DOC", "FMS": "DOC", "KMS": "DOC", "RMS": "DOC", "EXIM": "DOC",
        "WFS": "WF", "TASK": "WF", "SCHEDULER": "WF", "QUEUE": "WF",
        "MON": "MON", "NOC": "MON", "ROC": "MON", "NTS": "MON", "BRS": "MON",
        "INT": "INT", "PLUGINS": "INT", "CACHE": "INT",
        "ADMIN": "ADM", "DEPLOY": "ADM", "TRANSLATION": "ADM", "PAYMENT": "ADM",
        "TESTS": "SUP", "DOCS": "SUP", "SCRIPTS": "SUP",
        # SDA 45-50 Intelligence Cluster
        "SPO": "PLT", "PMS": "PLT", "AIMS": "PLT",
        "SRP": "SRO",
        "IDCS": "DCI", "DCS": "DCI",
        # SDA 51-54 Control Support + 55 Validation & Assurance
        "CMS": "CTRL", "EMS": "CTRL", "DGS": "CTRL", "VGS": "CTRL",
        "SVA": "SVA",
    }

    # Roles được phép truy cập hệ thống privileged (VD: SRP)
    PRIVILEGED_SYSTEMS = {
        "SRP",
    }
    PRIVILEGED_ROLES = {
        "super_admin", "system_admin", "security_admin",
    }

    def __init__(self, role_manager: Optional[RoleManager] = None,
                 permission_registry: Optional[PermissionRegistry] = None):
        self.logger = logging.getLogger(__name__)
        self.role_manager = role_manager or RoleManager()
        self.permission_registry = permission_registry or PermissionRegistry()

    # ---- Permission lookup ----
    def build_permission_for(self, system_id: str) -> str:
        """Tạo tên quyền check cho một hệ thống (VIEW)."""
        prefix = self.SYSTEM_GROUP_PREFIX.get(system_id.upper(), system_id.upper())
        return f"{prefix}.VIEW"

    def is_privileged(self, system_id: str, role: str) -> bool:
        """Hệ thống privileged chỉ cho admin roles truy cập."""
        if system_id.upper() not in self.PRIVILEGED_SYSTEMS:
            return False
        return role in self.PRIVILEGED_ROLES

    def can(self, role: str, permission: str) -> bool:
        """User có quyền cụ thể hay không."""
        if role == "super_admin":
            return True
        # Kiểm tra permission tồn tại trong registry
        if not self.permission_registry.has(permission) and "*" not in permission:
            return False
        return self.role_manager.has_permission(role, permission)

    def can_access_system(self, role: str, system_id: str) -> bool:
        """User có thể truy cập hệ thống không."""
        if role == "super_admin":
            return True
        # Hệ thống privileged (SRP) chỉ cho phép admin roles
        if system_id.upper() in self.PRIVILEGED_SYSTEMS:
            return self.is_privileged(system_id, role)
        view_perm = self.build_permission_for(system_id)
        return self.can(role, view_perm)

    def can_access_group(self, role: str, group: str) -> bool:
        """User có thể truy cập nhóm hệ thống không."""
        if role == "super_admin":
            return True
        # Lấy permissions của nhóm
        perms = self.permission_registry.get_by_category(group)
        for perm in perms:
            if self.can(role, perm):
                return True
        return False

    # ---- Filtering helper ----
    def filter_systems(self, role: str, system_ids: List[str]) -> List[str]:
        """Lọc danh sách hệ thống theo quyền."""
        return [sid for sid in system_ids if self.can_access_system(role, sid)]

    def filter_navigation(self, role: str, nav_items: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Lọc navigation items theo quyền."""
        result = []
        for item in nav_items:
            system_id = item.get("system_id", "")
            if self.can_access_system(role, system_id):
                result.append(item)
        return result

    def summary(self) -> Dict[str, Any]:
        return {
            "roles": len(self.role_manager.get_all_roles()),
            "permissions_registered": self.permission_registry.count(),
            "privileged_systems": sorted(self.PRIVILEGED_SYSTEMS),
            "timestamp": datetime.now().isoformat(),
        }
