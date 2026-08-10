"""
EVENT REGISTRY - Danh bạ sự kiện cho HUB Control Plane

Quản lý toàn bộ events mà các hệ thống đăng ký publish/subscribe.
Dùng làm nguồn dữ liệu cho Event Bus và khám phá sự kiện.
"""

from __future__ import annotations

import logging
from typing import Dict, Any, List, Set, Optional
from datetime import datetime

from ..contracts.system_contract import SystemContract


class EventRegistry:
    """Registry quản lý sự kiện."""

    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._events: Dict[str, Dict[str, Any]] = {}       # event_name -> meta
        self._publishers: Dict[str, Set[str]] = {}         # event_name -> set publishers
        self._subscribers: Dict[str, Set[str]] = {}        # event_name -> set subscribers

    def register_from_contract(self, contract: SystemContract) -> bool:
        """Đăng ký events từ contract."""
        if not contract or not contract.id:
            return False

        publish = contract.events.publish
        subscribe = contract.events.subscribe

        for evt in publish:
            self._register_event(evt, contract.id, publisher=True)
        for evt in subscribe:
            self._register_event(evt, contract.id, subscriber=True)

        return True

    def _register_event(self, event_name: str, system_id: str, publisher: bool = False, subscriber: bool = False):
        """Đăng ký một sự kiện cho hệ thống."""
        if event_name not in self._events:
            self._events[event_name] = {
                "name": event_name,
                "publishers": set(),
                "subscribers": set(),
                "registered_at": datetime.now().isoformat(),
            }
        if publisher:
            self._events[event_name]["publishers"].add(system_id)
        if subscriber:
            self._events[event_name]["subscribers"].add(system_id)

    def unregister_system(self, system_id: str):
        """Gỡ events của một hệ thống."""
        to_remove = []
        for name, meta in self._events.items():
            meta["publishers"].discard(system_id)
            meta["subscribers"].discard(system_id)
            if not meta["publishers"] and not meta["subscribers"]:
                to_remove.append(name)
        for name in to_remove:
            del self._events[name]

    def get_all(self) -> List[str]:
        return list(self._events.keys())

    def get_by_system(self, system_id: str) -> Dict[str, List[str]]:
        """Lấy events publish/subscribe của một hệ thống."""
        publish = [n for n, m in self._events.items() if system_id in m["publishers"]]
        subscribe = [n for n, m in self._events.items() if system_id in m["subscribers"]]
        return {"publish": publish, "subscribe": subscribe}

    def get_publishers(self, event_name: str) -> List[str]:
        meta = self._events.get(event_name)
        return list(meta["publishers"]) if meta else []

    def get_subscribers(self, event_name: str) -> List[str]:
        meta = self._events.get(event_name)
        return list(meta["subscribers"]) if meta else []

    def has(self, event_name: str) -> bool:
        return event_name in self._events

    def count(self) -> int:
        return len(self._events)

    def summary(self) -> Dict[str, Any]:
        return {
            "total_events": self.count(),
            "events": list(self._events.keys()),
            "timestamp": datetime.now().isoformat(),
        }