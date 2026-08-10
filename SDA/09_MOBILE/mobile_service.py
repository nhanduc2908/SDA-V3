# ============================================================
# 08_MOBILE - Mobile Application Service
# Quản lý thiết bị mobile, phiên làm việc, push notification
# ============================================================

from __future__ import annotations

import uuid
from datetime import datetime
from typing import Dict, Any, List, Optional


class MobileApp:
    """Model ứng dụng mobile."""

    def __init__(self, app_id: str, name: str, platform: str, version: str):
        self.app_id = app_id
        self.name = name
        self.platform = platform  # ios / android
        self.version = version
        self.created_at = datetime.now().isoformat()


class DeviceSession:
    """Model phiên làm việc trên thiết bị."""

    def __init__(self, device_id: str, app_id: str, user_id: str = ""):
        self.device_id = device_id
        self.app_id = app_id
        self.user_id = user_id
        self.session_id = str(uuid.uuid4())[:8]
        self.started_at = datetime.now().isoformat()
        self.active = True


class PushNotification:
    """Model thông báo push."""

    def __init__(self, device_id: str, title: str, body: str):
        self.notification_id = str(uuid.uuid4())[:8]
        self.device_id = device_id
        self.title = title
        self.body = body
        self.sent_at = datetime.now().isoformat()
        self.status = "sent"


class MobileService:
    """Dịch vụ quản lý ứng dụng mobile."""

    def __init__(self):
        self.apps: Dict[str, MobileApp] = {}
        self.devices: Dict[str, Dict] = {}
        self.sessions: List[DeviceSession] = []
        self.notifications: List[PushNotification] = []

    def register_device(self, device_id: str, device_info: Dict) -> bool:
        """Đăng ký/kích hoạt thiết bị."""
        self.devices[device_id] = {
            "device_id": device_id,
            "info": device_info,
            "registered_at": datetime.now().isoformat(),
            "active": True,
        }
        return True

    def unregister_device(self, device_id: str) -> bool:
        """Hủy đăng ký thiết bị."""
        if device_id in self.devices:
            self.devices[device_id]["active"] = False
            return True
        return False

    def get_active_sessions(self) -> List[DeviceSession]:
        """Lấy danh sách phiên đang hoạt động."""
        return [s for s in self.sessions if s.active]

    def send_push_notification(self, device_id: str, title: str, body: str) -> bool:
        """Gửi push notification đến thiết bị."""
        if device_id not in self.devices:
            return False
        notif = PushNotification(device_id, title, body)
        self.notifications.append(notif)
        return True

    def get_app_version(self, app_id: str) -> str:
        """Lấy phiên bản hiện tại của app."""
        app = self.apps.get(app_id)
        return app.version if app else "0.0.0"

    def update_app_version(self, app_id: str, version: str) -> bool:
        """Cập nhật phiên bản app."""
        if app_id in self.apps:
            self.apps[app_id].version = version
            return True
        return False

    def start_session(self, device_id: str, app_id: str, user_id: str = "") -> DeviceSession:
        """Bắt đầu phiên làm việc."""
        session = DeviceSession(device_id, app_id, user_id)
        self.sessions.append(session)
        return session

    def end_session(self, session_id: str) -> bool:
        """Kết thúc phiên làm việc."""
        for s in self.sessions:
            if s.session_id == session_id:
                s.active = False
                return True
        return False

    def get_stats(self) -> Dict:
        """Lấy thống kê."""
        return {
            "total_apps": len(self.apps),
            "total_devices": len(self.devices),
            "active_devices": len([d for d in self.devices.values() if d["active"]]),
            "active_sessions": len(self.get_active_sessions()),
            "sent_notifications": len(self.notifications),
        }
