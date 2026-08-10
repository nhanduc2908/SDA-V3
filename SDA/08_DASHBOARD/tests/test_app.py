"""Tests — Kiểm thử FastAPI application cho Dashboard System SDA."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

# Thêm thư mục gốc vào sys.path
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from dashboard.app import create_app
from dashboard.config import DashboardConfig


@pytest.fixture
def client():
    """Tạo TestClient."""
    config = DashboardConfig(debug=True)
    app = create_app(config)
    return TestClient(app)


class TestApp:
    """Test FastAPI application."""

    def test_health(self, client):
        """Test health check."""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"
        assert data["app"] == "SDA Dashboard"

    def test_root_redirect(self, client):
        """Test root redirect về login."""
        response = client.get("/", follow_redirects=False)
        assert response.status_code in (302, 303, 307)
        assert "/login" in response.headers["location"]

    def test_login_page(self, client):
        """Test trang đăng nhập."""
        response = client.get("/login")
        assert response.status_code == 200
        assert "Đăng nhập" in response.text

    def test_login_api_success(self, client):
        """Test API đăng nhập thành công."""
        response = client.post(
            "/api/v1/auth/login",
            json={"username": "admin", "password": "admin123"},
        )
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert data["user"]["username"] == "admin"
        assert "sda_dashboard_session" in response.cookies

    def test_login_api_failure(self, client):
        """Test API đăng nhập thất bại."""
        response = client.post(
            "/api/v1/auth/login",
            json={"username": "admin", "password": "wrong"},
        )
        assert response.status_code == 401
        data = response.json()
        assert data["success"] is False

    def test_login_api_missing_fields(self, client):
        """Test API đăng nhập thiếu trường."""
        response = client.post(
            "/api/v1/auth/login",
            json={"username": "admin"},
        )
        assert response.status_code == 400

    def test_dashboard_requires_auth(self, client):
        """Test trang dashboard cần xác thực."""
        response = client.get("/dashboard", follow_redirects=False)
        assert response.status_code in (302, 303, 307)
        assert "/login" in response.headers["location"]

    def test_dashboard_after_login(self, client):
        """Test trang dashboard sau khi đăng nhập."""
        # Đăng nhập
        login_response = client.post(
            "/api/v1/auth/login",
            json={"username": "admin", "password": "admin123"},
        )
        assert login_response.status_code == 200

        # Truy cập dashboard
        response = client.get("/dashboard")
        assert response.status_code == 200
        assert "Tổng quan" in response.text

    def test_systems_page_after_login(self, client):
        """Test trang hệ thống sau khi đăng nhập."""
        client.post(
            "/api/v1/auth/login",
            json={"username": "admin", "password": "admin123"},
        )
        response = client.get("/systems")
        assert response.status_code == 200
        assert "Hệ thống" in response.text

    def test_alerts_page_after_login(self, client):
        """Test trang cảnh báo sau khi đăng nhập."""
        client.post(
            "/api/v1/auth/login",
            json={"username": "admin", "password": "admin123"},
        )
        response = client.get("/alerts")
        assert response.status_code == 200
        assert "Cảnh báo" in response.text

    def test_activity_page_after_login(self, client):
        """Test trang hoạt động sau khi đăng nhập."""
        client.post(
            "/api/v1/auth/login",
            json={"username": "admin", "password": "admin123"},
        )
        response = client.get("/activity")
        assert response.status_code == 200
        assert "Hoạt động" in response.text

    def test_api_overview_requires_token(self, client):
        """Test API overview cần token."""
        response = client.get("/api/v1/overview")
        assert response.status_code == 401

    def test_api_overview_with_token(self, client):
        """Test API overview với token."""
        login_response = client.post(
            "/api/v1/auth/login",
            json={"username": "admin", "password": "admin123"},
        )
        token = login_response.json()["access_token"]

        response = client.get(
            "/api/v1/overview",
            headers={"Authorization": f"Bearer {token}"},
        )
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert data["data"]["total_systems"] == 44

    def test_api_systems_with_token(self, client):
        """Test API systems với token."""
        login_response = client.post(
            "/api/v1/auth/login",
            json={"username": "admin", "password": "admin123"},
        )
        token = login_response.json()["access_token"]

        response = client.get(
            "/api/v1/systems",
            headers={"Authorization": f"Bearer {token}"},
        )
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert len(data["data"]) == 44

    def test_api_alerts_with_token(self, client):
        """Test API alerts với token."""
        login_response = client.post(
            "/api/v1/auth/login",
            json={"username": "admin", "password": "admin123"},
        )
        token = login_response.json()["access_token"]

        response = client.get(
            "/api/v1/alerts?limit=5",
            headers={"Authorization": f"Bearer {token}"},
        )
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert len(data["data"]) <= 5

    def test_api_activity_with_token(self, client):
        """Test API activity với token."""
        login_response = client.post(
            "/api/v1/auth/login",
            json={"username": "admin", "password": "admin123"},
        )
        token = login_response.json()["access_token"]

        response = client.get(
            "/api/v1/activity?limit=5",
            headers={"Authorization": f"Bearer {token}"},
        )
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert len(data["data"]) <= 5

    def test_api_charts_with_token(self, client):
        """Test API charts với token."""
        login_response = client.post(
            "/api/v1/auth/login",
            json={"username": "admin", "password": "admin123"},
        )
        token = login_response.json()["access_token"]

        response = client.get(
            "/api/v1/charts",
            headers={"Authorization": f"Bearer {token}"},
        )
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "cpu_trend" in data["data"]

    def test_logout(self, client):
        """Test đăng xuất."""
        client.post(
            "/api/v1/auth/login",
            json={"username": "admin", "password": "admin123"},
        )
        response = client.post("/api/v1/auth/logout")
        assert response.status_code == 200
        assert response.json()["success"] is True

    def test_static_files(self, client):
        """Test static files."""
        response = client.get("/static/styles.css")
        assert response.status_code == 200
        assert "text/css" in response.headers["content-type"]

        response = client.get("/static/app.js")
        assert response.status_code == 200
        assert "javascript" in response.headers["content-type"]
