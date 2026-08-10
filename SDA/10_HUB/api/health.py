"""
HEALTH API - API cho sức khỏe hệ thống

Tương ứng GET /api/hub/health
"""

from __future__ import annotations

import logging
from typing import Dict, Any, List, Optional


class HealthAPI:
    """API truy cập sức khỏe hệ thống."""

    def __init__(self, health_checker=None):
        self.logger = logging.getLogger(__name__)
        self.health_checker = health_checker

    def get_health(self) -> Dict[str, Any]:
        """Lấy toàn bộ trạng thái sức khỏe."""
        if not self.health_checker:
            return {"success": False, "error": "Health checker chưa sẵn sàng"}
        return {
            "success": True,
            "health": self.health_checker.registry.get_all(),
            "summary": self.health_checker.registry.summary(),
        }

    def get_system_health(self, system_id: str) -> Dict[str, Any]:
        """Lấy sức khỏe một hệ thống."""
        if not self.health_checker:
            return {"success": False, "error": "Health checker chưa sẵn sàng"}
        entry = self.health_checker.registry.get(system_id)
        if not entry:
            return {"success": False, "error": f"Chưa có dữ liệu health cho {system_id}"}
        return {"success": True, "health": entry}

    def get_summary(self) -> Dict[str, Any]:
        """Thống kê sức khỏe."""
        if not self.health_checker:
            return {"success": False, "error": "Health checker chưa sẵn sàng"}
        return {"success": True, "summary": self.health_checker.registry.summary()}
