"""Headless verification for Phase 11: sidebar, dashboard and detail."""

from __future__ import annotations

import sys
import unittest
import importlib
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch


GUI_ROOT = Path(__file__).resolve().parents[1]
if str(GUI_ROOT) not in sys.path:
    sys.path.insert(0, str(GUI_ROOT))

from hub_ui.gateway import (  # noqa: E402
    HubControlPlaneGateway,
    HubGatewayError,
    HubWorkspaceController,
)
from hub_ui.models import SidebarModel, SystemDetailModel  # noqa: E402
from services import role_router  # noqa: E402
from services.role_router import ROLE_MODULES, is_valid_role  # noqa: E402


NAVIGATION_PAYLOAD = {
    "success": True,
    "sidebar": {
        "role": "analyst",
        "overview": {"label": "Overview", "icon": "home", "route": "/"},
        "total_systems": 999,  # stale producer value must not leak into the UI
        "menu": [
            {
                "key": "data",
                "label": "Data",
                "icon": "chart",
                "items": [
                    {
                        "system_id": "ANALYTICS",
                        "label": "Analytics",
                        "route": "/analytics",
                        "health": "green",
                    },
                    {
                        "system_id": "SEARCH",
                        "label": "Search",
                        "route": "/search",
                        "health": "yellow",
                    },
                ],
            },
            {
                "key": "document",
                "label": "Documents",
                "items": [
                    {"system_id": "DMS", "label": "Documents", "route": "/dms"}
                ],
            },
        ],
    },
}

SYSTEMS_PAYLOAD = {
    "success": True,
    "count": 3,
    "systems": [
        {
            "id": "ANALYTICS",
            "name": "Analytics",
            "group": "data",
            "status": "registered",
            "health_status": "unknown",
        },
        {
            "id": "SEARCH",
            "name": "Search",
            "group": "data",
            "status": "running",
            "health_status": "unknown",
        },
        {
            "id": "DMS",
            "name": "Document Management",
            "group": "document",
            "status": "registered",
            "health_status": "unknown",
        },
    ],
}

HEALTH_PAYLOAD = {
    "success": True,
    "health": {
        "ANALYTICS": {"status": "online"},
        "SEARCH": {"status": "degraded"},
        "DMS": {"status": "offline"},
    },
    "summary": {"total_checked": 3},
}

DETAIL_PAYLOAD = {
    "success": True,
    "system": {
        "id": "ANALYTICS",
        "name": "Analytics",
        "version": "3.0.0",
        "type": "python",
        "status": "registered",
        "health_status": "online",
        "owner": "SDA",
        "group": "data",
        "category": "DATA",
        "description": "Role-filtered analytics service",
        "path": "22_ANALYTICS",
        "port": 8004,
        "subsystems": ["KPI"],
        "apis": ["/api/analytics"],
        "runtime": {"dependencies": ["CORE", "DATABASE"]},
        "security": {
            "permissions": ["DATA.VIEW"],
            "roles": ["analyst"],
        },
        "events": {"publish": ["ANALYTICS_UPDATED"], "subscribe": ["DATA_READY"]},
        "health": {"endpoint": "/health"},
        "lifecycle": {"entry": "system.py"},
    },
}


class FakeNavigationAPI:
    def __init__(self) -> None:
        self.calls = []

    def get_sidebar(self, role, include_health=True):
        self.calls.append((role, include_health))
        return NAVIGATION_PAYLOAD


class FakeSystemsAPI:
    def __init__(self) -> None:
        self.list_roles = []
        self.detail_calls = []

    def list_systems(self, role):
        self.list_roles.append(role)
        return SYSTEMS_PAYLOAD

    def get_system(self, system_id, role):
        self.detail_calls.append((system_id, role))
        return DETAIL_PAYLOAD


class FakeHealthAPI:
    def get_health(self):
        return HEALTH_PAYLOAD


def make_control_plane():
    navigation = FakeNavigationAPI()
    systems = FakeSystemsAPI()
    api = SimpleNamespace(
        navigation=navigation,
        systems=systems,
        health=FakeHealthAPI(),
    )
    control_plane = SimpleNamespace(initialized=True, api=api)
    return control_plane, navigation, systems


