"""
SYSTEM CONFIG - Cấu hình hệ thống cho HUB Control Plane

Cung cấp Config dataclass và helper để tải cấu hình từ dict/json.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field, asdict
from typing import Dict, Any, List, Optional
from pathlib import Path


@dataclass
class SystemConfig:
    """Cấu hình một hệ thống."""

    # Identity
    id: str = ""
    name: str = ""
    code: str = ""
    version: str = "1.0.0"
    type: str = "python"
    status: str = "active"          # active, inactive, maintenance
    owner: str = "SDA"              # Chủ sở hữu hệ thống

    # Grouping
    group: str = "core"
    category: str = "CORE"

    # Dependencies
    dependencies: List[str] = field(default_factory=list)

    # Subsystems
    subsystems: List[str] = field(default_factory=list)

    # APIs
    apis: List[str] = field(default_factory=list)

    # Events
    events: Dict[str, List[str]] = field(default_factory=lambda: {
        "publish": [],
        "subscribe": [],
    })

    # Permissions
    permissions: List[str] = field(default_factory=list)

    # Health
    health: Dict[str, Any] = field(default_factory=lambda: {
        "endpoint": "/health",
        "interval": 10,
        "timeout": 5,
    })

    # Lifecycle
    lifecycle: Dict[str, Any] = field(default_factory=lambda: {
        "entry": "system.py",
        "port": None,
        "start_command": "",
        "stop_command": "",
    })

    # Navigation
    navigation: Dict[str, Any] = field(default_factory=lambda: {
        "label": "",
        "icon": "📦",
        "route": "",
        "order": 999,
    })

    # Metadata
    enabled: bool = True
    path: str = ""
    description: str = ""

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "SystemConfig":
        """Tạo SystemConfig từ dict."""
        known = {f for f in cls.__dataclass_fields__}
        payload = {k: v for k, v in data.items() if k in known}
        return cls(**payload)

    @classmethod
    def from_contract(cls, contract) -> "SystemConfig":
        """Tạo SystemConfig từ SystemContract."""
        return cls(
            id=contract.id,
            name=contract.name,
            code=contract.id,
            version=contract.version,
            type=contract.runtime.type,
            group=contract.group,
            category=contract.category,
            dependencies=list(contract.runtime.dependencies),
            apis=[],
            events={
                "publish": list(contract.events.publish),
                "subscribe": list(contract.events.subscribe),
            },
            permissions=list(contract.security.permissions),
            health=asdict(contract.health),
            lifecycle={
                "entry": contract.runtime.entry,
                "port": contract.runtime.port,
            },
            navigation=asdict(contract.navigation),
            enabled=contract.enabled,
            path=contract.path,
            description=contract.description,
        )


class SystemConfigLoader:
    """Loader cấu hình hệ thống từ thư mục hoặc file."""

    def load_file(self, path: Path) -> Optional[SystemConfig]:
        """Tải cấu hình từ file JSON."""
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
            return SystemConfig.from_dict(data)
        except Exception:
            return None

    def load_dir(self, system_dir: Path) -> Optional[SystemConfig]:
        """Tải cấu hình từ manifest.json trong thư mục hệ thống."""
        manifest = system_dir / "manifest.json"
        if manifest.exists():
            return self.load_file(manifest)
        config = system_dir / "system.json"
        if config.exists():
            return self.load_file(config)
        return None

    def load_all(self, root: Path) -> Dict[str, SystemConfig]:
        """Quét toàn bộ thư mục con tìm cấu hình."""
        result = {}
        if not root.exists():
            return result
        for child in root.iterdir():
            if child.is_dir():
                cfg = self.load_dir(child)
                if cfg and cfg.id:
                    result[cfg.id] = cfg
        return result
