"""
DEPENDENCY CONTRACT - Hợp đồng dependency cho các hệ thống SDA

Định nghĩa chuẩn dependencies để HUB DependencyGraph/Resolver
xác định thứ tự khởi động, phát hiện vòng lặp, và phân tích impact.
"""

from __future__ import annotations

from typing import Dict, Any, Optional, List
from dataclasses import dataclass, field, asdict


@dataclass
class Dependency:
    """Một dependency của hệ thống."""
    id: str = ""                 # system id phụ thuộc
    type: str = "hard"           # hard/soft
    version: str = ""
    optional: bool = False


@dataclass
class DependencyContract:
    """Hợp đồng dependency của một hệ thống SDA."""
    system_id: str = ""
    dependencies: List[Dependency] = field(default_factory=list)
    # Foundation systems phải khai báo dependency rỗng
    is_foundation: bool = False

    def add_dependency(self, id: str, type: str = "hard",
                       optional: bool = False) -> None:
        self.dependencies.append(Dependency(
            id=id, type=type, optional=optional,
        ))

    def get_dependency_ids(self) -> List[str]:
        return [d.id for d in self.dependencies]

    def get_hard_dependencies(self) -> List[str]:
        return [d.id for d in self.dependencies if d.type == "hard"]

    def has_cycle(self, other_deps: Dict[str, List[str]]) -> bool:
        """Kiểm tra nếu hệ thống này tạo vòng lặp với graph."""
        my_deps = set(self.get_dependency_ids())
        for system, deps in other_deps.items():
            if self.system_id in deps and system in my_deps:
                return True
        return False

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "DependencyContract":
        deps = [
            Dependency(**d) if isinstance(d, dict) else d
            for d in data.get("dependencies", [])
        ]
        return cls(
            system_id=data.get("system_id", ""),
            dependencies=deps,
            is_foundation=data.get("is_foundation", False),
        )

    def summary(self) -> Dict[str, Any]:
        return {
            "system_id": self.system_id,
            "dependencies": self.get_dependency_ids(),
            "hard_dependencies": self.get_hard_dependencies(),
            "is_foundation": self.is_foundation,
        }
