"""
HEALTH CHECKER - Kiểm tra sức khỏe hệ thống cho HUB Control Plane

Có 4 trạng thái sức khỏe:
- ONLINE
- DEGRADED
- OFFLINE
- UNKNOWN

Sức khỏe không chỉ để giám sát mà còn dùng để lọc navigation/sidebar.
"""

from __future__ import annotations

import socket
import logging
import threading
from copy import deepcopy
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Dict, Any, List, Optional
from datetime import datetime

from ..contracts.system_contract import SystemContract


class HealthRegistry:
    """Lưu trạng thái sức khỏe của từng hệ thống."""

    def __init__(self):
        self._health: Dict[str, Dict[str, Any]] = {}
        self._lock = threading.RLock()

    def set(self, system_id: str, status: str, detail: Dict[str, Any] = None):
        with self._lock:
            self._health[system_id] = {
                "status": status,
                "checked_at": datetime.now().isoformat(),
                **(detail or {}),
            }

    def get(self, system_id: str) -> Optional[Dict[str, Any]]:
        with self._lock:
            entry = self._health.get(system_id)
            return deepcopy(entry) if entry else None

    def get_all(self) -> Dict[str, Dict[str, Any]]:
        with self._lock:
            return deepcopy(self._health)

    def get_status(self, system_id: str) -> str:
        with self._lock:
            entry = self._health.get(system_id)
        return entry["status"] if entry else "unknown"

    def summary(self) -> Dict[str, Any]:
        with self._lock:
            entries = list(self._health.values())
        counts = {}
        for entry in entries:
            st = entry["status"]
            counts[st] = counts.get(st, 0) + 1
        return {
            "statuses": counts,
            "total_checked": len(entries),
            "timestamp": datetime.now().isoformat(),
        }


class HealthChecker:
    """Kiểm tra sức khỏe hệ thống."""

    def __init__(self, max_workers: int = 8):
        self.logger = logging.getLogger(__name__)
        self.registry = HealthRegistry()
        self.root: Optional[Path] = None
        self.max_workers = max(1, int(max_workers))

    def _check_port(self, port: int, timeout: float = 0.3) -> bool:
        """Kiểm tra cổng mở."""
        if not port or port <= 0:
            return False
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                sock.settimeout(timeout)
                return sock.connect_ex(("127.0.0.1", port)) == 0
        except Exception:
            return False

    def _check_path(self, contract: SystemContract) -> bool:
        """Kiểm tra thư mục hệ thống tồn tại."""
        if self.root is None or not contract.path:
            return True
        path = self.root / contract.path
        return path.exists()

    def check_system(self, contract: SystemContract) -> Dict[str, Any]:
        """Kiểm tra sức khỏe một hệ thống."""
        port_ok = self._check_port(contract.port) if contract.port else None
        path_ok = self._check_path(contract)

        checks = {
            "port_open": port_ok,
            "dir_exists": path_ok,
        }

        # Xác định trạng thái
        if contract.port and not port_ok:
            # Có khai báo port nhưng không mở
            if path_ok:
                status = "degraded"
            else:
                status = "offline"
        elif not contract.port and not path_ok:
            status = "offline"
        elif not contract.port and path_ok:
            status = "online"
        else:
            status = "online"

        result = {
            "system": contract.id,
            "name": contract.name,
            "status": status,
            "version": contract.version,
            "checks": checks,
            "checked_at": datetime.now().isoformat(),
        }

        self.registry.set(contract.id, status, {"name": contract.name})
        return result

    def check_all(self, contracts: List[SystemContract]) -> Dict[str, Any]:
        """Kiểm tra toàn bộ hệ thống."""
        if len(contracts) < 2:
            results = [self.check_system(c) for c in contracts]
        else:
            workers = min(self.max_workers, len(contracts))
            with ThreadPoolExecutor(max_workers=workers, thread_name_prefix="hub-health") as pool:
                results = list(pool.map(self.check_system, contracts))
        summary = self.registry.summary()
        return {
            "results": results,
            "summary": summary,
            "checked_systems": len(results),
            "timestamp": datetime.now().isoformat(),
        }

    def get_status(self, system_id: str) -> str:
        return self.registry.get_status(system_id)
