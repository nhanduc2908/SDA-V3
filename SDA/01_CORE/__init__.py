"""Core System - Hệ thống lõi của SDA.

Lõi dùng chung, xử lý logic nền tảng cho toàn bộ hệ thống SDA.
Cung cấp các dịch vụ hạ tầng nền tảng mà mọi microservice phụ thuộc vào.
"""

__version__ = "1.0.0"
__author__ = "SDA Team"

from core.bootstrap import CoreApplication, bootstrap
from core.lifecycle import AppLifecycle, LifecycleState
from core.exceptions import (
    CoreException,
    ConfigurationError,
    DependencyError,
    EventBusError,
    ServiceError,
)
from core.base_service import BaseService
from core.base_repository import BaseRepository
from core.base_controller import BaseController
from core.event_bus import EventBus, Event, EventSubscriber

__all__ = [
    "CoreApplication",
    "bootstrap",
    "AppLifecycle",
    "LifecycleState",
    "CoreException",
    "ConfigurationError",
    "DependencyError",
    "EventBusError",
    "ServiceError",
    "BaseService",
    "BaseRepository",
    "BaseController",
    "EventBus",
    "Event",
    "EventSubscriber",
]

