# ============================================================
# 52_EMS - Event Management System Service
# Quản lý event bus, routing, replay, dead-letter
# ============================================================
from __future__ import annotations

import uuid
from datetime import datetime
from typing import Dict, Any, List, Optional


class ManagedEvent:
    """Model sự kiện được quản lý."""

    def __init__(self, event_type: str, payload: Dict[str, Any],
                 source: str = "unknown"):
        self.event_id = str(uuid.uuid4())[:12]
        self.event_type = event_type
        self.payload = payload
        self.source = source
        self.status = "queued"  # queued / delivered / failed / dead_letter
        self.created_at = datetime.now().isoformat()
        self.delivered_at: Optional[str] = None
        self.retry_count = 0


class EventManagementService:
    """Dịch vụ quản lý sự kiện (EMS)."""

    def __init__(self):
        self._events: Dict[str, ManagedEvent] = {}
        self._routes: List[Dict[str, Any]] = []
        self._dead_letters: List[Dict[str, Any]] = []

    def publish(self, event_type: str, payload: Dict[str, Any],
                source: str = "unknown") -> ManagedEvent:
        """Phát hành sự kiện."""
        event = ManagedEvent(event_type, payload, source)
        self._events[event.event_id] = event
        return event

    def add_route(self, event_type: str, target: str,
                  transform: str = "identity") -> bool:
        """Thêm route định tuyến sự kiện."""
        self._routes.append({
            "route_id": str(uuid.uuid4())[:12],
            "event_type": event_type,
            "target": target,
            "transform": transform,
            "created_at": datetime.now().isoformat(),
        })
        return True

    def route_event(self, event_id: str) -> Dict[str, Any]:
        """Định tuyến sự kiện."""
        event = self._events.get(event_id)
        if not event:
            return {"success": False, "error": "Event not found"}
        targets = [r["target"] for r in self._routes if r["event_type"] == event.event_type]
        event.status = "delivered"
        event.delivered_at = datetime.now().isoformat()
        return {"success": True, "event_id": event_id, "targets": targets}

    def replay(self, event_id: str) -> bool:
        """Phát lại sự kiện."""
        event = self._events.get(event_id)
        if event:
            event.retry_count += 1
            event.status = "queued" if event.retry_count < 3 else "failed"
            return True
        return False

    def fail_event(self, event_id: str) -> bool:
        """Đưa sự kiện vào dead-letter."""
        event = self._events.get(event_id)
        if event:
            event.status = "dead_letter"
            self._dead_letters.append(event.to_dict() if hasattr(event, "to_dict") else {
                "event_id": event.event_id,
                "event_type": event.event_type,
                "source": event.source,
                "created_at": event.created_at,
            })
            return True
        return False

    def get_dead_letters(self) -> List[Dict[str, Any]]:
        """Lấy danh sách dead-letter."""
        return self._dead_letters

    def get_stats(self) -> Dict[str, Any]:
        events = self._events.values()
        return {
            "system": "EMS",
            "status": "healthy",
            "total_events": len(events),
            "delivered": sum(1 for e in events if e.status == "delivered"),
            "queued": sum(1 for e in events if e.status == "queued"),
            "failed": sum(1 for e in events if e.status == "failed"),
            "dead_letters": len(self._dead_letters),
            "routes": len(self._routes),
            "timestamp": datetime.now().isoformat(),
        }

    def health_check(self) -> Dict[str, Any]:
        return {
            "status": "healthy",
            "system": "EMS",
            "timestamp": datetime.now().isoformat(),
        }
