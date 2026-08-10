"""Tests cho SessionManager (Tkinter 06_GUI).

Kiểm tra tạo phiên, lấy user, update activity, hết hạn và clear session.
"""

from __future__ import annotations

import sys
from datetime import datetime, timedelta
from pathlib import Path

_GUI_DIR = Path(__file__).resolve().parents[1]
if str(_GUI_DIR) not in sys.path:
    sys.path.insert(0, str(_GUI_DIR))

from login.session_manager import SessionManager  # noqa: E402


def _demo_user() -> dict:
    return {"username": "admin", "role": "super_admin", "full_name": "Admin"}


def test_create_session() -> None:
    """Tạo phiên lưu user, created_at, expires_at."""
    manager = SessionManager()
    session = manager.create_session(_demo_user())
    assert session is not None
    assert manager.get_current_user()["username"] == "admin"
    assert session["expires_at"] > session["created_at"]


def test_no_session_returns_none() -> None:
    """Không có phiên -> get_current_user trả None."""
    manager = SessionManager()
    assert manager.get_current_user() is None


def test_clear_session() -> None:
    """Clear session -> get_current_user trả None."""
    manager = SessionManager()
    manager.create_session(_demo_user())
    manager.clear_session()
    assert manager.get_current_user() is None


def test_update_activity_extends_expiry() -> None:
    """update_activity kéo dài thời gian hết hạn."""
    manager = SessionManager()
    session = manager.create_session(_demo_user())
    # Giả lập thời gian: đặt expires_at sắp hết hạn (1 giây nữa)
    shortened = datetime.now() + timedelta(seconds=1)
    session["expires_at"] = shortened
    manager.update_activity()
    # Sau update_activity, hạn phải vượt xa mốc sắp hết hạn (1 giây).
    assert session["expires_at"] > shortened + timedelta(seconds=300)


def test_is_expired_with_active_session() -> None:
    """Phiên mới chưa hết hạn."""
    manager = SessionManager()
    manager.create_session(_demo_user())
    assert manager.is_expired() is False


def test_is_expired_without_session() -> None:
    """Không có phiên -> coi là đã hết hạn."""
    manager = SessionManager()
    assert manager.is_expired() is True


def test_expired_session_cleared_on_get() -> None:
    """Phiên hết hạn -> get_current_user trả None và clear phiên."""
    manager = SessionManager()
    session = manager.create_session(_demo_user())
    session["expires_at"] = datetime.now() - timedelta(seconds=1)
    assert manager.get_current_user() is None
    assert manager.current_session is None
