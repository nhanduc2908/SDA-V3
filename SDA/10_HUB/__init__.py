"""
HUB - SDA HMPC Architecture (Hybrid Modular Plugin Control-Plane)

HUB là Control Plane điều phối toàn bộ 43 hệ thống SDA:
- Registry (system/navigation/permission/service)
- Discovery + Contract validation
- Health checking
- RBAC
- Navigation Engine / Dynamic Sidebar
- Lifecycle management
- Event Bus
- API layer

Version: 2.0.0
"""

__version__ = "2.0.0"
__author__ = "SDA Team"

# Core legacy HubManager (giữ tương thích ngược)
from .hub_manager import HubManager
from .hub_gateway import HubGateway
from .hub_router import HubRouter
from .hub_connector import HubConnector
from .hub_handler import HubHandler

# Control Plane (mới)
from .control_plane import ControlPlane, get_control_plane

__all__ = [
    # Legacy
    'HubManager',
    'HubGateway',
    'HubRouter',
    'HubConnector',
    'HubHandler',
    # Control Plane
    'ControlPlane',
    'get_control_plane',
]
