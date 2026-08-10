# ============================================================
# 36_NTS - Notification System Service
# Gửi thông báo qua Email, SMS, Push, In-app
# ============================================================

from __future__ import annotations

import uuid
from datetime import datetime
from typing import Dict, Any, List, Optional


class NotificationChannel:
    """Cấu hình kênh thông báo."""

    def __init__(self, channel: str, enabled: bool = True, config: Dict = None):
        self.channel = channel  # email / sms / push / inapp
        self.enabled = enabled
        self.config = config or {}


class Notification:
    """Model thông báo."""

    def __init__(self, recipient: str, channel: str, title: str, body: str,
                 priority: str = "normal", template: str = ""):
        self.notification_id = str(uuid.uuid4())[:8]
        self.recipient = recipient
        self.channel = channel
        self.title = title
        self.body = body
        self.priority = priority  # low / normal / high / urgent
        self.template = template
        self.status = "pending"  # pending / sent / failed / delivered
        self.created_at = datetime.now().isoformat()
        self.sent_at = None


class NotificationService:
    """Dịch vụ gửi thông báo."""

    def __init__(self):
        self.channels: Dict[str, NotificationChannel] = {
            "email": NotificationChannel("email"),
            "sms": NotificationChannel("sms"),
            "push": NotificationChannel("push"),
            "inapp": NotificationChannel("inapp"),
        }
        self.notifications: List[Notification] = []
        self.templates: Dict[str, str] = {}

    def enable_channel(self, channel: str, enabled: bool) -> bool:
        """Bật/tắt kênh."""
        if channel in self.channels:
            self.channels[channel].enabled = enabled
            return True
        return False

    def send(self, recipient: str, channel: str, title: str, body: str,
             priority: str = "normal") -> Notification:
        """Gửi thông báo."""
        notif = Notification(recipient, channel, title, body, priority)
        ch = self.channels.get(channel)
        if not ch or not ch.enabled:
            notif.status = "failed"
            self.notifications.append(notif)
            return notif
        notif.status = "sent"
        notif.sent_at = datetime.now().isoformat()
        self.notifications.append(notif)
        return notif

    def send_bulk(self, recipients: List[str], channel: str, title: str, body: str) -> int:
        """Gửi hàng loạt, trả về số lượng đã gửi."""
        count = 0
        for r in recipients:
            n = self.send(r, channel, title, body)
            if n.status == "sent":
                count += 1
        return count

    def register_template(self, name: str, content: str) -> bool:
        """Đăng ký mẫu thông báo."""
        self.templates[name] = content
        return True

    def render_from_template(self, name: str, **kwargs) -> str:
        """Render template với các tham số."""
        content = self.templates.get(name, "")
        for key, value in kwargs.items():
            content = content.replace("{{" + key + "}}", str(value))
        return content

    def get_delivery_stats(self) -> Dict:
        """Lấy thống kê gửi."""
        total = len(self.notifications)
        sent = len([n for n in self.notifications if n.status == "sent"])
        failed = len([n for n in self.notifications if n.status == "failed"])
        return {
            "total": total,
            "sent": sent,
            "failed": failed,
            "channels": list(self.channels.keys()),
        }

    def get_stats(self) -> Dict:
        """Lấy thống kê."""
        return self.get_delivery_stats()
