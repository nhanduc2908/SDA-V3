# ============================================================
# 35_CACHE - Cache System Service
# Quản lý bộ nhớ đệm (Redis-like), TTL, LRU eviction
# ============================================================

from __future__ import annotations

import time
import threading
from datetime import datetime
from typing import Dict, Any, List, Optional


class CacheEntry:
    """Model entry trong bộ nhớ đệm."""

    def __init__(self, key: str, value: Any, ttl: int = 0):
        self.key = key
        self.value = value
        self.ttl = ttl  # seconds, 0 = no expiry
        self.created_at = datetime.now().isoformat()
        self.last_access = time.time()
        self.access_count = 0

    def is_expired(self) -> bool:
        """Kiểm tra entry đã hết hạn chưa."""
        if self.ttl <= 0:
            return False
        created = self._parse_ts(self.created_at)
        return (time.time() - created) > self.ttl

    @staticmethod
    def _parse_ts(ts: str) -> float:
        try:
            return datetime.fromisoformat(ts).timestamp()
        except ValueError:
            return time.time()


class CacheService:
    """Dịch vụ bộ nhớ đệm trong bộ (in-memory)."""

    def __init__(self, config: Dict = None):
        self.config = config or {
            "max_entries": 1000,
            "default_ttl": 300,
            "eviction_policy": "lru",  # lru / fifo / ttl
        }
        self._cache: Dict[str, CacheEntry] = {}
        self._max_entries = self.config.get("max_entries", 1000)
        self._lock = threading.Lock()

    def set(self, key: str, value: Any, ttl: int = None) -> bool:
        """Ghi dữ liệu vào cache."""
        ttl = ttl if ttl is not None else self.config.get("default_ttl", 300)
        with self._lock:
            self._evict_if_needed()
            self._cache[key] = CacheEntry(key, value, ttl)
        return True

    def get(self, key: str, default=None) -> Any:
        """Đọc dữ liệu từ cache."""
        with self._lock:
            entry = self._cache.get(key)
            if not entry or entry.is_expired():
                self._cache.pop(key, None)
                return default
            entry.last_access = time.time()
            entry.access_count += 1
            return entry.value

    def delete(self, key: str) -> bool:
        """Xóa dữ liệu khỏi cache."""
        with self._lock:
            return self._cache.pop(key, None) is not None

    def exists(self, key: str) -> bool:
        """Kiểm tra key tồn tại và chưa hết hạn."""
        with self._lock:
            entry = self._cache.get(key)
            if not entry:
                return False
            if entry.is_expired():
                self._cache.pop(key, None)
                return False
            return True

    def clear(self) -> int:
        """Xóa toàn bộ cache, trả về số entry đã xóa."""
        with self._lock:
            count = len(self._cache)
            self._cache.clear()
            return count

    def keys_with_prefix(self, prefix: str) -> List[str]:
        """Lấy các key bắt đầu bằng prefix."""
        with self._lock:
            return [k for k in self._cache if k.startswith(prefix)]

    def get_or_set(self, key: str, factory, ttl: int = None):
        """Lấy giá trị, nếu chưa có thì tính toán và lưu."""
        value = self.get(key)
        if value is not None:
            return value
        value = factory()
        self.set(key, value, ttl)
        return value

    def _evict_if_needed(self):
        """Loại bỏ entry khi vượt max (LRU)."""
        while len(self._cache) >= self._max_entries:
            if not self._cache:
                break
            # Tìm entry LRU (last_access nhỏ nhất)
            lru_key = min(self._cache, key=lambda k: self._cache[k].last_access)
            self._cache.pop(lru_key, None)

    def get_stats(self) -> Dict:
        """Lấy thống kê."""
        with self._lock:
            total = len(self._cache)
            hits = sum(e.access_count for e in self._cache.values())
            return {
                "entries": total,
                "max_entries": self._max_entries,
                "hit_count": hits,
                "utilization": round(total / self._max_entries * 100, 1) if self._max_entries else 0,
            }
