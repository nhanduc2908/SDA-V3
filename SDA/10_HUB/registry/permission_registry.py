"""
PERMISSION REGISTRY - Danh bạ quyền cho HUB Control Plane

Quản lý toàn bộ permissions được khai báo bởi các hệ thống.
Dùng làm nguồn dữ liệu cho RBAC authorization.
"""

from __future__ import annotations

import logging
from typing import Dict, Any, List, Set, Optional
from datetime import datetime

from ..contracts.system_contract import SystemContract


class PermissionRegistry:
    """Registry quản lý permissions."""

    ROLES = [
        "super_admin", "system_admin", "security_admin", "dba",
        "operations_manager", "team_leader", "analyst", "operator",
        "user", "guest",
    ]

    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._permissions: Dict[str, Dict[str, Any]] = {}  # perm -> {system, category}
        self._role_permissions: Dict[str, Set[str]] = {}   # role -> set permissions

    def register_from_contract(self, contract: SystemContract) -> bool:
        """Đăng ký permissions từ contract."""
        if not contract or not contract.id:
            return False
        for perm in contract.security.permissions:
            self._permissions[perm] = {
                "system_id": contract.id,
                "category": contract.group,
                "registered_at": datetime.now().isoformat(),
            }
        return True

    def unregister_system(self, system_id: str):
        """Gỡ permissions của một hệ thống."""
        to_remove = [p for p, info in self._permissions.items() if info["system_id"] == system_id]
        for p in to_remove:
            del self._permissions[p]

    def get_all(self) -> List[str]:
        return list(self._permissions.keys())

    def get_by_system(self, system_id: str) -> List[str]:
        return [p for p, info in self._permissions.items() if info["system_id"] == system_id]

    def get_by_category(self, category: str) -> List[str]:
        return [p for p, info in self._permissions.items() if info["category"] == category]

    def has(self, permission: str) -> bool:
        return permission in self._permissions

    def assign_role(self, role: str, permissions: List[str]):
        self._role_permissions.setdefault(role, set()).update(permissions)

    def get_role_permissions(self, role: str) -> Set[str]:
        return self._role_permissions.get(role, set())

    def get_roles(self) -> List[str]:
        return list(self._role_permissions.keys())

    def define_default_roles(self):
        """Định nghĩa quyền mặc định cho 10 roles."""
        all_perms = set(self._permissions.keys())
        self._role_permissions = {
            "super_admin": set(all_perms),
            "system_admin": set(all_perms),
            "security_admin": {p for p in all_perms if p.startswith(("SEC.", "AUD.", "LOG.", "UI."))} | set(all_perms),
            "dba": {p for p in all_perms if p.startswith(("DATA.", "CORE.", "DB."))} | set(all_perms),
            "operations_manager": {p for p in all_perms if p.endswith(".VIEW")},
            "team_leader": {p for p in all_perms if p.endswith(".VIEW")},
            "analyst": {p for p in all_perms if p.endswith(".VIEW")},
            "operator": {p for p in all_perms if p.endswith(".VIEW")},
            "user": {p for p in all_perms if p.endswith(".VIEW")},
            "guest": {p for p in all_perms if p.endswith(".VIEW") and p.startswith("UI.")},
        }

    def count(self) -> int:
        return len(self._permissions)

    def summary(self) -> Dict[str, Any]:
        return {
            "total_permissions": self.count(),
            "roles": list(self._role_permissions.keys()),
            "timestamp": datetime.now().isoformat(),
        }
