"""Tests — Kiểm thử FastAPI application cho Web Application SDA."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

# Đảm bảo import được package `web`
ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from fastapi.testclient import TestClient

from web.app import create_app
from web.config import WebConfig

# Token demo hợp lệ (theo AuthMiddleware)
DEMO_TOKEN = "demo-token-admin"
# Session cookie hợp lệ (theo AuthMiddleware)
DEMO_SESSION = "sda-session-demo-token-admin"


@pytest.fixture
def client() -> TestClient:
    """Tạo test client (FastAPI TestClient)."""
    config = WebConfig(
        host="127.0.0.1",
        port=8080,
        api_url="http://localhost:8000",
        debug=True,
        secret_key="test-secret",
    )
    app = create_app(config)
    return TestClient(app)


def auth_headers() -> dict:
    """Header xác thực API với token demo."""
    return {"Authorization": f"Bearer {DEMO_TOKEN}"}


def auth_cookies() -> dict:
    """Cookie session hợp lệ cho trang web."""
    return {"sda_wui_session": DEMO_SESSION}


class TestHealth:
    """Kiểm thử endpoint health."""

    def test_health(self, client: TestClient) -> None:
        """GET /health trả về trạng thái OK."""
        resp = client.get("/health")
        assert resp.status_code == 200
        data = resp.json()
        assert data["status"] == "ok"
        assert data["app"] == "SDA Web"
        assert data["version"] == "1.0.0"


class TestRoot:
    """Kiểm thử endpoint root."""

    def test_root_redirects_to_login(self, client: TestClient) -> None:
        """GET / chuyển hướng đến /login."""
        resp = client.get("/", follow_redirects=False)
        assert resp.status_code in (302, 303, 307)
        assert "/login" in resp.headers.get("location", "")


class TestAuth:
    """Kiểm thử chức năng đăng nhập."""

    def test_login_page(self, client: TestClient) -> None:
        """GET /login trả về trang đăng nhập."""
        resp = client.get("/login")
        assert resp.status_code == 200
        assert "Đăng nhập" in resp.text

    def test_login_api_success(self, client: TestClient) -> None:
        """POST /api/v1/auth/login với tài khoản admin."""
        resp = client.post(
            "/api/v1/auth/login",
            json={"username": "admin", "password": "admin123"},
        )
        assert resp.status_code == 200
        data = resp.json()
        assert data["success"] is True
        assert data["demo_mode"] is True
        assert data["user"]["username"] == "admin"

    def test_login_api_wrong_password(self, client: TestClient) -> None:
        """POST /api/v1/auth/login với mật khẩu sai."""
        resp = client.post(
            "/api/v1/auth/login",
            json={"username": "admin", "password": "wrong"},
        )
        assert resp.status_code in (401, 400)


class TestDashboard:
    """Kiểm thử chức năng dashboard."""

    def test_dashboard_page_requires_auth(self, client: TestClient) -> None:
        """GET /dashboard chưa đăng nhập -> chuyển hướng /login."""
        resp = client.get("/dashboard", follow_redirects=False)
        assert resp.status_code in (302, 303, 307)
        assert "/login" in resp.headers.get("location", "")

    def test_dashboard_page_with_session(self, client: TestClient) -> None:
        """GET /dashboard với session hợp lệ -> 200."""
        resp = client.get("/dashboard", cookies=auth_cookies())
        assert resp.status_code == 200

    def test_dashboard_api(self, client: TestClient) -> None:
        """GET /api/v1/dashboard với token -> trả về dữ liệu."""
        resp = client.get("/api/v1/dashboard", headers=auth_headers())
        assert resp.status_code == 200
        data = resp.json()
        assert data["success"] is True
        assert data["data"]["total_systems"] == 44

    def test_dashboard_api_requires_auth(self, client: TestClient) -> None:
        """GET /api/v1/dashboard không có token -> 401."""
        resp = client.get("/api/v1/dashboard")
        assert resp.status_code == 401


class TestSystems:
    """Kiểm thử chức năng hệ thống."""

    def test_systems_api(self, client: TestClient) -> None:
        """GET /api/v1/systems với token -> trả về 44 hệ thống."""
        resp = client.get("/api/v1/systems", headers=auth_headers())
        assert resp.status_code == 200
        data = resp.json()
        assert data["success"] is True
        assert len(data["data"]) == 44

    def test_systems_page(self, client: TestClient) -> None:
        """GET /systems với session hợp lệ -> 200."""
        resp = client.get("/systems", cookies=auth_cookies())
        assert resp.status_code == 200


class TestUsers:
    """Kiểm thử chức năng người dùng."""

    def test_users_api(self, client: TestClient) -> None:
        """GET /api/v1/users với token -> trả về danh sách người dùng."""
        resp = client.get("/api/v1/users", headers=auth_headers())
        assert resp.status_code == 200
        data = resp.json()
        assert data["success"] is True
        assert len(data["data"]) >= 2


class TestLogs:
    """Kiểm thử chức năng logs."""

    def test_logs_api(self, client: TestClient) -> None:
        """GET /api/v1/logs với token -> trả về log."""
        resp = client.get("/api/v1/logs?limit=10", headers=auth_headers())
        assert resp.status_code == 200
        data = resp.json()
        assert data["success"] is True
        assert len(data["data"]) > 0


class TestReports:
    """Kiểm thử chức năng báo cáo."""

    def test_reports_page(self, client: TestClient) -> None:
        """GET /reports với session hợp lệ -> 200."""
        resp = client.get("/reports", cookies=auth_cookies())
        assert resp.status_code == 200

    def test_reports_generate_api(self, client: TestClient) -> None:
        """POST /api/v1/reports/generate với token -> tạo báo cáo."""
        resp = client.post(
            "/api/v1/reports/generate",
            json={"type": "summary"},
            headers=auth_headers(),
        )
        assert resp.status_code == 200
        data = resp.json()
        assert data["success"] is True
        assert data["data"]["total_systems"] == 44
