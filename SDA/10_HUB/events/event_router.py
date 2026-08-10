"""
EVENT ROUTER - Điều hướng sự kiện trong HUB Control Plane

EventRouter quản lý quy tắc routing: dựa trên event_type, route
sự kiện tới các handler/thành phần đã đăng ký routing rule.
Hỗ trợ wildcard, publish/subscribe theo category, và audit trail.
"""

from __future__ import annotations

import logging
import fnmatch
from typing import Dict, Any, List, Callable, Set, Optional
from datetime import datetime

from ..constants import ALL_EVENT_TYPES


class EventRouter:
    """Điều hướng sự kiện tới các handler dựa trên routing rules."""

    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._routes: Dict[str, List[Dict[str, Any]]] = {}  # pattern -> [route]
        self._fallback: List[Dict[str, Any]] = []           # fallback handlers
        self._history: List[Dict[str, Any]] = []

    def add_route(self, pattern: str, handler: Callable,
                  description: str = "", priority: int = 0) -> bool:
        """Đăng ký route: pattern (có thể wildcard) -> handler."""
        if not callable(handler):
            self.logger.error(f"Handler for '{pattern}' not callable")
            return False
        route = {
            "pattern": pattern,
            "handler": handler,
            "description": description,
            "priority": priority,
            "registered_at": datetime.now().isoformat(),
        }
        self._routes.setdefault(pattern, []).append(route)
        self.logger.info(f"Route added: {pattern} (priority={priority})")
        return True

    def add_fallback(self, handler: Callable, description: str = "") -> bool:
        """Đăng ký handler fallback (chạy khi không khớp route nào)."""
        if not callable(handler):
            return False
        self._fallback.append({
            "handler": handler, "description": description,
            "registered_at": datetime.now().isoformat(),
        })
        return True

    def route(self, event: Dict[str, Any]) -> Dict[str, Any]:
        """Điều hướng một sự kiện tới các handler khớp."""
        event_type = event.get("type", "UNKNOWN")
        matched_routes = self._match(event_type)

        results = []
        for route in sorted(matched_routes, key=lambda r: r["priority"], reverse=True):
            try:
                result = route["handler"](event)
                results.append({"pattern": route["pattern"], "success": True, "result": result})
            except Exception as e:
                self.logger.error(f"Handler error for '{event_type}': {e}")
                results.append({"pattern": route["pattern"], "success": False, "error": str(e)})

        # Fallback nếu không có route nào khớp
        if not matched_routes:
            for fb in self._fallback:
                try:
                    result = fb["handler"](event)
                    results.append({"pattern": "*fallback*", "success": True, "result": result})
                except Exception as e:
                    results.append({"pattern": "*fallback*", "success": False, "error": str(e)})

        self._history.append({
            "event_type": event_type,
            "matched": len(matched_routes),
            "handled": len(results),
            "timestamp": datetime.now().isoformat(),
        })

        return {
            "event_type": event_type,
            "matched_routes": len(matched_routes),
            "handled": len(results),
            "results": results,
        }

    def _match(self, event_type: str) -> List[Dict[str, Any]]:
        """Tìm các route khớp event_type (hỗ trợ wildcard)."""
        matched = []
        for pattern, routes in self._routes.items():
            if fnmatch.fnmatch(event_type, pattern) or pattern == event_type:
                matched.extend(routes)
        return matched

    def remove_route(self, pattern: str) -> bool:
        if pattern in self._routes:
            del self._routes[pattern]
            return True
        return False

    def get_routes(self) -> List[Dict[str, Any]]:
        return [
            {"pattern": p, "description": r["description"], "priority": r["priority"]}
            for p, routes in self._routes.items() for r in routes
        ]

    def get_known_event_types(self) -> List[str]:
        return list(ALL_EVENT_TYPES)

    def route_count(self) -> int:
        return sum(len(r) for r in self._routes.values())

    def summary(self) -> Dict[str, Any]:
        return {
            "routes": self.route_count(),
            "patterns": len(self._routes),
            "fallbacks": len(self._fallback),
            "routed_events": len(self._history),
            "known_event_types": len(ALL_EVENT_TYPES),
            "timestamp": datetime.now().isoformat(),
        }
