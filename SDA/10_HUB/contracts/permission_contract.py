"""
PERMISSION CONTRACT - Hợp đồng quyền cho các hệ thống SDA

Định nghĩa chuẩn permissions mà một hệ thống khai báo, để RBAC
của HUB có thể kiểm soát truy cập đồng nhất.
Permissions format: {PREFIX}.{ACTION} (vd: DOC.VIEW, DOC.CREATE)
"""

from __future__ import annotations

from typing import Dict, Any, Optional, List
from dataclasses import dataclass, field, asdict

# Các action chuẩn
STANDARD_ACTIONS = ["VIEW", "CREATE", "UPDATE", "DELETE", "EXECUTE", "APPROVE", "EXPORT"]


@dataclass
class PermissionContract:
    """Hợp đồng quyền của một hệ thống SDA."""
    system_id: str = ""
    prefix: str = ""                                 # vd: DOC, SEC, DATA
    actions: List[str] = field(default_factory=list)  # vd: ["VIEW", "CREATE"]
    roles: List[str] = field(default_factory=list)    # roles được phép mặc định
    description: str = ""

    def generate_permissions(self) -> List[str]:
        """Sinh danh sách permission đầy đủ từ prefix + actions."""
        prefix = self.prefix or self.system_id.upper()
        return [f"{prefix}.{action}" for action in self.actions]

    def has(self, permission: str) -> bool:
        return permission in self.generate_permissions()

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "PermissionContract":
        return cls(
            system_id=data.get("system_id", ""),
            prefix=data.get("prefix", ""),
            actions=data.get("actions", []),
            roles=data.get("roles", []),
            description=data.get("description", ""),
        )

    def summary(self) -> Dict[str, Any]:
        return {
            "system_id": self.system_id,
            "prefix": self.prefix,
            "permissions": self.generate_permissions(),
            "roles": self.roles,
        }
