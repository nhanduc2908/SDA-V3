# ============================================================
# 29_NOC - Network Operations Center Service
# Giám sát mạng, thiết bị, kết nối, phát hiện sự cố
# ============================================================

from __future__ import annotations

import uuid
from datetime import datetime
from typing import Dict, Any, List, Optional


class NetworkDevice:
    """Model thiết bị mạng."""

    def __init__(self, device_id: str, name: str, device_type: str, ip_address: str):
        self.device_id = device_id
        self.name = name
        self.device_type = device_type  # router / switch / firewall / server
        self.ip_address = ip_address
        self.status = "online"  # online / offline / degraded
        self.last_ping = datetime.now().isoformat()


class NetworkEvent:
    """Model sự kiện mạng."""

    def __init__(self, device_id: str, event_type: str, message: str, severity: str = "info"):
        self.event_id = str(uuid.uuid4())[:8]
        self.device_id = device_id
        self.event_type = event_type  # connection / disconnect / throttle / outage
        self.message = message
        self.severity = severity  # info / warning / critical
        self.timestamp = datetime.now().isoformat()


class NOCService:
    """Dịch vụ quản lý mạng."""

    def __init__(self):
        self.devices: Dict[str, NetworkDevice] = {}
        self.events: List[NetworkEvent] = []
        self.bandwidth_usage: Dict[str, float] = {}

    def register_device(self, device_id: str, name: str, device_type: str, ip: str) -> bool:
        """Đăng ký thiết bị mạng."""
        self.devices[device_id] = NetworkDevice(device_id, name, device_type, ip)
        return True

    def ping_device(self, device_id: str) -> bool:
        """Kiểm tra thiết bị có online không."""
        device = self.devices.get(device_id)
        if not device:
            return False
        device.last_ping = datetime.now().isoformat()
        device.status = "online"
        return True

    def get_network_status(self) -> Dict:
        """Lấy trạng thái tổng quan mạng."""
        online = len([d for d in self.devices.values() if d.status == "online"])
        offline = len([d for d in self.devices.values() if d.status == "offline"])
        degraded = len([d for d in self.devices.values() if d.status == "degraded"])
        total = len(self.devices)
        health = 100.0 if total == 0 else (online / total * 100)
        return {
            "total_devices": total,
            "online": online,
            "offline": offline,
            "degraded": degraded,
            "network_health": round(health, 1),
        }

    def get_bandwidth(self, device_id: str) -> float:
        """Lấy băng thông hiện tại (Mbps)."""
        return self.bandwidth_usage.get(device_id, 0.0)

    def update_bandwidth(self, device_id: str, mbps: float) -> bool:
        """Cập nhật băng thông."""
        self.bandwidth_usage[device_id] = mbps
        return True

    def detect_outage(self, device_id: str) -> bool:
        """Phát hiện sự cố mất mạng."""
        device = self.devices.get(device_id)
        if not device:
            return False
        device.status = "offline"
        event = NetworkEvent(device_id, "outage", f"Device {device.name} offline", "critical")
        self.events.append(event)
        return True

    def log_event(self, device_id: str, event_type: str, message: str, severity: str = "info"):
        """Ghi log sự kiện."""
        self.events.append(NetworkEvent(device_id, event_type, message, severity))

    def get_recent_events(self, limit: int = 50) -> List[NetworkEvent]:
        """Lấy các sự kiện gần đây."""
        return self.events[-limit:]

    def get_stats(self) -> Dict:
        """Lấy thống kê."""
        return {
            "total_devices": len(self.devices),
            "total_events": len(self.events),
            "critical_events": len([e for e in self.events if e.severity == "critical"]),
            **self.get_network_status(),
        }
