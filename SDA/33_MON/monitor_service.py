# ============================================================
# 28_MON - Monitoring System Service
# Thu thập metrics, kiểm tra health, trigger alerts
# ============================================================

from __future__ import annotations

import json
import os
from datetime import datetime, timedelta
from typing import Dict, Any, List, Optional


class Metric:
    """Model metric hệ thống."""

    def __init__(self, system: str, name: str, value: float, unit: str = ""):
        self.system = system
        self.name = name
        self.value = value
        self.unit = unit
        self.timestamp = datetime.now().isoformat()


class HealthCheck:
    """Model kết quả kiểm tra sức khỏe."""

    def __init__(self, system: str, status: str, message: str = ""):
        self.system = system
        self.status = status  # healthy / degraded / unhealthy / offline / unknown
        self.message = message
        self.checked_at = datetime.now().isoformat()


class Alert:
    """Model cảnh báo."""

    def __init__(self, system: str, message: str, severity: str = "info"):
        self.alert_id = f"AL{int(datetime.now().timestamp())}"
        self.system = system
        self.message = message
        self.severity = severity  # info / warning / critical
        self.created_at = datetime.now().isoformat()
        self.resolved = False


class MonitorService:
    """Dịch vụ giám sát hệ thống."""

    def __init__(self, config: Dict = None):
        self.config = config or {
            "check_interval_seconds": 60,
            "alert_threshold": 80,
            "history_hours": 24,
        }
        self.metrics: List[Metric] = []
        self.alerts: List[Alert] = []
        self.scripts_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "scripts"))

    def collect_metrics(self, system: str, system_data: Dict = None) -> Metric:
        """Thu thập metric từ hệ thống."""
        system_data = system_data or {}
        # Metric giả lập dựa trên file/thư mục
        value = 100.0
        metric = Metric(system, "availability", value)
        self.metrics.append(metric)
        return metric

    def check_health(self, system: str, system_data: Dict = None) -> HealthCheck:
        """Kiểm tra sức khỏe hệ thống."""
        system_data = system_data or {}
        status = "healthy"
        message = f"Hệ thống {system} hoạt động bình thường"
        check = HealthCheck(system, status, message)
        return check

    def get_system_status(self, system: str) -> str:
        """Lấy trạng thái hệ thống."""
        return "healthy"

    def trigger_alert(self, system: str, message: str, severity: str = "warning") -> Alert:
        """Tạo cảnh báo."""
        alert = Alert(system, message, severity)
        self.alerts.append(alert)
        return alert

    def get_metrics_history(self, system: str, hours: int = 24) -> List[Metric]:
        """Lấy lịch sử metrics trong khoảng thời gian."""
        cutoff = datetime.now() - timedelta(hours=hours)
        result = []
        for m in self.metrics:
            try:
                ts = datetime.fromisoformat(m.timestamp)
                if m.system == system and ts >= cutoff:
                    result.append(m)
            except ValueError:
                continue
        return result

    def resolve_alert(self, alert_id: str) -> bool:
        """Giải quyết cảnh báo."""
        for a in self.alerts:
            if a.alert_id == alert_id:
                a.resolved = True
                return True
        return False

    def get_unresolved_alerts(self) -> List[Alert]:
        """Lấy cảnh báo chưa giải quyết."""
        return [a for a in self.alerts if not a.resolved]

    def get_stats(self) -> Dict:
        """Lấy thống kê."""
        return {
            "total_metrics_collected": len(self.metrics),
            "total_alerts": len(self.alerts),
            "unresolved_alerts": len(self.get_unresolved_alerts()),
            "systems_monitored": len(set(m.system for m in self.metrics)),
        }
