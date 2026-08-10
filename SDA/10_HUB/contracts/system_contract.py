"""
SYSTEM CONTRACT - Model hợp đồng hệ thống cho SDA HMPC Architecture

Mỗi hệ thống trong 43 hệ thống phải tuân thủ contract này để HUB
Control Plane có thể phát hiện, đăng ký, phân quyền và sinh navigation.
"""

from __future__ import annotations

from typing import Dict, Any, Optional, List
from dataclasses import dataclass, field, asdict


@dataclass
class RuntimeContract:
    """Khối runtime của một hệ thống."""
    type: str = "python"
    entry: str = "system.py"
    port: Optional[int] = None
    dependencies: List[str] = field(default_factory=list)


@dataclass
class NavigationContract:
    """Khối navigation của một hệ thống."""
    label: str = ""
    icon: str = "📦"
    route: str = ""
    parent: str = ""
    order: int = 999


@dataclass
class SecurityContract:
    """Khối security (quyền) của một hệ thống."""
    permissions: List[str] = field(default_factory=list)
    roles: List[str] = field(default_factory=list)


@dataclass
class HealthContract:
    """Khối health check của một hệ thống."""
    endpoint: str = "/health"
    interval: int = 10
    timeout: int = 5


@dataclass
class EventContract:
    """Khối event publish/subscribe của một hệ thống."""
    publish: List[str] = field(default_factory=list)
    subscribe: List[str] = field(default_factory=list)


@dataclass
class SystemContract:
    """Hợp đồng đầy đủ của một hệ thống SDA."""
    id: str
    name: str
    version: str = "1.0.0"
    type: str = "python"
    status: str = "active"
    owner: str = "SDA"
    category: str = ""
    description: str = ""
    path: str = ""
    group: str = ""
    icon: str = "📦"
    port: Optional[int] = None
    enabled: bool = True
    subsystems: List[str] = field(default_factory=list)
    apis: List[str] = field(default_factory=list)
    runtime: RuntimeContract = field(default_factory=RuntimeContract)
    navigation: NavigationContract = field(default_factory=NavigationContract)
    security: SecurityContract = field(default_factory=SecurityContract)
    health: HealthContract = field(default_factory=HealthContract)
    events: EventContract = field(default_factory=EventContract)
    lifecycle: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        """Chuyển contract thành dict (JSON-serializable)."""
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "SystemContract":
        """Tạo contract từ dict (manifest)."""
        runtime = data.get("runtime", {})
        navigation = data.get("navigation", {})
        security = data.get("security", {})
        health = data.get("health", {})
        events = data.get("events", {})
        lifecycle = data.get("lifecycle", {})

        # Cho phép category nằm ở cả cấp trên và trong manifest
        category = data.get("category", data.get("group", ""))
        group = data.get("group", category)
        icon = data.get("icon", navigation.get("icon", "📦"))
        port = data.get("port", runtime.get("port"))
        type_ = data.get("type", runtime.get("type", "python"))

        return cls(
            id=data.get("id", data.get("code", "")),
            name=data.get("name", ""),
            version=data.get("version", "1.0.0"),
            type=type_,
            status=data.get("status", "active"),
            owner=data.get("owner", "SDA"),
            category=category,
            description=data.get("description", data.get("desc", "")),
            path=data.get("path", ""),
            group=group,
            icon=icon,
            port=port,
            enabled=data.get("enabled", True),
            subsystems=list(data.get("subsystems", [])),
            apis=list(data.get("apis", [])),
            runtime=RuntimeContract(
                type=type_,
                entry=runtime.get("entry", "system.py"),
                port=port,
                dependencies=runtime.get("dependencies", data.get("dependencies", [])),
            ),
            navigation=NavigationContract(
                label=navigation.get("label", data.get("name", "")),
                icon=navigation.get("icon", icon),
                route=navigation.get("route", f"/{data.get('id', data.get('code', '')).lower()}"),
                parent=navigation.get("parent", ""),
                order=navigation.get("order", 999),
            ),
            security=SecurityContract(
                permissions=security.get("permissions", data.get("permissions", [])),
                roles=security.get("roles", data.get("roles", [])),
            ),
            health=HealthContract(
                endpoint=health.get("endpoint", "/health"),
                interval=health.get("interval", 10),
                timeout=health.get("timeout", 5),
            ),
            events=EventContract(
                publish=events.get("publish", data.get("publish", [])),
                subscribe=events.get("subscribe", data.get("subscribe", [])),
            ),
            lifecycle=lifecycle,
        )
