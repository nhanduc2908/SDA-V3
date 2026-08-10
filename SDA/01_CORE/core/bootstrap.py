"""Bootstrap - Khởi tạo và khởi động toàn bộ Core System / ứng dụng SDA."""

from __future__ import annotations

import logging
from dataclasses import dataclass
from functools import lru_cache
from typing import Optional

from core.config import AppConfig, ConfigManager
from core.dependencies import Container, container
from core.event_bus import EventBus, EventBusSingleton
from core.lifecycle import AppLifecycle, LifecycleState
from core.logging_setup import setup_logging

logger = logging.getLogger("sda.core.bootstrap")


@dataclass
class CoreApplication:
    """Đối tượng ứng dụng SDA - trình quản lý toàn cục."""

    config: AppConfig
    container: Container
    lifecycle: AppLifecycle
    event_bus: EventBus

    def __post_init__(self) -> None:
        self._started = False

    # ------------------------------------------------------------------
    # Khởi động
    # ------------------------------------------------------------------
    def start(self) -> None:
        """Khởi động ứng dụng: chạy lifecycle startup + signal handlers."""
        if self._started:
            logger.warning("Application already started")
            return
        self.lifecycle.startup()
        self._started = True
        logger.info("Core Application started in %s mode", self.config.environment.value)

    def shutdown(self) -> None:
        """Tắt ứng dụng an toàn."""
        self.lifecycle.shutdown()
        self._started = False
        logger.info("Core Application stopped")

    # ------------------------------------------------------------------
    # Tiện ích
    # ------------------------------------------------------------------
    def is_running(self) -> bool:
        return self._started and self.lifecycle.state == LifecycleState.RUNNING

    def get_service(self, service_type: type):
        """Giải quyết một service từ container."""
        return self.container.resolve(service_type)


@lru_cache(maxsize=1)
def _build(config_path: Optional[str] = None) -> CoreApplication:
    """Xây dựng và trả về CoreApplication (cache singleton).

    Quy trình khởi tạo:
      1. Nạp cấu hình
      2. Thiết lập logging
      3. Tạo container (singleton)
      4. Tạo lifecycle
      5. Tạo event bus (singleton)
    """
    # 1. Config
    config_manager = ConfigManager()
    app_config = config_manager.load(config_path)

    # 2. Logging
    setup_logging(app_config)

    # 3. Container toàn cục
    app_container = container

    # 4. Lifecycle
    lifecycle = AppLifecycle()

    # 5. Event bus singleton
    event_bus_instance = EventBusSingleton.instance()

    # Đăng ký các service nền tảng
    app_container.register_instance(ConfigManager, config_manager)
    app_container.register_instance(EventBus, event_bus_instance)

    app = CoreApplication(
        config=app_config,
        container=app_container,
        lifecycle=lifecycle,
        event_bus=event_bus_instance,
    )

    logger.info(
        "Core Application built: %s v%s (%s)",
        app_config.app_name,
        app_config.version,
        app_config.environment.value,
    )
    return app


def build_app(config_path: Optional[str] = None) -> CoreApplication:
    """Xây dựng ứng dụng SDA (singleton)."""
    return _build(config_path)


def bootstrap(config_path: Optional[str] = None) -> CoreApplication:
    """Hàm khởi tạo nhanh - alias của build_app."""
    return _build(config_path)
