"""Rate Limiter - Giới hạn tốc độ request cho API Gateway."""

from __future__ import annotations

import threading
import time
from collections import defaultdict, deque
from dataclasses import dataclass
from typing import DefaultDict, Deque, Dict

from api.constants import (
    DEFAULT_RATE_LIMIT,
    DEFAULT_WINDOW_SECONDS,
    RateLimitStrategy,
)
from api.exceptions import RateLimitExceededError


@dataclass
class RateLimitPolicy:
    """Chính sách giới hạn tốc độ."""

    limit: int = DEFAULT_RATE_LIMIT
    window_seconds: int = DEFAULT_WINDOW_SECONDS
    strategy: RateLimitStrategy = RateLimitStrategy.FIXED_WINDOW


class RateLimiter:
    """Theo dõi và giới hạn số request của client trong cửa sổ thời gian."""

    def __init__(self) -> None:
        self._windows: DefaultDict[str, Deque[float]] = defaultdict(deque)
        self._lock = threading.RLock()
        self._policy = RateLimitPolicy()

    def set_policy(self, policy: RateLimitPolicy) -> None:
        """Thiết lập chính sách giới hạn."""
        self._policy = policy

    def check(self, client_key: str) -> None:
        """Kiểm tra và ghi nhận request. Ném lỗi nếu vượt giới hạn."""
        now = time.monotonic()
        limit = self._policy.limit
        window = self._policy.window_seconds

        with self._lock:
            timestamps = self._windows[client_key]
            # Xóa các request đã hết hạn
            while timestamps and now - timestamps[0] > window:
                timestamps.popleft()

            if len(timestamps) >= limit:
                raise RateLimitExceededError(
                    "Rate limit exceeded",
                    details={
                        "client": client_key,
                        "limit": limit,
                        "window_seconds": window,
                    },
                )

            timestamps.append(now)

    def remaining(self, client_key: str) -> int:
        """Số request còn lại trong cửa sổ."""
        now = time.monotonic()
        with self._lock:
            timestamps = self._windows[client_key]
            while timestamps and now - timestamps[0] > self._policy.window_seconds:
                timestamps.popleft()
            return max(0, self._policy.limit - len(timestamps))


# Singleton
rate_limiter: RateLimiter = RateLimiter()
