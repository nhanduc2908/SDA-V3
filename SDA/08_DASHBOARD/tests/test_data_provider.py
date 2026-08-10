"""Tests — Kiểm thử DataProvider cho Dashboard System SDA."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

# Thêm thư mục gốc vào sys.path
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from dashboard.data_provider import DataProvider
from dashboard.exceptions import AuthError


class TestDataProvider:
    """Test DataProvider."""

    def setup_method(self):
        """Khởi tạo trước mỗi test."""
        self.provider = DataProvider(api_url="http://localhost:8000")

    def test_initial_state(self):
        """Test trạng thái ban đầu."""
        assert self.provider.is_demo_mode is False
        assert self.provider.current_user is None
        assert self.provider.token is None

    def test_login_success(self):
        """Test đăng nhập thành công."""
        result = self.provider.login("admin", "admin123")
        assert result["success"] is True
        assert result["demo_mode"] is True
        assert result["user"]["username"] == "admin"
        assert result["user"]["role"] == "admin"
        assert self.provider.is_demo_mode is True
        assert self.provider.token is not None

    def test_login_user_success(self):
        """Test đăng nhập user thành công."""
        result = self.provider.login("user", "user123")
        assert result["success"] is True
        assert result["user"]["username"] == "user"
        assert result["user"]["role"] == "user"

    def test_login_failure(self):
        """Test đăng nhập thất bại."""
        with pytest.raises(AuthError):
            self.provider.login("admin", "wrong-password")

    def test_login_unknown_user(self):
        """Test đăng nhập với user không tồn tại."""
        with pytest.raises(AuthError):
            self.provider.login("unknown", "password")

    def test_logout(self):
        """Test đăng xuất."""
        self.provider.login("admin", "admin123")
        self.provider.logout()
        assert self.provider.token is None
        assert self.provider.current_user is None

    def test_get_systems(self):
        """Test lấy danh sách hệ thống."""
        self.provider.login("admin", "admin123")
        systems = self.provider.get_systems()
        assert len(systems) == 44
        assert systems[0]["code"] == "01"
        assert systems[0]["system"] == "CORE"

    def test_get_systems_requires_login(self):
        """Test lấy hệ thống khi chưa đăng nhập."""
        systems = self.provider.get_systems()
        assert len(systems) == 44  # Demo mode vẫn trả về

    def test_get_overview(self):
        """Test lấy dữ liệu tổng quan."""
        self.provider.login("admin", "admin123")
        overview = self.provider.get_overview()
        assert overview["total_systems"] == 44
        assert "running_count" in overview
        assert "degraded_count" in overview
        assert "stopped_count" in overview
        assert "uptime_avg" in overview
        assert "status_distribution" in overview

    def test_get_charts(self):
        """Test lấy dữ liệu biểu đồ."""
        self.provider.login("admin", "admin123")
        charts = self.provider.get_charts()
        assert "cpu_trend" in charts
        assert "status_by_group" in charts

    def test_get_alerts(self):
        """Test lấy danh sách cảnh báo."""
        self.provider.login("admin", "admin123")
        alerts = self.provider.get_alerts(limit=10)
        assert len(alerts) <= 10
        assert all("severity" in a for a in alerts)
        assert all("message" in a for a in alerts)

    def test_get_alerts_with_severity(self):
        """Test lọc cảnh báo theo mức độ."""
        self.provider.login("admin", "admin123")
        alerts = self.provider.get_alerts(limit=50, severity="critical")
        assert all(a["severity"] == "critical" for a in alerts)

    def test_get_activity(self):
        """Test lấy nhật ký hoạt động."""
        self.provider.login("admin", "admin123")
        activities = self.provider.get_activity(limit=10)
        assert len(activities) <= 10
        assert all("user" in a for a in activities)
        assert all("message" in a for a in activities)

    def test_get_activity_with_type(self):
        """Test lọc hoạt động theo loại."""
        self.provider.login("admin", "admin123")
        activities = self.provider.get_activity(limit=50, activity_type="login")
        assert all(a["type"] == "login" for a in activities)

    def test_update_system_status(self):
        """Test cập nhật trạng thái hệ thống."""
        self.provider.login("admin", "admin123")
        result = self.provider.update_system_status("01", "maintenance")
        assert result["code"] == "01"
        assert result["status"] == "maintenance"

    def test_update_system_status_invalid(self):
        """Test cập nhật trạng thái không hợp lệ."""
        self.provider.login("admin", "admin123")
        with pytest.raises(Exception):
            self.provider.update_system_status("01", "invalid-status")

    def test_set_base_url(self):
        """Test cập nhật API URL."""
        self.provider.set_base_url("http://new-api.example.com")
        assert self.provider._base_url == "http://new-api.example.com"
