"""
SYSTEMS API - API cho danh sách hệ thống

Tương ứng GET /api/hub/systems
"""

from __future__ import annotations

import logging
from typing import Dict, Any, List, Optional


class SystemsAPI:
    """API truy cập danh sách hệ thống."""

    def __init__(self, system_registry=None,
                 service_registry=None,
                 authorization=None):
        self.logger = logging.getLogger(__name__)
        self.system_registry = system_registry
        self.service_registry = service_registry
        self.authorization = authorization

    def list_systems(self, role: str = "guest") -> Dict[str, Any]:
        """Liệt kê hệ thống (có lọc theo role nếu có)."""
        if not self.system_registry:
            return {"success": False, "error": "Registry chưa sẵn sàng", "systems": []}

        contracts = self.system_registry.get_all_contracts()
        systems = []
        for c in contracts:
            entry = self.system_registry.get(c.id)
            systems.append({
                "id": c.id,
                "name": c.name,
                "version": c.version,
                "category": c.category,
                "group": c.group,
                "icon": c.icon,
                "port": c.port,
                "status": entry["status"] if entry else "unknown",
                "health_status": entry["health_status"] if entry else "unknown",
            })

        # Lọc theo quyền
        if self.authorization:
            systems = [s for s in systems if self.authorization.can_access_system(role, s["id"])]

        return {"success": True, "count": len(systems), "systems": systems}

    def get_system(self, system_id: str, role: str = "guest") -> Dict[str, Any]:
        """Lấy chi tiết một hệ thống."""
        if not self.system_registry:
            return {"success": False, "error": "Registry chưa sẵn sàng"}
        if self.authorization and not self.authorization.can_access_system(role, system_id):
            return {"success": False, "error": "Không có quyền truy cập"}
        contract = self.system_registry.get_contract(system_id)
        if not contract:
            return {"success": False, "error": f"Hệ thống {system_id} không tồn tại"}
        entry = self.system_registry.get(system_id)
        return {
            "success": True,
            "system": {
                **contract.to_dict(),
                "status": entry["status"] if entry else "unknown",
                "health_status": entry["health_status"] if entry else "unknown",
            },
        }

    def get_summary(self) -> Dict[str, Any]:
        """Thống kê hệ thống."""
        if not self.system_registry:
            return {"success": False, "error": "Registry chưa sẵn sàng"}
        summary = self.system_registry.summary()
        svc_summary = self.service_registry.summary() if self.service_registry else {}
        return {"success": True, "summary": summary, "services": svc_summary}
