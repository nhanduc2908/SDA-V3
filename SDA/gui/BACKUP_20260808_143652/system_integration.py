# ============================================================
# system_integration.py - TÍCH HỢP 43 HỆ THỐNG VÀO HUB
# Kết nối và đồng bộ 43 hệ thống SDA với HUB
# ============================================================

import sys
import os
from datetime import datetime
from .systems_config import SYSTEMS, HUB_SYSTEM


class SystemIntegration:
    """Kết nối và đồng bộ 43 hệ thống với HUB"""

    def __init__(self):
        self.is_initialized = False
        self.hub = None
        self.error = None
        self._init_hub()

    def _init_hub(self):
        """Khởi tạo kết nối đến HUB manager"""
        try:
            # Đường dẫn đến HUB module
            hub_dir = os.path.join(os.path.dirname(__file__), "..", "10_HUB")
            hub_dir = os.path.abspath(hub_dir)
            if hub_dir not in sys.path:
                sys.path.insert(0, hub_dir)

            from hub_manager import HubManager
            self.hub = HubManager()
            # Khởi tạo HUB (nạp hệ thống mặc định, routes)
            try:
                self.hub.initialize()
            except Exception:
                pass  # HUB có thể chưa sẵn sàng — không chặn GUI
            self.is_initialized = True
        except Exception as e:
            self.is_initialized = False
            self.error = str(e)

    def register_all_systems(self):
        """Đăng ký toàn bộ 43 hệ thống vào HUB"""
        if not self.is_initialized or self.hub is None:
            return {"success": False, "error": self.error or "HUB chưa sẵn sàng",
                    "registered": [], "failed": [], "count": 0}

        results = {"success": True, "registered": [], "failed": [], "count": 0}
        for sys_data in SYSTEMS:
            try:
                result = self.hub.register_system({
                    "name": sys_data["name"],
                    "code": sys_data["code"],
                    "system_type": sys_data["group"],
                    "connection_type": "rest",
                    "endpoint": f"http://localhost:{sys_data.get('port', 0) or 8000}",
                    "auth_type": "api_key",
                    "created_by": "system"
                })
                if "error" in result and "already exists" not in result["error"]:
                    results["failed"].append(sys_data["code"])
                else:
                    results["registered"].append(sys_data["code"])
            except Exception as e:
                results["failed"].append(f"{sys_data['code']}: {e}")

        results["count"] = len(results["registered"])
        return results

    def register_hub(self):
        """Đăng ký HUB vào chính nó"""
        if not self.is_initialized or self.hub is None:
            return {"success": False, "error": self.error or "HUB chưa sẵn sàng"}
        try:
            result = self.hub.register_system({
                "name": HUB_SYSTEM["name"],
                "code": HUB_SYSTEM["code"],
                "system_type": "hub",
                "connection_type": "rest",
                "endpoint": f"http://localhost:{HUB_SYSTEM.get('port', 8001)}",
                "auth_type": "api_key",
                "created_by": "system"
            })
            success = "error" not in result or "already exists" in result["error"]
            return {"success": success, "result": result}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def get_hub_statistics(self):
        """Lấy thống kê từ HUB"""
        if not self.is_initialized or self.hub is None:
            return {"success": False, "error": self.error or "HUB chưa sẵn sàng"}
        try:
            stats = self.hub.get_statistics()
            return {"success": True, "statistics": stats}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def get_all_systems(self):
        """Lấy danh sách hệ thống đã đăng ký trong HUB"""
        if not self.is_initialized or self.hub is None:
            return []
        try:
            return self.hub.get_all_systems()
        except Exception:
            return []

    def health_check(self):
        """Kiểm tra sức khỏe tích hợp"""
        return {
            "is_initialized": self.is_initialized,
            "error": self.error,
            "hub_health": self.hub.health_check() if self.is_initialized and self.hub else None,
            "registered_systems": len(self.get_all_systems()),
            "timestamp": datetime.now().isoformat()
        }


# Singleton
_integration = None


def get_integration():
    global _integration
    if _integration is None:
        _integration = SystemIntegration()
    return _integration
