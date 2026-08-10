"""
REGISTRY - Danh bạ hệ thống cho SDA Control Plane

Gồm các registry chính:
- SystemRegistry: danh sách hệ thống
- NavigationRegistry: menu/navigation
- PermissionRegistry: quyền
- ServiceRegistry: endpoint service
- EventRegistry: sự kiện publish/subscribe
- DependencyRegistry: dependency giữa hệ thống
"""
__all__ = [
    "SystemRegistry",
    "NavigationRegistry",
    "PermissionRegistry",
    "ServiceRegistry",
    "EventRegistry",
    "DependencyRegistry",
]

from .system_registry import SystemRegistry
from .navigation_registry import NavigationRegistry
from .permission_registry import PermissionRegistry
from .service_registry import ServiceRegistry
from .event_registry import EventRegistry
from .dependency_registry import DependencyRegistry
