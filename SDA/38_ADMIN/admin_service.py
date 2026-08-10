# ============================================================
# 38_ADMIN - Administration System Service
# Quản trị hệ thống, cấu hình toàn cục, audit
# ============================================================

from __future__ import annotations

import uuid
from datetime import datetime
from typing import Dict, Any, List, Optional


class AuditLog:
    """Model log kiểm tra hành động quản trị."""

    def __init__(self, action: str, actor: str, resource: str, details: str = ""):
        self.log_id = str(uuid.uuid4())[:8]
        self.action = action
        self.actor = actor
        self.resource = resource
        self.details = details
        self.timestamp = datetime.now().isoformat()


class AdminService:
    """Dịch vụ quản trị hệ thống."""

    def __init__(self, config: Dict = None):
        self.config = config or {
            "system_name": "SDA",
            "maintenance_mode": False,
            "max_users": 100,
            "session_timeout_minutes": 30,
        }
        self.audit_logs: List[AuditLog] = []
        self.settings: Dict[str, Any] = dict(self.config)

    def get_system_info(self) -> Dict:
        """Lấy thông tin hệ thống."""
        return {
            "system_name": self.settings.get("system_name"),
            "version": "3.0.0",
            "maintenance_mode": self.settings.get("maintenance_mode"),
            "max_users": self.settings.get("max_users"),
            "session_timeout_minutes": self.settings.get("session_timeout_minutes"),
            "uptime": "running",
        }

    def set_setting(self, key: str, value: Any) -> bool:
        """Cập nhật cài đặt hệ thống."""
        self.settings[key] = value
        return True

    def get_setting(self, key: str, default=None) -> Any:
        """Lấy cài đặt hệ thống."""
        return self.settings.get(key, default)

    def enable_maintenance(self, enabled: bool) -> bool:
        """Bật/tắt chế độ bảo trì."""
        self.settings["maintenance_mode"] = enabled
        return True

    def log_action(self, action: str, actor: str, resource: str, details: str = "") -> AuditLog:
        """Ghi log hành động quản trị."""
        log = AuditLog(action, actor, resource, details)
        self.audit_logs.append(log)
        return log

    def get_audit_logs(self, limit: int = 100) -> List[AuditLog]:
        """Lấy danh sách log kiểm tra."""
        return self.audit_logs[-limit:]

    def get_active_users(self) -> int:
        """Lấy số người dùng đang hoạt động."""
        # Giả lập: đọc từ users.json nếu có
        try:
            import json, os
            root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            with open(os.path.join(root, "users.json"), "r", encoding="utf-8-sig") as f:
                users = json.load(f)
            return len(users)
        except Exception:
            return 0

    def get_stats(self) -> Dict:
        """Lấy thống kê."""
        return {
            "settings_count": len(self.settings),
            "audit_logs": len(self.audit_logs),
            "active_users": self.get_active_users(),
            "maintenance_mode": self.settings.get("maintenance_mode"),
        }
