"""ApiClient — Client gọi API Gateway + chế độ demo (offline) cho Web Application SDA."""

from __future__ import annotations

import logging
import random
import threading
from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional

from web.constants import (
    DEMO_USERS,
    SYSTEM_STATUS,
    SYSTEMS,
    LogLevel,
    SystemStatus,
    UserRole,
)
from web.exceptions import ApiError, AuthError

logger = logging.getLogger("sda.wui.api_client")


class ApiClient:
    """Client gọi API Gateway SDA.

    - Nếu có backend API (api_url khả dụng) -> gọi HTTP.
    - Nếu không khả dụng -> tự động sử dụng chế độ demo (offline).
    """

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
                except ApiError:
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
            raise ApiError(f"Trạng thái không hợp lệ: {new_status}")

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
    # Dashboard
    # ------------------------------------------------------------------
    def get_dashboard_data(self) -> Dict[str, Any]:
        """Lấy dữ liệu dashboard (KPI, charts, system status)."""
        if self._session is not None and not self._demo_mode and self._token:
            try:
                resp = self._session.get(
                    f"{self._base_url}/api/v1/dashboard",
                    headers={"Authorization": f"Bearer {self._token}"},
                    timeout=5,
                )
                if resp.status_code == 200:
                    return resp.json().get("data", {})
            except Exception:
                pass

        return self._demo_dashboard()

    def _demo_dashboard(self) -> Dict[str, Any]:
        """Sinh dữ liệu dashboard demo."""
        systems = self._demo_systems()

        running = sum(1 for s in systems if s["status"] == SystemStatus.RUNNING.value)
        degraded = sum(1 for s in systems if s["status"] == SystemStatus.DEGRADED.value)
        stopped = sum(1 for s in systems if s["status"] == SystemStatus.STOPPED.value)
        maintenance = sum(
            1 for s in systems if s["status"] == SystemStatus.MAINTENANCE.value
        )

        # Dữ liệu biểu đồ
        status_distribution = [
            {"label": "Đang chạy", "value": running, "color": "#22c55e"},
            {"label": "Suy giảm", "value": degraded, "color": "#f59e0b"},
            {"label": "Dừng", "value": stopped, "color": "#ef4444"},
            {"label": "Bảo trì", "value": maintenance, "color": "#3b82f6"},
        ]

        cpu_by_group = [
            {"label": group, "value": round(sum(s["cpu"] for s in systems if s["group"] == group) / max(1, sum(1 for s in systems if s["group"] == group)), 1)}
            for group in sorted(set(s["group"] for s in systems))
        ]

        recent_activity = [
            {
                "time": (datetime.now() - timedelta(minutes=i * 5)).isoformat(),
                "message": f"Hệ thống {systems[i]['system']} cập nhật trạng thái",
                "level": LogLevel.INFO.value,
            }
            for i in range(5)
        ]

        return {
            "total_systems": len(systems),
            "running_count": running,
            "degraded_count": degraded,
            "stopped_count": stopped,
            "maintenance_count": maintenance,
            "uptime_avg": round(sum(s["uptime"] for s in systems) / len(systems), 2),
            "cpu_avg": round(sum(s["cpu"] for s in systems) / len(systems), 1),
            "memory_avg": round(sum(s["memory"] for s in systems) / len(systems), 1),
            "status_distribution": status_distribution,
            "cpu_by_group": cpu_by_group,
            "recent_activity": recent_activity,
            "last_updated": datetime.now().isoformat(),
        }

    # ------------------------------------------------------------------
    # Người dùng
    # ------------------------------------------------------------------
    def get_users(self) -> List[Dict[str, Any]]:
        """Lấy danh sách người dùng."""
        if self._session is not None and not self._demo_mode and self._token:
            try:
                resp = self._session.get(
                    f"{self._base_url}/api/v1/users",
                    headers={"Authorization": f"Bearer {self._token}"},
                    timeout=5,
                )
                if resp.status_code == 200:
                    return resp.json().get("data", [])
            except Exception:
                pass

        return self._demo_users()

    def _demo_users(self) -> List[Dict[str, Any]]:
        """Sinh danh sách người dùng demo."""
        users = []
        for idx, (username, info) in enumerate(DEMO_USERS.items(), start=1):
            users.append(
                {
                    "id": idx,
                    "username": username,
                    "full_name": info["full_name"],
                    "email": info["email"],
                    "role": info["role"],
                    "is_active": info["is_active"],
                    "last_login": datetime.now().isoformat(),
                }
            )
        # Thêm vài user giả để minh họa
        extra = [
            ("manager", "Quản lý", "manager@sda.local", UserRole.MANAGER, True),
            ("viewer", "Xem", "viewer@sda.local", UserRole.VIEWER, True),
            ("inactive", "Ngưng hoạt động", "inactive@sda.local", UserRole.USER, False),
        ]
        for username, full_name, email, role, active in extra:
            users.append(
                {
                    "id": len(users) + 1,
                    "username": username,
                    "full_name": full_name,
                    "email": email,
                    "role": role,
                    "is_active": active,
                    "last_login": datetime.now().isoformat() if active else None,
                }
            )
        return users

    def create_user(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Tạo người dùng mới."""
        if self._session is not None and not self._demo_mode and self._token:
            try:
                resp = self._session.post(
                    f"{self._base_url}/api/v1/users",
                    json=data,
                    headers={"Authorization": f"Bearer {self._token}"},
                    timeout=5,
                )
                if resp.status_code in (200, 201):
                    return resp.json().get("data", {})
                raise ApiError(resp.text, resp.status_code)
            except ApiError:
                raise
            except Exception:
                pass

        # Demo
        return {"id": 100, **data, "created_at": datetime.now().isoformat()}

    def update_user(self, user_id: int, data: Dict[str, Any]) -> Dict[str, Any]:
        """Cập nhật người dùng."""
        if self._session is not None and not self._demo_mode and self._token:
            try:
                resp = self._session.put(
                    f"{self._base_url}/api/v1/users/{user_id}",
                    json=data,
                    headers={"Authorization": f"Bearer {self._token}"},
                    timeout=5,
                )
                if resp.status_code == 200:
                    return resp.json().get("data", {})
                raise ApiError(resp.text, resp.status_code)
            except ApiError:
                raise
            except Exception:
                pass

        return {"id": user_id, **data, "updated_at": datetime.now().isoformat()}

    def delete_user(self, user_id: int) -> bool:
        """Xóa người dùng."""
        if self._session is not None and not self._demo_mode and self._token:
            try:
                resp = self._session.delete(
                    f"{self._base_url}/api/v1/users/{user_id}",
                    headers={"Authorization": f"Bearer {self._token}"},
                    timeout=5,
                )
                return resp.status_code in (200, 204)
            except Exception:
                pass
        return True

    # ------------------------------------------------------------------
    # Logs
    # ------------------------------------------------------------------
    def get_logs(
        self, limit: int = 200, level: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """Lấy log hệ thống."""
        if self._session is not None and not self._demo_mode and self._token:
            try:
                params: Dict[str, Any] = {"limit": limit}
                if level:
                    params["level"] = level
                resp = self._session.get(
                    f"{self._base_url}/api/v1/logs",
                    params=params,
                    headers={"Authorization": f"Bearer {self._token}"},
                    timeout=5,
                )
                if resp.status_code == 200:
                    return resp.json().get("data", [])
            except Exception:
                pass

        return self._demo_logs(limit, level)

    def _demo_logs(
        self, limit: int = 200, level: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """Sinh log demo."""
        levels = [lv.value for lv in LogLevel]
        modules = ["core", "database", "api", "gui", "wui", "dashboard", "security"]
        messages = [
            "Khởi tạo thành công",
            "Kết nối database thành công",
            "Xử lý request hoàn tất",
            "Có lỗi xảy ra khi truy cập tài nguyên",
            "Cảnh báo: tải CPU cao",
            "Đăng nhập thành công",
            "Cập nhật cấu hình",
            "Đồng bộ dữ liệu hoàn tất",
        ]

        logs = []
        for i in range(min(limit, 100)):
            ts = datetime.now() - timedelta(seconds=i * 30, minutes=i % 10)
            log_level = random.choice(levels)
            if log_level == LogLevel.DEBUG.value:
                log_level = LogLevel.INFO.value
            logs.append(
                {
                    "id": i + 1,
                    "timestamp": ts.isoformat(),
                    "level": log_level,
                    "module": random.choice(modules),
                    "message": random.choice(messages),
                }
            )

        if level:
            logs = [log for log in logs if log["level"] == level]

        return logs

    # ------------------------------------------------------------------
    # Báo cáo
    # ------------------------------------------------------------------
    def generate_report(self, report_type: str = "summary") -> Dict[str, Any]:
        """Tạo báo cáo."""
        if self._session is not None and not self._demo_mode and self._token:
            try:
                resp = self._session.post(
                    f"{self._base_url}/api/v1/reports/generate",
                    json={"type": report_type},
                    headers={"Authorization": f"Bearer {self._token}"},
                    timeout=10,
                )
                if resp.status_code == 200:
                    return resp.json().get("data", {})
            except Exception:
                pass

        # Demo
        systems = self._demo_systems()
        return {
            "id": random.randint(1000, 9999),
            "type": report_type,
            "title": f"Báo cáo {report_type}",
            "generated_at": datetime.now().isoformat(),
            "total_systems": len(systems),
            "running_count": sum(1 for s in systems if s["status"] == SystemStatus.RUNNING.value),
            "data_rows": systems,
        }
