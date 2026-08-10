"""Tests — Kiểm thử cấu hình Dashboard System SDA."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

# Thêm thư mục gốc vào sys.path
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from dashboard.config import DashboardConfig, DashboardConfigManager
from dashboard.constants import (
    DEFAULT_API_URL,
    DEFAULT_HOST,
    DEFAULT_PORT,
    Language,
    ThemeMode,
)


class TestDashboardConfig:
    """Test DashboardConfig."""

    def test_default_config(self):
        """Test cấu hình mặc định."""
        config = DashboardConfig()
        assert config.host == DEFAULT_HOST
        assert config.port == DEFAULT_PORT
        assert config.api_url == DEFAULT_API_URL
        assert config.theme == ThemeMode.DARK
        assert config.language == Language.VIETNAMESE
        assert config.debug is False

    def test_from_dict(self):
        """Test tạo cấu hình từ dict."""
        data = {
            "host": "127.0.0.1",
            "port": 9090,
            "api_url": "http://api.example.com",
            "theme": "light",
            "language": "en",
            "debug": True,
        }
        config = DashboardConfig.from_dict(data)
        assert config.host == "127.0.0.1"
        assert config.port == 9090
        assert config.api_url == "http://api.example.com"
        assert config.theme == ThemeMode.LIGHT
        assert config.language == Language.ENGLISH
        assert config.debug is True

    def test_from_dict_invalid_theme(self):
        """Test theme không hợp lệ sẽ dùng mặc định."""
        data = {"theme": "invalid-theme"}
        config = DashboardConfig.from_dict(data)
        assert config.theme == ThemeMode.DARK

    def test_from_dict_invalid_language(self):
        """Test ngôn ngữ không hợp lệ sẽ dùng mặc định."""
        data = {"language": "invalid-lang"}
        config = DashboardConfig.from_dict(data)
        assert config.language == Language.VIETNAMESE

    def test_to_dict(self):
        """Test chuyển cấu hình thành dict."""
        config = DashboardConfig(host="127.0.0.1", port=9090)
        result = config.to_dict()
        assert result["host"] == "127.0.0.1"
        assert result["port"] == 9090
        assert result["theme"] == ThemeMode.DARK.value
        assert result["language"] == Language.VIETNAMESE.value

    def test_from_dict_with_invalid_port(self):
        """Test port không hợp lệ."""
        data = {"port": "not-a-number"}
        with pytest.raises(ValueError):
            DashboardConfig.from_dict(data)


class TestDashboardConfigManager:
    """Test DashboardConfigManager."""

    def test_load(self, monkeypatch):
        """Test nạp cấu hình."""
        monkeypatch.setenv("SDA_DASHBOARD_PORT", "9090")
        monkeypatch.setenv("SDA_DASHBOARD_DEBUG", "True")

        manager = DashboardConfigManager()
        config = manager.load()

        assert config.port == 9090
        assert config.debug is True

    def test_config_property(self):
        """Test property config."""
        manager = DashboardConfigManager()
        config = manager.load()
        assert manager.config is config

    def test_update(self):
        """Test cập nhật cấu hình."""
        manager = DashboardConfigManager()
        manager.load()
        manager.update(port=8082)
        assert manager.config.port == 8082
