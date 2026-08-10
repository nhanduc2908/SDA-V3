"""
API - API layer cho HUB Control Plane

Cung cấp các hàm giống HTTP endpoint cho GUI/WUI/Dashboard/Mobile:
- /api/hub/systems
- /api/hub/navigation
- /api/hub/health
- /api/hub/events
- /api/hub/permissions
"""
__all__ = [
    "SystemsAPI",
    "NavigationAPI",
    "HealthAPI",
    "EventsAPI",
    "HubAPI",
]

from .systems import SystemsAPI
from .navigation import NavigationAPI
from .health import HealthAPI
from .events import EventsAPI
from .hub import HubAPI
