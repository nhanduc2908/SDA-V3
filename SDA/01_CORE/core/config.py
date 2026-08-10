"""Config - Quản lý cấu hình cho Core System.

Nạp cấu hình từ file/OS, validation và cung cấp truy cập cấu hình toàn cục.
"""

from __future__ import annotations

import json
import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional

import yaml

from core.constants import DEFAULT_CONFIG_PATH, DEFAULT_ENV, Environment
from core.exceptions import ConfigurationError

CORE_ENV_VAR = "SDA_ENV"
CORE_CONFIG_VAR = "SDA_CONFIG_PATH"


@dataclass
class AppConfig:
    """Cấu hình ứng dụng."""

    app_name: str = "SDA"
    version: str = "1.0.0"
    environment: Environment = DEFAULT_ENV
    host: str = "0.0.0.0"
    port: int = 8000
    debug: bool = False
    raw: Dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "AppConfig":
        """Tạo AppConfig từ dict."""
        env_str = data.get("environment") or os.getenv(CORE_ENV_VAR, "development")
        try:
            environment = Environment(env_str)
        except ValueError:
            environment = DEFAULT_ENV

        debug = bool(data.get("debug", False))
        if environment == Environment.DEVELOPMENT:
            debug = data.get("debug", True)

        return cls(
            app_name=data.get("app_name", "SDA"),
            version=data.get("version", "1.0.0"),
            environment=environment,
            host=data.get("host", "0.0.0.0"),
            port=int(data.get("port", 8000)),
            debug=debug,
            raw=data,
        )


class ConfigManager:
    """Quản lý cấu hình hệ thống."""

    def __init__(self) -> None:
        self._data: Dict[str, Any] = {}
        self._app_config: Optional[AppConfig] = None

    def load(self, path: Optional[str] = None) -> AppConfig:
        """Nạp cấu hình từ file YAML/JSON và biến môi trường."""
        config_path = path or os.getenv(CORE_CONFIG_VAR, DEFAULT_CONFIG_PATH)
        self._data = self._load_file(config_path)
        self._data.update(self._load_env_prefix("SDA_"))
        self._app_config = AppConfig.from_dict(self._data)
        self._validate()
        return self._app_config

    def _load_file(self, path: str) -> Dict[str, Any]:
        file_path = Path(path)
        if not file_path.exists():
            if os.getenv(CORE_CONFIG_VAR):
                raise ConfigurationError(f"Config file not found: {path}")
            return {}
        try:
            if file_path.suffix in (".yaml", ".yml"):
                return yaml.safe_load(file_path.read_text(encoding="utf-8")) or {}
            if file_path.suffix == ".json":
                return json.loads(file_path.read_text(encoding="utf-8"))
        except Exception as exc:
            raise ConfigurationError(f"Failed to parse config file {path}: {exc}") from exc
        raise ConfigurationError(f"Unsupported config format: {path}")

    def _load_env_prefix(self, prefix: str) -> Dict[str, Any]:
        """Nạp biến môi trường có prefix, chuyển SDA_X_Y thành x.y."""
        result: Dict[str, Any] = {}
        for key, value in os.environ.items():
            if key.startswith(prefix):
                nested_key = key[len(prefix):].lower().replace("__", ".")
                self._set_nested(result, nested_key.split("."), value)
        return result

    @staticmethod
    def _set_nested(target: Dict[str, Any], keys: List[str], value: Any) -> None:
        current = target
        for key in keys[:-1]:
            current = current.setdefault(key, {})
        current[keys[-1]] = value

    def _validate(self) -> None:
        """Validation cấu hình cơ bản."""
        if not isinstance(self._data, dict):
            raise ConfigurationError("Config must be a dictionary/mapping")
        if not self._app_config:
            return
        if not (0 <= self._app_config.port <= 65535):
            raise ConfigurationError(f"Invalid port: {self._app_config.port}")

    def get(self, key: str, default: Any = None) -> Any:
        """Lấy giá trị cấu hình theo key (hỗ trợ dot notation)."""
        current: Any = self._data
        for part in key.split("."):
            if isinstance(current, dict) and part in current:
                current = current[part]
            else:
                return default
        return current

    @property
    def app(self) -> AppConfig:
        if self._app_config is None:
            raise ConfigurationError("Config not loaded. Call load() first.")
        return self._app_config

    @property
    def data(self) -> Dict[str, Any]:
        return self._data