class Phase11GuiTests(unittest.TestCase):

    def test_workspace_module_imports_without_opening_a_window(self) -> None:
        module = importlib.import_module("hub_ui.workspace")
        self.assertTrue(callable(module.open_workspace))

    def test_sidebar_is_dynamic_and_uses_rendered_item_count(self) -> None:
        sidebar = SidebarModel.from_response(NAVIGATION_PAYLOAD)
        self.assertEqual(sidebar.role, "analyst")
        self.assertEqual(sidebar.total_systems, 3)
        self.assertEqual(sidebar.system_ids, ("ANALYTICS", "SEARCH", "DMS"))
        self.assertEqual(sidebar.find("search").route, "/search")

    def test_gateway_and_controller_use_hub_api_with_role_scope(self) -> None:
        control_plane, navigation, systems = make_control_plane()
        gateway = HubControlPlaneGateway(control_plane=control_plane)
        controller = HubWorkspaceController(gateway=gateway, role="analyst")

        snapshot = controller.load(refresh_health=False)

        self.assertEqual(navigation.calls, [("analyst", True)])
        self.assertEqual(systems.list_roles, ["analyst"])
        self.assertEqual(snapshot.sidebar.total_systems, 3)
        self.assertEqual(snapshot.dashboard.total_systems, 3)
        self.assertEqual(snapshot.dashboard.online_systems, 1)
        self.assertEqual(snapshot.dashboard.attention_systems, 2)
        self.assertEqual(snapshot.dashboard.group_counts, {"data": 2, "document": 1})
        self.assertEqual(
            snapshot.dashboard.get_system("SEARCH").health_status,
            "degraded",
        )

    def test_system_detail_exposes_contract_sections(self) -> None:
        control_plane, _navigation, systems = make_control_plane()
        controller = HubWorkspaceController(
            gateway=HubControlPlaneGateway(control_plane=control_plane),
            role="analyst",
        )

        detail = controller.get_system("ANALYTICS")

        self.assertIsInstance(detail, SystemDetailModel)
        self.assertEqual(systems.detail_calls, [("ANALYTICS", "analyst")])
        self.assertEqual(detail.dependencies, ("CORE", "DATABASE"))
        self.assertEqual(detail.apis, ("/api/analytics",))
        self.assertEqual(detail.permissions, ("DATA.VIEW",))
        self.assertEqual(detail.published_events, ("ANALYTICS_UPDATED",))
        self.assertEqual(detail.lifecycle, {"entry": "system.py"})

    def test_gateway_fails_closed_on_hub_api_error(self) -> None:
        control_plane, _navigation, _systems = make_control_plane()
        control_plane.api.health = SimpleNamespace(
            get_health=lambda: {"success": False, "error": "health unavailable"}
        )
        controller = HubWorkspaceController(
            gateway=HubControlPlaneGateway(control_plane=control_plane),
            role="guest",
        )

        with self.assertRaisesRegex(HubGatewayError, "health unavailable"):
            controller.load(refresh_health=False)

    def test_existing_login_role_matrix_is_preserved(self) -> None:
        expected_roles = {
            "super_admin",
            "system_admin",
            "security_admin",
            "dba",
            "operations_manager",
            "team_leader",
            "analyst",
            "operator",
            "user",
            "guest",
        }
        self.assertEqual(set(ROLE_MODULES), expected_roles)
        self.assertTrue(all(is_valid_role(role) for role in expected_roles))
        self.assertFalse(is_valid_role("unknown"))

    def test_role_router_enters_unified_workspace(self) -> None:
        workspace_module = SimpleNamespace(
            open_workspace=lambda parent, user: ("workspace", parent, user["role"])
        )
        with patch.object(
            role_router.importlib,
            "import_module",
            return_value=workspace_module,
        ):
            result = role_router.open_role_page("parent", {"role": "analyst"})
        self.assertEqual(result, ("workspace", "parent", "analyst"))

    def test_role_router_falls_back_to_legacy_page(self) -> None:
        legacy_module = SimpleNamespace(
            open_page=lambda parent, user: ("legacy", parent, user["role"])
        )

        def import_module(name):
            if name == "hub_ui.workspace":
                return SimpleNamespace(
                    open_workspace=lambda _parent, _user: (_ for _ in ()).throw(
                        RuntimeError("display unavailable")
                    )
                )
            return legacy_module

        with patch.object(role_router.importlib, "import_module", side_effect=import_module):
            result = role_router.open_role_page("parent", {"role": "guest"})
        self.assertEqual(result, ("legacy", "parent", "guest"))

    def test_real_hub_api_contract_smoke(self) -> None:
        """Exercise the real 10_HUB facade without creating a Tk window."""
        controller = HubWorkspaceController(
            gateway=HubControlPlaneGateway(sda_root=GUI_ROOT.parent),
            role="super_admin",
        )

        snapshot = controller.load(refresh_health=False)

        self.assertGreaterEqual(snapshot.dashboard.total_systems, 54)
        self.assertEqual(
            snapshot.sidebar.total_systems,
            snapshot.dashboard.total_systems,
        )
        self.assertIsNotNone(snapshot.dashboard.get_system("SVA"))
        self.assertIsNotNone(snapshot.sidebar.find("SVA"))
        detail = controller.get_system("SVA")
        self.assertEqual(detail.system_id, "SVA")
        self.assertTrue(detail.name)


if __name__ == "__main__":
    unittest.main()
