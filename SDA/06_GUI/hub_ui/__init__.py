"""Phase 11 GUI integration for the SDA HUB control plane.

The package deliberately keeps the data/controller layer independent from
Tkinter.  Tests and non-GUI consumers can therefore inspect the same sidebar,
dashboard and system-detail models without creating a display server.
"""

from .gateway import HubControlPlaneGateway, HubGatewayError, HubWorkspaceController
from .models import (
    DashboardModel,
    SidebarGroup,
    SidebarItem,
    SidebarModel,
    SystemDetailModel,
    SystemSummary,
    WorkspaceSnapshot,
)

__all__ = [
    "DashboardModel",
    "HubControlPlaneGateway",
    "HubGatewayError",
    "HubWorkspaceController",
    "SidebarGroup",
    "SidebarItem",
    "SidebarModel",
    "SystemDetailModel",
    "SystemSummary",
    "WorkspaceSnapshot",
]
