"""
EVENT STORE - Lưu trữ sự kiện cho HUB Control Plane

EventStore lưu trữ lịch sử sự kiện, hỗ trợ truy vấn theo
event_type, source, khoảng thời gian, và thống kê. Dùng cho
audit trail, replay, và phân tích.
"""

from __future__ import annotations

import logging
import json
import uuid
import threading
from copy import deepcopy
from pathlib import Path
from typing import Dict, Any, List, Optional
from datetime import datetime


class EventStore:
    """Lưu trữ và truy vấn lịch sử sự kiện."""

    def __init__(self, db_path: Optional[Path] = None, max_events: int = 10000):
        if max_events < 1:
            raise ValueError("max_events must be positive")
        self.logger = logging.getLogger(__name__)
        self._events: List[Dict[str, Any]] = []
        self._db_path = Path(db_path) if db_path else None
        self._max_events = max_events
        self._dropped = 0
        self._lock = threading.RLock()

    def save(self, event: Dict[str, Any]) -> Dict[str, Any]:
        """Lưu một sự kiện."""
        record = {
            "id": event.get("id", str(uuid.uuid4())[:8]),
            "type": event.get("type", "UNKNOWN"),
            "source": event.get("source", "HUB"),
            "payload": deepcopy(event.get("payload", {})),
            "timestamp": event.get("timestamp", datetime.now().isoformat()),
            "stored_at": datetime.now().isoformat(),
        }
        with self._lock:
            self._events.append(record)
            overflow = len(self._events) - self._max_events
            if overflow > 0:
                del self._events[:overflow]
                self._dropped += overflow
        self.logger.info(f"Event stored: {record['type']} ({record['id']})")
        return deepcopy(record)

    def query(self, event_type: Optional[str] = None,
              source: Optional[str] = None,
              limit: int = 100) -> List[Dict[str, Any]]:
        """Truy vấn sự kiện theo tiêu chí."""
        with self._lock:
            results = deepcopy(self._events)
        if event_type:
            results = [e for e in results if e["type"] == event_type]
        if source:
            results = [e for e in results if e["source"] == source]
        return results[-limit:]

    def get(self, event_id: str) -> Optional[Dict[str, Any]]:
        with self._lock:
            for e in self._events:
                if e["id"] == event_id:
                    return deepcopy(e)
        return None

    def count(self) -> int:
        with self._lock:
            return len(self._events)

    def get_types(self) -> List[str]:
        """Danh sách các event type đã lưu."""
        with self._lock:
            seen = {e["type"] for e in self._events}
        return sorted(seen)

    def get_by_time_range(self, start: str, end: str) -> List[Dict[str, Any]]:
        """Lấy sự kiện trong khoảng thời gian (ISO string)."""
        with self._lock:
            return deepcopy([e for e in self._events if start <= e["timestamp"] <= end])

    def clear(self) -> int:
        with self._lock:
            count = len(self._events)
            self._events.clear()
        return count

    def persist(self, path: Optional[Path] = None) -> bool:
        """Lưu sự kiện ra file JSON."""
        target = path or self._db_path
        if not target:
            return False
        target = Path(target)
        temporary = target.with_suffix(target.suffix + ".tmp")
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            with self._lock:
                snapshot = deepcopy(self._events)
            with open(temporary, "w", encoding="utf-8") as f:
                json.dump(snapshot, f, ensure_ascii=False, indent=2)
                f.flush()
            temporary.replace(target)
            return True
        except Exception as e:
            try:
                temporary.unlink(missing_ok=True)
            except OSError:
                pass
            self.logger.error(f"Persist failed: {e}")
            return False

    def load(self, path: Optional[Path] = None) -> int:
        """Nạp sự kiện từ file JSON."""
        target = path or self._db_path
        if not target or not target.exists():
            return 0
        try:
            with open(target, "r", encoding="utf-8") as f:
                data = json.load(f)
            if not isinstance(data, list) or not all(isinstance(item, dict) for item in data):
                raise ValueError("event store must contain a list of objects")
            bounded = deepcopy(data[-self._max_events:])
            with self._lock:
                self._events = bounded
                self._dropped += max(0, len(data) - len(bounded))
            return len(bounded)
        except Exception as e:
            self.logger.error(f"Load failed: {e}")
            return 0

    def summary(self) -> Dict[str, Any]:
        return {
            "total_events": self.count(),
            "max_events": self._max_events,
            "dropped": self._dropped,
            "event_types": len(self.get_types()),
            "types": self.get_types()[:20],
            "timestamp": datetime.now().isoformat(),
        }
