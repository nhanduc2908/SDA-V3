"""
HEALTH CONTRACT - Hợp đồng sức khỏe cho các hệ thống SDA

Định nghĩa chuẩn health check để HUB HealthChecker kiểm tra
trạng thái của từng hệ thống đồng nhất.
"""

from __future__ import annotations

from typing import Dict, Any, Optional, List
from dataclasses import dataclass, field, asdict


@dataclass
class HealthDependency:
    """Khai báo dependency trong health check."""
    name: str = ""
    endpoint: str = ""
    timeout: int = 5


@dataclass
class HealthContract:
    """Hợp đồng health của một hệ thống SDA."""
    system_id: str = ""
    endpoint: str = "/health"
    interval: int = 10
    timeout: int = 5
    dependencies: List[HealthDependency] = field(default_factory=list)
    checks: List[str] = field(default_factory=list)  # tên các check tùy chỉnh

    def add_dependency(self, name: str, endpoint: str = "", timeout: int = 5) -> None:
        self.dependencies.append(HealthDependency(
            name=name, endpoint=endpoint, timeout=timeout,
        ))

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "HealthContract":
        deps = [
            HealthDependency(**d) if isinstance(d, dict) else d
            for d in data.get("dependencies", [])
        ]
        return cls(
            system_id=data.get("system_id", ""),
            endpoint=data.get("endpoint", "/health"),
            interval=data.get("interval", 10),
            timeout=data.get("timeout", 5),
            dependencies=deps,
            checks=data.get("checks", []),
        )

    def summary(self) -> Dict[str, Any]:
        return {
            "system_id": self.system_id,
            "endpoint": self.endpoint,
            "interval": self.interval,
            "timeout": self.timeout,
            "dependencies": [d.name for d in self.dependencies],
            "checks": self.checks,
        }
