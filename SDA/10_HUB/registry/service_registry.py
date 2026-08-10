"""
SERVICE REGISTRY - Danh bạ service cho HUB Control Plane

Quản lý endpoint/service của các hệ thống, hỗ trợ API Gateway
định tuyến request đến đúng hệ thống.
"""

from __future__ import annotations

import logging
from typing import Dict, Any, List, Optional
from datetime import datetime

from ..contracts.system_contract import SystemContract


class ServiceRegistry:
    """Registry quản lý endpoint service."""

    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._services: Dict[str, Dict[str, Any]] = {}

    def register_from_contract(self, contract: SystemContract) -> bool:
        """Đăng ký service endpoint từ contract."""
        if not contract or not contract.id:
            return False
        port = contract.port
        endpoint = f"http://localhost:{port}" if port else None
        self._services[contract.id] = {
            "system_id": contract.id,
            "name": contract.name,
            "endpoint": endpoint,
            "port": port,
            "runtime_type": contract.runtime.type,
            "entry": contract.runtime.entry,
            "health_endpoint": contract.health.endpoint,
            "registered_at": datetime.now().isoformat(),
        }
        return True

    def unregister(self, system_id: str) -> bool:
        if system_id in self._services:
            del self._services[system_id]
            return True
        return False

    def get(self, system_id: str) -> Optional[Dict[str, Any]]:
        return self._services.get(system_id)

    def get_endpoint(self, system_id: str) -> Optional[str]:
        svc = self._services.get(system_id)
        return svc["endpoint"] if svc else None

    def get_all(self) -> List[Dict[str, Any]]:
        return list(self._services.values())

    def get_ids(self) -> List[str]:
        return list(self._services.keys())

    def count(self) -> int:
        return len(self._services)

    def summary(self) -> Dict[str, Any]:
        return {
            "total_services": self.count(),
            "with_endpoint": sum(1 for s in self._services.values() if s["endpoint"]),
            "timestamp": datetime.now().isoformat(),
        }
