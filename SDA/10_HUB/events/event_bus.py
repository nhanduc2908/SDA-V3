"""
EVENT BUS - Event bus cho SDA Control Plane

LocalEventBus triển khai ban đầu bằng in-memory. Có thể nâng cấp
lên Redis Streams / Kafka khi cần scale lớn. Interface (publish,
subscribe) giữ nguyên để không phá vỡ integration.
"""

from __future__ import annotations

import logging
import uuid
import threading
from copy import deepcopy
from typing import Dict, Any, List, Callable, Optional
from datetime import datetime
from collections import defaultdict, deque


class EventBus:
    """Interface chuẩn của event bus."""

    def publish(self, event_type: str, payload: Dict[str, Any] = None,
                source: str = "HUB") -> Dict[str, Any]:
        raise NotImplementedError

    def subscribe(self, event_type: str, callback: Callable) -> str:
        raise NotImplementedError

    def unsubscribe(self, subscription_id: str) -> bool:
        raise NotImplementedError


class LocalEventBus(EventBus):
    """Event bus in-memory dùng cho phase đầu."""

    def __init__(self, max_history: int = 10000):
        if max_history < 1:
            raise ValueError("max_history must be positive")
        self.logger = logging.getLogger(__name__)
        self._subscribers: Dict[str, Dict[str, Callable]] = defaultdict(dict)
        self._history = deque(maxlen=max_history)
        self._max_history = max_history
        self._published = 0
        self._dropped = 0
        self._lock = threading.RLock()

    def publish(self, event_type: str, payload: Dict[str, Any] = None,
                source: str = "HUB") -> Dict[str, Any]:
        """Phát hành sự kiện tới các subscriber."""
        if not isinstance(event_type, str) or not event_type.strip():
            raise ValueError("event_type must be a non-empty string")
        payload = deepcopy(payload or {})
        event = {
            "id": str(uuid.uuid4())[:8],
            "type": event_type,
            "payload": payload,
            "source": source,
            "timestamp": datetime.now().isoformat(),
        }
        with self._lock:
            if len(self._history) == self._max_history:
                self._dropped += 1
            self._history.append(deepcopy(event))
            self._published += 1
            callbacks = list(self._subscribers.get(event_type, {}).values())
            callbacks += list(self._subscribers.get("*", {}).values())

        delivered = 0
        failed = 0
        # Dùng snapshot để subscriber có thể subscribe/unsubscribe trong callback.
        for callback in callbacks:
            try:
                callback(deepcopy(event))
                delivered += 1
            except Exception as e:
                failed += 1
                self.logger.error(f"Subscriber error for {event_type}: {e}")

        self.logger.info(f"Event published: {event_type} (delivered={delivered})")
        return {
            "id": event["id"],
            "type": event_type,
            "delivered": delivered,
            "failed": failed,
            "total_subscribers": len(callbacks),
            "timestamp": event["timestamp"],
        }

    def subscribe(self, event_type: str, callback: Callable) -> str:
        """Đăng ký subscriber. Trả về subscription_id."""
        if not isinstance(event_type, str) or not event_type.strip():
            raise ValueError("event_type must be a non-empty string")
        if not callable(callback):
            raise TypeError("callback must be callable")
        sub_id = str(uuid.uuid4())[:8]
        with self._lock:
            self._subscribers[event_type][sub_id] = callback
        self.logger.info(f"Subscribed to {event_type}: {sub_id}")
        return sub_id

    def unsubscribe(self, subscription_id: str) -> bool:
        """Hủy đăng ký theo subscription_id."""
        with self._lock:
            for event_type, subs in self._subscribers.items():
                if subscription_id in subs:
                    del subs[subscription_id]
                    return True
        return False

    def get_history(self, limit: int = 50) -> List[Dict[str, Any]]:
        if limit <= 0:
            return []
        with self._lock:
            return deepcopy(list(self._history)[-limit:])

    def get_subscriber_count(self, event_type: str = None) -> int:
        with self._lock:
            if event_type:
                return len(self._subscribers.get(event_type, {}))
            return sum(len(s) for s in self._subscribers.values())

    def summary(self) -> Dict[str, Any]:
        with self._lock:
            total_events = len(self._history)
            published = self._published
            dropped = self._dropped
            event_types = list(self._subscribers.keys())
        return {
            "total_events": total_events,
            "published": published,
            "dropped_from_history": dropped,
            "max_history": self._max_history,
            "total_subscribers": self.get_subscriber_count(),
            "event_types": event_types,
            "timestamp": datetime.now().isoformat(),
        }
