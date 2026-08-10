"""
HEALTH SCHEDULER - Lập lịch kiểm tra sức khỏe tự động

Chạy định kỳ kiểm tra sức khỏe các hệ thống, cập nhật registry,
phát hiện trạng thái thay đổi để HUB điều phối.
"""

from __future__ import annotations

import logging
import threading
from typing import Dict, Any, List, Optional, Callable
from datetime import datetime

from ..contracts.system_contract import SystemContract
from .health_checker import HealthChecker
from .health_status import HealthStatus


class HealthScheduler:
    """Lập lịch kiểm tra sức khỏe hệ thống định kỳ."""

    def __init__(self, checker: Optional[HealthChecker] = None, interval: int = 10):
        self.logger = logging.getLogger(__name__)
        self.checker = checker or HealthChecker()
        self.interval = interval
        self._running = False
        self._thread: Optional[threading.Thread] = None
        self._stop_event = threading.Event()
        self._on_change: Optional[Callable[[str, str, str], None]] = None
        self._last_status: Dict[str, str] = {}

    def set_on_change(self, callback: Callable[[str, str, str], None]):
        """Đăng ký callback khi trạng thái thay đổi (system, old, new)."""
        self._on_change = callback

    def run_once(self, contracts: List[SystemContract]) -> Dict[str, Any]:
        """Chạy một vòng kiểm tra sức khỏe."""
        result = self.checker.check_all(contracts)
        for entry in result.get("results", []):
            sid = entry["system"]
            new = entry["status"]
            old = self._last_status.get(sid)
            if old != new:
                if self._on_change and old is not None:
                    self._on_change(sid, old, new)
                self._last_status[sid] = new
        return result

    def start(self, contracts: List[SystemContract], daemon: bool = True):
        """Bắt đầu vòng lặp kiểm tra định kỳ (thread nền)."""
        if self._running:
            return
        self._running = True
        self._stop_event.clear()

        def _loop():
            while not self._stop_event.is_set():
                try:
                    self.run_once(contracts)
                except Exception as e:
                    self.logger.error(f"Health scheduler error: {e}")
                if self._stop_event.wait(max(0.01, self.interval)):
                    break
            self._running = False

        self._thread = threading.Thread(target=_loop, daemon=daemon)
        self._thread.start()
        self.logger.info("Health scheduler started")

    def stop(self) -> bool:
        """Dừng vòng lặp kiểm tra."""
        self._running = False
        self._stop_event.set()
        if self._thread and self._thread.is_alive():
            self._thread.join(timeout=2)
        stopped = not (self._thread and self._thread.is_alive())
        self.logger.info("Health scheduler stopped")
        return stopped

    def is_running(self) -> bool:
        return bool(self._running and self._thread and self._thread.is_alive())

    def summary(self) -> Dict[str, Any]:
        return self.checker.registry.summary()
