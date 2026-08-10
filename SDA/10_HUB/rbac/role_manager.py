"""
ROLE MANAGER - Quản lý role và quyền trong RBAC

USER → ROLE → PERMISSION → SYSTEM → RESOURCE → ACTION
"""

from __future__ import annotations

import logging
from typing import Dict, Any, List, Set, Optional
from datetime import datetime


class RoleManager:
    """Quản lý roles và ánh xạ role → permissions."""

    # 10 roles chuẩn của SDA
    ROLE_LEVELS = {
        "super_admin": 10,
        "system_admin": 9,
        "security_admin": 8,
        "dba": 7,
        "operations_manager": 6,
        "team_leader": 5,
        "analyst": 4,
        "operator": 3,
        "user": 2,
        "guest": 1,
    }

    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._roles: Dict[str, Dict[str, Any]] = {}
        self._user_roles: Dict[str, str] = {}

    def define_role(self, role: str, permissions: List[str], level: Optional[int] = None) -> bool:
        """Định nghĩa một role với bộ permissions."""
        if level is None:
            level = self.ROLE_LEVELS.get(role, 1)
        self._roles[role] = {
            "role": role,
            "level": level,
            "permissions": set(permissions),
            "updated_at": datetime.now().isoformat(),
        }
        return True

    def get_role(self, role: str) -> Optional[Dict[str, Any]]:
        return self._roles.get(role)

    def get_permissions(self, role: str) -> Set[str]:
        role_info = self._roles.get(role)
        return set(role_info["permissions"]) if role_info else set()

    def has_permission(self, role: str, permission: str) -> bool:
        """Kiểm tra role có quyền hay không (hỗ trợ wildcard X.*)."""
        perms = self.get_permissions(role)
        if permission in perms:
            return True
        # Wildcard match: ADMIN.* -> ADMIN.CREATE
        prefix = permission.split(".")[0]
        if f"{prefix}.*" in perms:
            return True
        return False

    def assign_user(self, username: str, role: str) -> bool:
        if role not in self._roles:
            return False
        self._user_roles[username] = role
        return True

    def get_user_role(self, username: str) -> Optional[str]:
        return self._user_roles.get(username)

    def get_role_level(self, role: str) -> int:
        return self.ROLE_LEVELS.get(role, 1)

    def get_all_roles(self) -> List[str]:
        return list(self._roles.keys())

    def get_roles_with_level(self) -> List[Dict[str, Any]]:
        return [
            {"role": r, "level": info["level"], "permissions_count": len(info["permissions"])}
            for r, info in self._roles.items()
        ]

    def summary(self) -> Dict[str, Any]:
        return {
            "total_roles": len(self._roles),
            "roles": self.get_roles_with_level(),
            "total_assigned_users": len(self._user_roles),
            "timestamp": datetime.now().isoformat(),
        }
