"""DataProvider — Cung cấp dữ liệu cho Dashboard System SDA.

- Nếu có backend API (api_url khả dụng) -> gọi HTTP.
- Nếu không khả dụng -> tự động sử dụng chế độ demo (offline).
"""

from __future__ import annotations

import logging
import random
import threading
from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional

from dashboard.constants import (
    ALERT_SEVERITIES,
    DEMO_USERS,
    SYSTEM_STATUS,
    SYSTEMS,
    ActivityType,
    AlertSeverity,
    SystemStatus,
    UserRole,
)
from dashboard.exceptions import AuthError, DataProviderError

logger = logging.getLogger("sda.dashboard.data_provider")


class DataProvider:
    """Cung cấp dữ liệu dashboard với chế độ demo fallback."""

    def __init__(self, api_url: str = "http://localhost:8000") -> None:
        self._base_url = api_url.rstrip("/")
        self._token: Optional[str] = None
        self._user: Optional[Dict[str, Any]] = None
        self._demo_mode = False
        self._lock = threading.Lock()
        self._session = self._create_session()

    # ------------------------------------------------------------------
    # Session
    # ------------------------------------------------------------------
    def _create_session(self):
        """Tạo HTTP session (requests)."""
        try:
            import requests

            return requests.Session()
        except ImportError:  # pragma: no cover
            return None

    def set_base_url(self, url: str) -> None:
        """Cập nhật API URL."""
        self._base_url = url.rstrip("/")

    @property
    def is_demo_mode(self) -> bool:
        """Kiểm tra đang chạy chế độ demo."""
        return self._demo_mode

    @property
    def current_user(self) -> Optional[Dict[str, Any]]:
        """Người dùng hiện tại."""
        return self._user

    @property
    def token(self) -> Optional[str]:
        """Access token hiện tại."""
        return self._token

    # ------------------------------------------------------------------
    # Xác thực
    # ------------------------------------------------------------------
    def login(self, username: str, password: str) -> Dict[str, Any]:
        """Đăng nhập — trả về thông tin người dùng + token."""
        with self._lock:
            # Thử gọi API thật
            if self._session is not None and not self._demo_mode:
                try:
                    resp = self._session.post(
                        f"{self._base_url}/api/v1/auth/login",
                        json={"username": username, "password": password},
                        timeout=5,
                    )
                    if resp.status_code == 200:
                        data = resp.json()
                        self._token = data.get("access_token")
                        self._user = data.get("user")
                        logger.info("Đăng nhập thành công (API): %s", username)
                        return data
                    if resp.status_code in (401, 403):
                        raise AuthError("Tên đăng nhập hoặc mật khẩu không đúng")
                except AuthError:
                    raise
                except Exception:
                    # Không kết nối được -> chuyển sang demo
                    logger.warning("Không kết nối được API — chuyển sang chế độ demo")
                    self._demo_mode = True

            # Chế độ demo
            return self._demo_login(username, password)

    def _demo_login(self, username: str, password: str) -> Dict[str, Any]:
        """Đăng nhập chế độ demo."""
        if username in DEMO_USERS and DEMO_USERS[username]["password"] == password:
            user_info = DEMO_USERS[username]
            self._token = f"demo-token-{username}"
            self._user = {
                "username": username,
                "full_name": user_info["full_name"],
                "email": user_info["email"],
                "role": user_info["role"],
                "is_active": user_info["is_active"],
            }
            self._demo_mode = True
            logger.info("Đăng nhập demo thành công: %s", username)
            return {
                "success": True,
                "access_token": self._token,
                "user": self._user,
                "demo_mode": True,
            }

        raise AuthError("Tên đăng nhập hoặc mật khẩu không đúng")

    def logout(self) -> None:
        """Đăng xuất."""
        with self._lock:
            if self._session is not None and not self._demo_mode and self._token:
                try:
                    self._session.post(
                        f"{self._base_url}/api/v1/auth/logout",
                        headers={"Authorization": f"Bearer {self._token}"},
                        timeout=3,
                    )
                except Exception:
                    pass
            self._token = None
            self._user = None

    # ------------------------------------------------------------------
    # Hệ thống (44 systems)
    # ------------------------------------------------------------------
    def get_systems(self) -> List[Dict[str, Any]]:
        """Lấy danh sách 44 hệ thống với trạng thái."""
        if self._session is not None and not self._demo_mode and self._token:
            try:
                resp = self._session.get(
                    f"{self._base_url}/api/v1/systems",
                    headers={"Authorization": f"Bearer {self._token}"},
                    timeout=5,
                )
                if resp.status_code == 200:
                    return resp.json().get("data", [])
            except Exception:
                self._demo_mode = True

        return self._demo_systems()

    def _demo_systems(self) -> List[Dict[str, Any]]:
        """Sinh dữ liệu demo 44 hệ thống."""
        result: List[Dict[str, Any]] = []
        random.seed(42)

        for code, sys_code, group, desc in SYSTEMS:
            status = random.choice(SYSTEM_STATUS)
            result.append(
                {
                    "code": code,
                    "system": sys_code,
                    "name": f"{sys_code} System",
                    "group": group,
                    "description": desc,
                    "status": status,
                    "uptime": round(random.uniform(95.0, 99.9), 2),
                    "cpu": round(random.uniform(10.0, 85.0), 1),
                    "memory": round(random.uniform(20.0, 90.0), 1),
                    "last_checked": datetime.now().isoformat(),
                }
            )
        return result

    def update_system_status(
        self, system_code: str, new_status: str
    ) -> Dict[str, Any]:
        """Cập nhật trạng thái hệ thống."""
        valid = [s.value for s in SystemStatus]
        if new_status not in valid:
            raise DataProviderError(f"Trạng thái không hợp lệ: {new_status}")

        if self._session is not None and not self._demo_mode and self._token:
            try:
                resp = self._session.patch(
                    f"{self._base_url}/api/v1/systems/{system_code}",
                    json={"status": new_status},
                    headers={"Authorization": f"Bearer {self._token}"},
                    timeout=5,
                )
                if resp.status_code == 200:
                    return resp.json().get("data", {})
            except Exception:
                pass

        # Demo: trả về thông tin đã thay đổi
        return {
            "code": system_code,
            "status": new_status,
            "updated_at": datetime.now().isoformat(),
        }

    # ------------------------------------------------------------------
    # Tổng quan (Overview)
    # ------------------------------------------------------------------
    def get_overview(self) -> Dict[str, Any]:
        """Lấy dữ liệu KPI tổng quan."""
        if self._session is not None and not self._demo_mode and self._token:
            try:
                resp = self._session.get(
                    f"{self._base_url}/api/v1/overview",
                    headers={"Authorization": f"Bearer {self._token}"},
                    timeout=5,
                )
                if resp.status_code == 200:
                    return resp.json().get("data", {})
            except Exception:
                pass

        return self._demo_overview()

    def _demo_overview(self) -> Dict[str, Any]:
        """Sinh dữ liệu KPI tổng quan demo."""
        systems = self._demo_systems()

        running = sum(1 for s in systems if s["status"] == SystemStatus.RUNNING.value)
        degraded = sum(1 for s in systems if s["status"] == SystemStatus.DEGRADED.value)
        stopped = sum(1 for s in systems if s["status"] == SystemStatus.STOPPED.value)
        maintenance = sum(
            1 for s in systems if s["status"] == SystemStatus.MAINTENANCE.value
        )
        unknown = sum(1 for s in systems if s["status"] == SystemStatus.UNKNOWN.value)

        # Tính trung bình
        uptime_avg = round(sum(s["uptime"] for s in systems) / len(systems), 2)
        cpu_avg = round(sum(s["cpu"] for s in systems) / len(systems), 1)
        memory_avg = round(sum(s["memory"] for s in systems) / len(systems), 1)

        # Nhóm theo trạng thái
        status_distribution = [
            {"label": "Đang chạy", "value": running, "color": "#22c55e"},
            {"label": "Suy giảm", "value": degraded, "color": "#f59e0b"},
            {"label": "Dừng", "value": stopped, "color": "#ef4444"},
            {"label": "Bảo trì", "value": maintenance, "color": "#3b82f6"},
            {"label": "Không rõ", "value": unknown, "color": "#6b7280"},
        ]

        # CPU theo nhóm
        groups = sorted(set(s["group"] for s in systems))
        cpu_by_group = []
        for group in groups:
            group_systems = [s for s in systems if s["group"] == group]
            cpu_by_group.append(
                {
                    "label": group,
                    "value": round(
                        sum(s["cpu"] for s in group_systems) / len(group_systems), 1
                    ),
                }
            )

        # Memory theo nhóm
        memory_by_group = []
        for group in groups:
            group_systems = [s for s in systems if s["group"] == group]
            memory_by_group.append(
                {
                    "label": group,
                    "value": round(
                        sum(s["memory"] for s in group_systems) / len(group_systems), 1
                    ),
                }
            )

        return {
            "total_systems": len(systems),
            "running_count": running,
            "degraded_count": degraded,
            "stopped_count": stopped,
            "maintenance_count": maintenance,
            "unknown_count": unknown,
            "uptime_avg": uptime_avg,
            "cpu_avg": cpu_avg,
            "memory_avg": memory_avg,
            "status_distribution": status_distribution,
            "cpu_by_group": cpu_by_group,
            "memory_by_group": memory_by_group,
            "last_updated": datetime.now().isoformat(),
        }

    # ------------------------------------------------------------------
    # Biểu đồ (Charts)
    # ------------------------------------------------------------------
    def get_charts(self) -> Dict[str, Any]:
        """Lấy dữ liệu biểu đồ."""
        if self._session is not None and not self._demo_mode and self._token:
            try:
                resp = self._session.get(
                    f"{self._base_url}/api/v1/charts",
                    headers={"Authorization": f"Bearer {self._token}"},
                    timeout=5,
                )
                if resp.status_code == 200:
                    return resp.json().get("data", {})
            except Exception:
                pass

        return self._demo_charts()

    def _demo_charts(self) -> Dict[str, Any]:
        """Sinh dữ liệu biểu đồ demo."""
        systems = self._demo_systems()

        # CPU trend (24 giờ)
        now = datetime.now()
        cpu_trend = []
        for i in range(24):
            ts = now - timedelta(hours=23 - i)
            cpu_trend.append(
                {
                    "time": ts.strftime("%H:%M"),
                    "cpu": round(random.uniform(20.0, 80.0), 1),
                    "memory": round(random.uniform(30.0, 85.0), 1),
                }
            )

        # Trạng thái theo nhóm
        groups = sorted(set(s["group"] for s in systems))
        status_by_group = []
        for group in groups:
            group_systems = [s for s in systems if s["group"] == group]
            running = sum(1 for s in group_systems if s["status"] == SystemStatus.RUNNING.value)
            degraded = sum(1 for s in group_systems if s["status"] == SystemStatus.DEGRADED.value)
            stopped = sum(1 for s in group_systems if s["status"] == SystemStatus.STOPPED.value)
            status_by_group.append(
                {
                    "group": group,
                    "running": running,
                    "degraded": degraded,
                    "stopped": stopped,
                }
            )

        return {
            "cpu_trend": cpu_trend,
            "status_by_group": status_by_group,
            "last_updated": now.isoformat(),
        }

    # ------------------------------------------------------------------
    # Cảnh báo (Alerts)
    # ------------------------------------------------------------------
    def get_alerts(
        self, limit: int = 50, severity: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """Lấy danh sách cảnh báo."""
        if self._session is not None and not self._demo_mode and self._token:
            try:
                params: Dict[str, Any] = {"limit": limit}
                if severity:
                    params["severity"] = severity
                resp = self._session.get(
                    f"{self._base_url}/api/v1/alerts",
                    params=params,
                    headers={"Authorization": f"Bearer {self._token}"},
                    timeout=5,
                )
                if resp.status_code == 200:
                    return resp.json().get("data", [])
            except Exception:
                pass

        return self._demo_alerts(limit, severity)

    def _demo_alerts(
        self, limit: int = 50, severity: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """Sinh danh sách cảnh báo demo."""
        systems = self._demo_systems()
        messages = [
            "CPU sử dụng cao vượt ngưỡng",
            "Memory gần đầy",
            "Dịch vụ không phản hồi",
            "Kết nối database bị gián đoạn",
            "Tốc độ phản hồi chậm",
            "Lỗi xác thực liên tiếp",
            "Đồng bộ dữ liệu thất bại",
            "Sao lưu không hoàn tất",
        ]

        alerts = []
        for i in range(min(limit, 30)):
            ts = datetime.now() - timedelta(minutes=i * 7, hours=i % 3)
            alert_severity = random.choice(ALERT_SEVERITIES)
            system = random.choice(systems)
            alerts.append(
                {
                    "id": i + 1,
                    "timestamp": ts.isoformat(),
                    "severity": alert_severity,
                    "system_code": system["code"],
                    "system_name": system["system"],
                    "message": random.choice(messages),
                    "status": "active" if i < 10 else "resolved",
                }
            )

        if severity:
            alerts = [a for a in alerts if a["severity"] == severity]

        return alerts

    # ------------------------------------------------------------------
    # Hoạt động (Activity)
    # ------------------------------------------------------------------
    def get_activity(
        self, limit: int = 100, activity_type: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """Lấy nhật ký hoạt động."""
        if self._session is not None and not self._demo_mode and self._token:
            try:
                params: Dict[str, Any] = {"limit": limit}
                if activity_type:
                    params["type"] = activity_type
                resp = self._session.get(
                    f"{self._base_url}/api/v1/activity",
                    params=params,
                    headers={"Authorization": f"Bearer {self._token}"},
                    timeout=5,
                )
                if resp.status_code == 200:
                    return resp.json().get("data", [])
            except Exception:
                pass

        return self._demo_activity(limit, activity_type)

    def _demo_activity(
        self, limit: int = 100, activity_type: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """Sinh nhật ký hoạt động demo."""
        systems = self._demo_systems()
        users = ["admin", "user", "manager", "viewer"]
        messages = [
            "Đăng nhập hệ thống",
            "Cập nhật trạng thái hệ thống",
            "Tạo cảnh báo mới",
            "Giải quyết cảnh báo",
            "Thay đổi cấu hình",
            "Đồng bộ dữ liệu",
            "Sao lưu dữ liệu",
            "Xuất báo cáo",
        ]
        types = [t.value for t in ActivityType]

        activities = []
        for i in range(min(limit, 50)):
            ts = datetime.now() - timedelta(minutes=i * 3, seconds=i * 15)
            act_type = random.choice(types)
            system = random.choice(systems)
            activities.append(
                {
                    "id": i + 1,
                    "timestamp": ts.isoformat(),
                    "type": act_type,
                    "user": random.choice(users),
                    "system_code": system["code"],
                    "system_name": system["system"],
                    "message": random.choice(messages),
                }
            )

        if activity_type:
            activities = [a for a in activities if a["type"] == activity_type]

        return activities
