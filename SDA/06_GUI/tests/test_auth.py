"""Tests cho xác thực và phân quyền (Tkinter 06_GUI).

Không cần GUI hoạt động — chỉ test logic thuần của AuthHandler và
RolePermissions. Các test này chạy độc lập với pytest.
"""

from __future__ import annotations

import sys
from pathlib import Path

# Bảo đảm import được package `login` của 06_GUI.
_GUI_DIR = Path(__file__).resolve().parents[1]
if str(_GUI_DIR) not in sys.path:
    sys.path.insert(0, str(_GUI_DIR))

from login.auth_handler import AuthHandler  # noqa: E402
from login.role_permissions import RolePermissions  # noqa: E402


def test_authenticate_admin_success() -> None:
    """Tài khoản admin/đúng mật khẩu -> vai trò super_admin."""
    handler = AuthHandler()
    result = handler.authenticate("admin", "admin123")
    assert result is not None
    assert result["role"] == "super_admin"
    assert result["username"] == "admin"
    assert "permissions" in result


def test_authenticate_wrong_password() -> None:
    """Sai mật khẩu -> None."""
    handler = AuthHandler()
    assert handler.authenticate("admin", "wrong") is None


def test_authenticate_unknown_user() -> None:
    """Người dùng không tồn tại -> None."""
    handler = AuthHandler()
    assert handler.authenticate("nobody", "x") is None


def test_all_ten_roles_authenticate() -> None:
    """Đủ 10 tài khoản demo của AuthHandler đều đăng nhập được."""
    handler = AuthHandler()
    accounts = [
        ("admin", "admin123"),
        ("system", "system123"),
        ("security", "security123"),
        ("dba", "dba123"),
        ("ops", "ops123"),
        ("leader", "leader123"),
        ("analyst", "analyst123"),
        ("operator", "operator123"),
        ("user", "user123"),
        ("guest", "guest123"),
    ]
    for username, password in accounts:
        result = handler.authenticate(username, password)
        assert result is not None, f"{username} phải đăng nhập được"


def test_role_permissions_count() -> None:
    """Có đúng 10 vai trò."""
    assert len(RolePermissions.get_all_roles()) == 10


def test_super_admin_has_manage_users() -> None:
    """super_admin có quyền manage_users."""
    assert RolePermissions.has_permission("super_admin", "manage_users")


def test_guest_read_only() -> None:
    """guest chỉ có quyền read mà không có quyền quản trị."""
    assert RolePermissions.has_permission("guest", "read_only")
    assert not RolePermissions.has_permission("guest", "manage_users")


def test_unknown_role_no_permissions() -> None:
    """Vai trò không tồn tại => không có quyền gì."""
    assert RolePermissions.get_permissions("nonexistent_role") == []
    assert not RolePermissions.has_permission("nonexistent_role", "anything")


def test_level_ordering() -> None:
    """super_admin (level 10) cao hơn guest (level 1)."""
    assert RolePermissions.get_level("super_admin") > RolePermissions.get_level("guest")
