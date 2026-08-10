"""Event Bus - Cơ chế truyền thông nội bộ giữa các module trong SDA."""

from __future__ import annotations

import asyncio
import threading
import uuid
from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Awaitable, Callable, Dict, List, Optional, Set, Union

from core.constants import EVENT_TIMEOUT
from core.exceptions import EventBusError

# Kiểu handler: có thể là hàm đồng bộ hoặc bất đồng bộ
EventHandler = Union[Callable[[Dict[str, Any]], None], Callable[[Dict[str, Any]], Awaitable[None]]]


@dataclass
class Event:
    """Một sự kiện trên event bus."""

    name: str
    data: Dict[str, Any] = field(default_factory=dict)
    event_id: str = field(default_factory=lambda: uuid.uuid4().hex)
    timestamp: str = field(default_factory=lambda: datetime.utcnow().isoformat())
    source: str = "core"


class EventBus:
    """Hệ thống event bus nội bộ.

    Cho phép các module publish sự kiện và subscribe lắng nghe.
    Hỗ trợ cả handler đồng bộ và bất đồng bộ.
    """

    def __init__(self) -> None:
        self._subscribers: Dict[str, Set[EventHandler]] = {}
        self._lock = threading.RLock()
        self._loop: Optional[asyncio.AbstractEventLoop] = None

    def subscribe(self, event_name: str, handler: EventHandler) -> None:
        """Đăng ký lắng nghe một loại sự kiện."""
        with self._lock:
            self._subscribers.setdefault(event_name, set()).add(handler)

    def unsubscribe(self, event_name: str, handler: EventHandler) -> None:
        """Hủy đăng ký lắng nghe."""
        with self._lock:
            if event_name in self._subscribers:
                self._subscribers[event_name].discard(handler)

    def publish(self, event: Event) -> None:
        """Phát sự kiện đồng bộ (gọi handler trực tiếp)."""
        for handler in self._get_handlers(event.name):
            try:
                result = handler(event.data)
                if asyncio.iscoroutine(result):
                    if self._loop and self._loop.is_running():
                        self._loop.create_task(result)
                    else:
                        asyncio.run(result)
            except Exception as exc:
                raise EventBusError(
                    f"Handler failed for event {event.name}: {exc}"
                ) from exc

    async def async_publish(self, event: Event) -> None:
        """Phát sự kiện bất đồng bộ, await tất cả handler."""
        for handler in self._get_handlers(event.name):
            try:
                result = handler(event.data)
                if asyncio.iscoroutine(result):
                    await result
            except Exception as exc:
                raise EventBusError(
                    f"Handler failed for event {event.name}: {exc}"
                ) from exc

    async def publish_async(self, event: Event) -> None:
        """Alias cho async_publish (tương thích)."""
        await self.async_publish(event)

    def publish_wait(self, event: Event, timeout: float = EVENT_TIMEOUT) -> None:
        """Phát sự kiện và chờ hoàn thành với timeout (chỉ async handler)."""
        asyncio.run(asyncio.wait_for(self.async_publish(event), timeout=timeout))

    def _get_handlers(self, event_name: str) -> List[EventHandler]:
        with self._lock:
            return list(self._subscribers.get(event_name, set()))

    def set_event_loop(self, loop: asyncio.AbstractEventLoop) -> None:
        """Đặt event loop cho việc chạy async handler."""
        self._loop = loop

    def subscriber_count(self, event_name: str) -> int:
        """Đếm số subscriber của một sự kiện."""
        return len(self._subscribers.get(event_name, set()))

    def registered_events(self) -> List[str]:
        """Danh sách các sự kiện đã có subscriber."""
        with self._lock:
            return list(self._subscribers.keys())


# Subscriber alias (tương thích với naming)
EventSubscriber = EventBus


class EventBusSingleton:
    """Singleton cho EventBus dùng toàn hệ thống."""

    _instance: Optional[EventBus] = None
    _lock = threading.Lock()

    @classmethod
    def instance(cls) -> EventBus:
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = EventBus()
        return cls._instance


# Instance dùng chung
event_bus: EventBus = EventBusSingleton.instance()

