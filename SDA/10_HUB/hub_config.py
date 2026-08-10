"""
HUB CONFIG - Cấu hình HUB Control Plane

Cấu hình tổng thể cho HUB, đọc từ file JSON nếu có, fallback về mặc định.
"""

from __future__ import annotations

import json
import logging
from dataclasses import dataclass, field, asdict
from typing import Dict, Any, List, Optional
from pathlib import Path

from .constants import (
    HUB_VERSION,
    HUB_NAME,
    DEFAULT_PORT,
    HEALTH_STATUSES,
    LIFECYCLE_ACTIONS,
)


@dataclass
class HubConfig:
    """Cấu hình tổng thể HUB."""

    # Identity
    name: str = HUB_NAME
    version: str = HUB_VERSION
    debug: bool = False
    environment: str = "development"

    # Server
    host: str = "0.0.0.0"
    port: int = DEFAULT_PORT

    # Discovery
    discovery_scan_interval: int = 30
    discovery_auto_register: bool = True

    # Health
    health_check_interval: int = 10
    health_timeout: int = 5
    health_statuses: List[str] = field(default_factory=lambda: list(HEALTH_STATUSES))

    # Lifecycle
    lifecycle_actions: List[str] = field(default_factory=lambda: list(LIFECYCLE_ACTIONS))

    # Event Bus
    event_queue_size: int = 10000
    event_ttl: int = 3600
    event_max_message_size: int = 10485760

    # Queue / Messaging
    queue_size: int = 10000
    max_retry: int = 3
    timeout: int = 30

    # Heartbeat
    heartbeat_interval: int = 60

    # Logging
    log_level: str = "INFO"
    logs_dir: str = "logs"

    # Files
    routes_file: str = "hub_routes.json"
    systems_file: str = "hub_systems.json"

    # RBAC
    rbac_enabled: bool = True
    default_role: str = "guest"

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "HubConfig":
        """Tạo HubConfig từ dict (bỏ qua key không biết)."""
        known = {f for f in cls.__dataclass_fields__}
        payload = {k: v for k, v in data.items() if k in known}
        return cls(**payload)


class HubConfigLoader:
    """Loader cấu hình HUB."""

    def __init__(self, root: Optional[Path] = None):
        self.logger = logging.getLogger(__name__)
        self.root = root or Path(".")

    def load(self, config_path: Optional[Path] = None) -> HubConfig:
        """Tải cấu hình HUB."""
        # 1) File cấu hình rõ ràng
        if config_path and config_path.exists():
            cfg = self._load_json(config_path)
            if cfg:
                return self._merge(cfg)

        # 2) File mặc định trong configs/
        default_path = self.root / "configs" / "hub_config.json"
        if default_path.exists():
            cfg = self._load_json(default_path)
            if cfg:
                return self._merge(cfg)

        # 3) configs/config.json hiện có
        legacy = self.root / "configs" / "config.json"
        if legacy.exists():
            cfg = self._load_json(legacy)
            if cfg:
                return self._merge(cfg)

        # 4) Fallback mặc định
        return HubConfig()

    def _load_json(self, path: Path) -> Optional[Dict[str, Any]]:
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            self.logger.warning(f"Không đọc được config {path}: {e}")
            return None

    def _merge(self, data: Dict[str, Any]) -> HubConfig:
        base = HubConfig()
        known = {f for f in HubConfig.__dataclass_fields__}
        payload = {k: v for k, v in data.items() if k in known}

        # Cho phép cấu hình lồng qua key "hub"
        hub_data = data.get("hub", {})
        if isinstance(hub_data, dict):
            payload.update({k: v for k, v in hub_data.items() if k in known})

        for field_name in known:
            if field_name not in payload:
                payload[field_name] = getattr(base, field_name)

        return HubConfig(**payload)
