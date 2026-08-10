"""Tests — Kiểm thử ApiClient cho Web Application SDA."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

# Đảm bảo import được package `web`
ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from web.api_client import ApiClient
from web.constants import DEMO_USERS, SYSTEMS, SystemStatus, UserRole
from web.exceptions import ApiError, AuthError


@pytest.fixture
def client() -> ApiClient:
    """Tạo ApiClient ở chế độ demo."""
    return ApiClient(api_url="http://localhost:8000")


class TestLogin:
    """Kiểm thử chức năng đăng nhập."""

    def test_login_success_admin(self, client: ApiClient) -> None:
        """Đăng nhập admin thành công."""
        result = client.login("admin", "admin123")
        assert result["success"] is True
        assert result["demo_mode"] is True
        assert result["user"]["username"] == "admin"
        assert result["user"]["role"] == UserRole.ADMIN
        assert client.is_demo_mode is True
        assert client.token is not None

    def test_login_success_user(self, client: ApiClient) -> None:
        """Đăng nhập user thành công."""
        result = client.login("user", "user123")
        assert result["success"] is True
        assert result["user"]["username"] == "user"
        assert result["user"]["role"] == UserRole.USER

    def test_login_wrong_password(self, client: ApiClient) -> None:
        """Đăng nhập sai mật khẩu."""
        with pytest.raises(AuthError):
            client.login("admin", "wrong")

    def test_login_unknown_user(self, client: ApiClient) -> None:
        """Đăng nhập user không tồn tại."""
        with pytest.raises(AuthError):
            client.login("ghost", "password")

    def test_logout(self, client: ApiClient) -> None:
        """Đăng xuất xóa token."""
        client.login("admin", "admin123")
        assert client.token is not None
        client.logout()
        assert client.token is None
        assert client.current_user is None


class TestSystems:
    """Kiểm thử chức năng hệ thống."""

    def test_get_systems_count(self, client: ApiClient) -> None:
        """Lấy đủ 44 hệ thống."""
        client.login("admin", "admin123")
        systems = client.get_systems()
        assert len(systems) == len(SYSTEMS) == 44

    def test_get_systems_structure(self, client: ApiClient) -> None:
        """Kiểm tra cấu trúc dữ liệu hệ thống."""
        client.login("admin", "admin123")
        systems = client.get_systems()
        first = systems[0]
        assert "code" in first
        assert "system" in first
        assert "name" in first
        assert "group" in first
        assert "status" in first
        assert "uptime" in first
        assert "cpu" in first
        assert "memory" in first

    def test_get_systems_status_valid(self, client: ApiClient) -> None:
        """Trạng thái hệ thống phải hợp lệ."""
        client.login("admin", "admin123")
        systems = client.get_systems()
        valid_statuses = {s.value for s in SystemStatus}
        for system in systems:
            assert system["status"] in valid_statuses

    def test_update_system_status(self, client: ApiClient) -> None:
        """Cập nhật trạng thái hệ thống."""
        client.login("admin", "admin123")
        result = client.update_system_status("01", SystemStatus.MAINTENANCE.value)
        assert result["code"] == "01"
        assert result["status"] == SystemStatus.MAINTENANCE.value

    def test_update_system_status_invalid(self, client: ApiClient) -> None:
        """Cập nhật trạng thái không hợp lệ."""
        client.login("admin", "admin123")
        with pytest.raises(ApiError):
            client.update_system_status("01", "invalid-status")


class TestDashboard:
    """Kiểm thử chức năng dashboard."""

    def test_get_dashboard_data(self, client: ApiClient) -> None:
        """Lấy dữ liệu dashboard."""
        client.login("admin", "admin123")
        data = client.get_dashboard_data()
        assert data["total_systems"] == 44
        assert "running_count" in data
        assert "degraded_count" in data
        assert "stopped_count" in data
        assert "uptime_avg" in data
        assert "cpu_avg" in data
        assert "memory_avg" in data
        assert "status_distribution" in data
        assert "cpu_by_group" in data
        assert "recent_activity" in data

    def test_dashboard_kpis_sum(self, client: ApiClient) -> None:
        """Tổng KPI không vượt quá tổng hệ thống (có thể có trạng thái unknown)."""
        client.login("admin", "admin123")
        data = client.get_dashboard_data()
        total = (
            data["running_count"]
            + data["degraded_count"]
            + data["stopped_count"]
            + data["maintenance_count"]
        )
        assert total <= data["total_systems"]
        # Trạng thái còn lại (unknown) phải khớp
        remaining = data["total_systems"] - total
        assert remaining >= 0
        # Phân phối trạng thái chỉ liệt kê 4 trạng thái chính, không vượt quá tổng
        dist_sum = sum(item["value"] for item in data["status_distribution"])
        assert dist_sum <= data["total_systems"]
        # Tổng phân phối phải bằng tổng KPI (không tính unknown)
        assert dist_sum == total


class TestUsers:
    """Kiểm thử chức năng người dùng."""

    def test_get_users(self, client: ApiClient) -> None:
        """Lấy danh sách người dùng."""
        client.login("admin", "admin123")
        users = client.get_users()
        assert len(users) >= 2
        usernames = [u["username"] for u in users]
        assert "admin" in usernames
        assert "user" in usernames

    def test_create_user(self, client: ApiClient) -> None:
        """Tạo người dùng mới."""
        client.login("admin", "admin123")
        new_user = client.create_user(
            {
                "username": "newuser",
                "full_name": "Người dùng mới",
                "email": "new@sda.local",
                "role": UserRole.USER.value,
                "is_active": True,
            }
        )
        assert new_user["username"] == "newuser"
        assert new_user["id"] is not None

    def test_update_user(self, client: ApiClient) -> None:
        """Cập nhật người dùng."""
        client.login("admin", "admin123")
        result = client.update_user(1, {"full_name": "Tên mới"})
        assert result["id"] == 1
        assert result["full_name"] == "Tên mới"

    def test_delete_user(self, client: ApiClient) -> None:
        """Xóa người dùng."""
        client.login("admin", "admin123")
        assert client.delete_user(1) is True


class TestLogs:
    """Kiểm thử chức năng logs."""

    def test_get_logs(self, client: ApiClient) -> None:
        """Lấy log hệ thống."""
        client.login("admin", "admin123")
        logs = client.get_logs(limit=10)
        assert len(logs) <= 10
        assert len(logs) > 0
        assert "timestamp" in logs[0]
        assert "level" in logs[0]
        assert "message" in logs[0]

    def test_get_logs_filter_level(self, client: ApiClient) -> None:
        """Lọc log theo mức độ."""
        client.login("admin", "admin123")
        logs = client.get_logs(limit=50, level="ERROR")
        for log in logs:
            assert log["level"] == "ERROR"


class TestReports:
    """Kiểm thử chức năng báo cáo."""

    def test_generate_report(self, client: ApiClient) -> None:
        """Tạo báo cáo."""
        client.login("admin", "admin123")
        report = client.generate_report("summary")
        assert "id" in report
        assert report["type"] == "summary"
        assert report["total_systems"] == 44
        assert "data_rows" in report
