"""Config — Quản lý cấu hình cho Dashboard System SDA."""

from __future__ import annotations

import logging
import os
from dataclasses import dataclass, field
from typing import Any, Dict, Optional

from dashboard.constants import (
    DEFAULT_API_URL,
    DEFAULT_HOST,
    DEFAULT_LANGUAGE,
    DEFAULT_PORT,
    DEFAULT_REFRESH_INTERVAL_MS,
    DEFAULT_THEME,
    Language,
    ThemeMode,
)

logger = logging.getLogger("sda.dashboard.config")


@dataclass
class DashboardConfig:
    """Cấu hình ứng dụng dashboard."""

    host: str = DEFAULT_HOST
    port: int = DEFAULT_PORT
    api_url: str = DEFAULT_API_URL
    refresh_interval_ms: int = DEFAULT_REFRESH_INTERVAL_MS
    theme: ThemeMode = DEFAULT_THEME
    language: Language = DEFAULT_LANGUAGE
    debug: bool = False
    secret_key: str = "sda-dashboard-secret-key"
    session_ttl_seconds: int = 3600
    raw: Dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "DashboardConfig":
        """Tạo DashboardConfig từ dict."""
        try:
            theme = ThemeMode(data.get("theme", DEFAULT_THEME.value))
        except ValueError:
            theme = DEFAULT_THEME
        try:
            language = Language(data.get("language", DEFAULT_LANGUAGE.value))
        except ValueError:
            language = DEFAULT_LANGUAGE

        return cls(
            host=data.get("host", DEFAULT_HOST),
            port=int(data.get("port", DEFAULT_PORT)),
            api_url=data.get("api_url", DEFAULT_API_URL),
            refresh_interval_ms=int(data.get("refresh_interval_ms", DEFAULT_REFRESH_INTERVAL_MS)),
            theme=theme,
            language=language,
            debug=bool(data.get("debug", False)),
            secret_key=data.get("secret_key", "sda-dashboard-secret-key"),
            session_ttl_seconds=int(data.get("session_ttl_seconds", 3600)),
            raw=data,
        )

    def to_dict(self) -> Dict[str, Any]:
        """Chuyển DashboardConfig thành dict."""
        return {
            "host": self.host,
            "port": self.port,
            "api_url": self.api_url,
            "refresh_interval_ms": self.refresh_interval_ms,
            "theme": self.theme.value,
            "language": self.language.value,
            "debug": self.debug,
            "secret_key": self.secret_key,
            "session_ttl_seconds": self.session_ttl_seconds,
        }


class DashboardConfigManager:
    """Quản lý cấu hình dashboard — nạp từ biến môi trường SDA_DASHBOARD_*."""

    def __init__(self) -> None:
        self._config = DashboardConfig()

    def load(self) -> DashboardConfig:
        """Nạp cấu hình từ biến môi trường."""
        data: Dict[str, Any] = {}

        # Nạp từ biến môi trường SDA_DASHBOARD_*
        for key, value in os.environ.items():
            if key.startswith("SDA_DASHBOARD_"):
                nested_key = key[len("SDA_DASHBOARD_"):].lower()
                data[nested_key] = value

        self._config = DashboardConfig.from_dict(data)
        logger.info("Đã nạp cấu hình dashboard: %s:%s", self._config.host, self._config.port)
        return self._config

    @property
    def config(self) -> DashboardConfig:
        """Cấu hình hiện tại."""
        return self._config

    def update(self, **kwargs: Any) -> DashboardConfig:
        """Cập nhật cấu hình từ keyword arguments."""
        for key, value in kwargs.items():
            if hasattr(self._config, key):
                setattr(self._config, key, value)
        return self._config
