"""
EVENTS API - API cho event bus

Tương ứng GET /api/hub/events
"""

from __future__ import annotations

import logging
from typing import Dict, Any, List, Optional


class EventsAPI:
    """API truy cập event bus."""

    def __init__(self, event_bus=None):
        self.logger = logging.getLogger(__name__)
        self.event_bus = event_bus

    def publish(self, event_type: str, payload: Dict[str, Any] = None,
                source: str = "HUB") -> Dict[str, Any]:
        """Phát hành sự kiện."""
        if not self.event_bus:
            return {"success": False, "error": "Event bus chưa sẵn sàng"}
        result = self.event_bus.publish(event_type, payload, source)
        return {"success": True, **result}

    def get_history(self, limit: int = 50) -> Dict[str, Any]:
        """Lấy lịch sử sự kiện."""
        if not self.event_bus:
            return {"success": False, "error": "Event bus chưa sẵn sàng"}
        return {"success": True, "events": self.event_bus.get_history(limit)}

    def get_summary(self) -> Dict[str, Any]:
        """Thống kê event bus."""
        if not self.event_bus:
            return {"success": False, "error": "Event bus chưa sẵn sàng"}
        return {"success": True, "summary": self.event_bus.summary()}
