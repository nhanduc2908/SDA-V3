"""
EVENT HANDLER - Xử lý sự kiện trong HUB Control Plane

EventHandler là lớp cơ sở / quản lý handlers. Cung cấp cơ chế
đăng ký handler theo event_type, cho phép hệ thống subscribe
theo một tập event types và xử lý thống nhất.
"""

from __future__ import annotations

import logging
from typing import Dict, Any, List, Callable, Optional
from datetime import datetime


class EventHandler:
    """Quản lý và thực thi các handler sự kiện."""

    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._handlers: Dict[str, List[Callable]] = {}   # event_type -> [callbacks]
        self._handled: List[Dict[str, Any]] = []

    def register(self, event_type: str, callback: Callable) -> str:
        """Đăng ký handler cho một event type."""
        if not callable(callback):
            return ""
        self._handlers.setdefault(event_type, []).append(callback)
        registration_id = f"{event_type}_{len(self._handlers[event_type])}"
        self.logger.info(f"Handler registered for {event_type}: {registration_id}")
        return registration_id

    def dispatch(self, event: Dict[str, Any]) -> Dict[str, Any]:
        """Phân phối sự kiện tới các handler đã đăng ký."""
        event_type = event.get("type", "UNKNOWN")
        callbacks = self._handlers.get(event_type, [])
        results = []

        for callback in callbacks:
            try:
                result = callback(event)
                results.append({"success": True, "result": result})
            except Exception as e:
                self.logger.error(f"Handler error for {event_type}: {e}")
                results.append({"success": False, "error": str(e)})

        self._handled.append({
            "event_type": event_type,
            "handlers_run": len(callbacks),
            "success_count": sum(1 for r in results if r["success"]),
            "timestamp": datetime.now().isoformat(),
        })

        return {
            "event_type": event_type,
            "handlers_run": len(callbacks),
            "success_count": sum(1 for r in results if r["success"]),
            "results": results,
        }

    def unregister(self, event_type: str, registration_id: str = "") -> bool:
        """Gỡ handler. Nếu không có registration_id, gỡ toàn bộ event_type."""
        if event_type not in self._handlers:
            return False
        if not registration_id:
            del self._handlers[event_type]
            return True
        # Xóa theo index (registration_id format: f"{event_type}_{i}")
        try:
            idx = int(registration_id.rsplit("_", 1)[1]) - 1
            del self._handlers[event_type][idx]
            return True
        except (ValueError, IndexError):
            return False

    def get_registered_types(self) -> List[str]:
        return list(self._handlers.keys())

    def handler_count(self) -> int:
        return sum(len(h) for h in self._handlers.values())

    def handled_count(self) -> int:
        return len(self._handled)

    def summary(self) -> Dict[str, Any]:
        return {
            "event_types": len(self._handlers),
            "handlers": self.handler_count(),
            "handled_events": self.handled_count(),
            "registered_types": self.get_registered_types(),
            "timestamp": datetime.now().isoformat(),
        }
