"""CLI — Giao diện dòng lệnh cho SDA.

Cung cấp các lệnh quản trị nhanh: xem danh sách vai trò, tài khoản demo và
thông tin nền tảng. Không yêu cầu Tkinter/PySide6 khởi tạo GUI.

Cách dùng:
    python cli.py roles
    python cli.py users
    python cli.py info
"""

from __future__ import annotations

import os
import sys
from typing import Callable, Optional, Sequence

# Bảo đảm in được tiếng Việt trên Windows console (cp1252).
try:
    sys.stdout.reconfigure(encoding="utf-8")
except (AttributeError, ValueError):  # pragma: no cover
    pass

# Bảo đảm import được 06_GUI (Tkinter) — login/role_permissions, config.
_ROOT = os.path.dirname(os.path.abspath(__file__))
_GUI_DIR = os.path.join(_ROOT, "06_GUI")
if _GUI_DIR not in sys.path:
    sys.path.insert(0, _GUI_DIR)


def _list_roles() -> None:
    """Liệt kê 10 vai trò (từ Tkinter role_permissions)."""
    from login.role_permissions import RolePermissions

    print("=" * 60)
    print("SDA — 10 vai trò")
    print("=" * 60)
    for role in RolePermissions.get_all_roles():
        level = RolePermissions.get_level(role)
        perms = RolePermissions.get_permissions(role)
        print(f"  {role:<22} level={level}")
        print(f"      permissions: {', '.join(perms) if perms else '(none)'}")


def _list_users() -> None:
    """Liệt kê 10 tài khoản demo (từ Tkinter auth_handler)."""
    from login.auth_handler import AuthHandler

    users = AuthHandler().load_users()
    print("=" * 60)
    print("SDA — Tài khoản demo")
    print("=" * 60)
    print(f"  {'Username':<12} {'Role':<20} {'Full name'}")
    for username, info in users.items():
        print(f"  {username:<12} {info['role']:<20} {info['full_name']}")


def _info() -> None:
    """Thông tin tổng quan SDA."""
    from config import APP_CONFIG
    from login.role_permissions import RolePermissions

    print("=" * 60)
    print(f"{APP_CONFIG.get('app_name', 'SDA')} v{APP_CONFIG.get('version', '?')}")
    print("=" * 60)
    print(f"Window size: {APP_CONFIG.get('window_size')}")
    print(f"Vai trò: {len(RolePermissions.get_all_roles())} (Tkinter 06_GUI)")
    print(f"Database: {APP_CONFIG.get('database', {}).get('type')}")
    print(f"API base: {APP_CONFIG.get('api', {}).get('base_url')}")
    print("GUI: Tkinter (06_GUI) — login + 10 role dashboard + connectors")


COMMANDS: dict[str, "Callable[[], None]"] = {
    "roles": _list_roles,
    "users": _list_users,
    "info": _info,
}


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Thực thi CLI SDA."""
    args = list(argv) if argv is not None else sys.argv[1:]
    command = args[0] if args else "info"

    if command in ("-h", "--help"):
        print(__doc__)
        return 0

    handler = COMMANDS.get(command)
    if handler is None:
        print(f"Lệnh không xác định: {command}")
        print("Các lệnh: roles | users | info")
        return 1

    handler()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
