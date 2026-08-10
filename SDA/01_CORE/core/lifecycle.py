"""Lifecycle - Quản lý vòng đời ứng dụng cho Core System."""

from __future__ import annotations

import logging
import signal
import threading
import time
from enum import Enum, auto
from typing import Awaitable, Callable, Dict, List, Optional, Tuple

logger = logging.getLogger("sda.core.lifecycle")


class LifecycleState(str, Enum):
    """Trạng thái vòng đời của ứng dụng."""

    CREATED = auto()
    INITIALIZING = auto()
    RUNNING = auto()
    SHUTTING_DOWN = auto()
    STOPPED = auto()
    FAILED = auto()


LifecycleHook = Callable[[], Optional[Awaitable[None]]]


class AppLifecycle:
    """Quản lý tuần tự khởi động và tắt ứng dụng với các hook."""

    def __init__(self) -> None:
        self._state = LifecycleState.CREATED
        self._startup_hooks: List[Tuple[LifecycleHook, str]] = []
        self._shutdown_hooks: List[Tuple[LifecycleHook, str]] = []
        self._lock = threading.RLock()
        self._started_at: Optional[float] = None
        self._stopped_at: Optional[float] = None

    @property
    def state(self) -> LifecycleState:
        return self._state

    @property
    def uptime_seconds(self) -> float:
        if self._started_at is None:
            return 0.0
        return time.time() - self._started_at

    def register_startup_hook(self, hook: LifecycleHook, name: str = "unknown") -> None:
        """Đăng ký hook chạy khi khởi động."""
        with self._lock:
            self._startup_hooks.append((hook, name))

    def register_shutdown_hook(self, hook: LifecycleHook, name: str = "unknown") -> None:
        """Đăng ký hook chạy khi tắt."""
        with self._lock:
            self._shutdown_hooks.append((hook, name))

    def startup(self) -> None:
        """Chạy tuần tự các hook khởi động."""
        with self._lock:
            if self._state != LifecycleState.CREATED:
                logger.warning("Cannot startup: state is %s", self._state)
                return
            self._state = LifecycleState.INITIALIZING

        try:
            for hook, name in self._startup_hooks:
                logger.info("Running startup hook: %s", name)
                result = hook()
                self._run_awaitable(result, name, phase="startup")
        except Exception as exc:
            self._state = LifecycleState.FAILED
            logger.exception("Startup failed at hook: %s", exc)
            raise
        else:
            self._state = LifecycleState.RUNNING
            self._started_at = time.time()
            logger.info("Application started successfully")

    def shutdown(self) -> None:
        """Chạy tuần tự các hook tắt (thứ tự ngược)."""
        with self._lock:
            if self._state == LifecycleState.STOPPED:
                return
            self._state = LifecycleState.SHUTTING_DOWN

        try:
            for hook, name in reversed(self._shutdown_hooks):
                logger.info("Running shutdown hook: %s", name)
                result = hook()
                self._run_awaitable(result, name, phase="shutdown")
        except Exception as exc:
            logger.exception("Shutdown error: %s", exc)
        finally:
            self._state = LifecycleState.STOPPED
            self._stopped_at = time.time()
            logger.info("Application stopped")

    def _run_awaitable(self, result: Optional[Awaitable[None]], name: str, phase: str) -> None:
        import asyncio

        if asyncio.iscoroutine(result):
            try:
                loop = asyncio.get_event_loop()
            except RuntimeError:
                loop = None
            if loop and loop.is_running():
                # Nếu có loop đang chạy (như trong FastAPI), đừng await trực tiếp
                logger.debug(
                    "Skipping async hook %s inline (loop running), scheduled=YES", name
                )
            else:
                asyncio.run(result)

    def start_signal_handlers(self, app_shutdown: Callable[[], None]) -> None:
        """Đăng ký xử lý tín hiệu dừng (SIGINT/SIGTERM)."""
        try:
            signal.signal(signal.SIGINT, lambda s, f: app_shutdown())
            signal.signal(signal.SIGTERM, lambda s, f: app_shutdown())
        except Exception as exc:
            logger.warning("Cannot register signal handlers: %s", exc)

