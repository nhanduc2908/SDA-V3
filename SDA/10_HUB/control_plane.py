"""
CONTROL PLANE - Facade điều phối toàn bộ HUB

Đây là "bộ điều phối + danh bạ + kiểm soát + điều hướng" của SDA.
Kết nối tất cả các module: contracts, registry, discovery, health,
rbac, navigation, lifecycle, events, api.

Pipeline khởi động:
  DISCOVERY → CONTRACT VALIDATION → SYSTEM REGISTRATION
  → DEPENDENCY CHECK → HEALTH CHECK → RBAC LOAD → NAVIGATION BUILD
"""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Dict, Any, List, Optional
from datetime import datetime

from .contracts.system_contract import SystemContract
from .contracts.manifest_generator import ManifestGenerator
from .registry.system_registry import SystemRegistry
from .registry.navigation_registry import NavigationRegistry
from .registry.permission_registry import PermissionRegistry
from .registry.service_registry import ServiceRegistry
from .registry.event_registry import EventRegistry
from .registry.dependency_registry import DependencyRegistry
from .discovery.discovery import DiscoveryService
from .health.health_checker import HealthChecker
from .rbac.role_manager import RoleManager
from .rbac.authorization import Authorization
from .navigation.menu_builder import MenuBuilder
from .navigation.sidebar_builder import SidebarBuilder
from .navigation.navigation_service import NavigationService
from .lifecycle.lifecycle_manager import LifecycleManager
from .events.event_bus import LocalEventBus
from .events.event_router import EventRouter
from .events.event_handler import EventHandler
from .events.event_store import EventStore
from .spof.orchestrator import Orchestrator
from .spof.policy import PolicyEngine, PolicyRule
from .api.systems import SystemsAPI
from .api.navigation import NavigationAPI
from .api.health import HealthAPI
from .api.events import EventsAPI
from .api.hub import HubAPI


class ControlPlane:
    """Facade cho toàn bộ HUB Control Plane."""

    def __init__(self, root: Optional[Path] = None):
        self.logger = logging.getLogger(__name__)
        self.root = root
        self.initialized = False

        # Registry
        self.system_registry = SystemRegistry()
        self.navigation_registry = NavigationRegistry()
        self.permission_registry = PermissionRegistry()
        self.service_registry = ServiceRegistry()
        self.event_registry = EventRegistry()
        self.dependency_registry = DependencyRegistry()

        # Discovery
        self.discovery = DiscoveryService(root)

        # Health
        self.health_checker = HealthChecker()
        if root:
            self.health_checker.root = root

        # RBAC
        self.role_manager = RoleManager()
        self.authorization = Authorization(self.role_manager, self.permission_registry)

        # Navigation
        self.menu_builder = MenuBuilder(self.navigation_registry)
        self.sidebar_builder = SidebarBuilder(
            self.navigation_registry, self.authorization, self.health_checker)
        self.navigation_service = NavigationService(
            self.navigation_registry, self.authorization, self.health_checker)

        # Lifecycle
        self.lifecycle = LifecycleManager(self.system_registry)

# Events
        self.event_bus = LocalEventBus()
        self.event_router = EventRouter()
        self.event_handler = EventHandler()
        self.event_store = EventStore()
        # Một pipeline duy nhất: persist -> route -> dispatch.
        self.event_bus.subscribe("*", self._consume_event)

        # SPOF
        self.spof_policy = PolicyEngine()
        self.spof = Orchestrator(policy=self.spof_policy)

        # API
        self.api = HubAPI(
            systems=SystemsAPI(self.system_registry, self.service_registry, self.authorization),
            navigation=NavigationAPI(self.navigation_service),
            health=HealthAPI(self.health_checker),
            events=EventsAPI(self.event_bus),
            permission_registry=self.permission_registry,
        )

    # ============================================================
    # BOOTSTRAP
    # ============================================================
    def bootstrap(self, fallback_systems: Optional[List[Dict[str, Any]]] = None) -> Dict[str, Any]:
        """Chạy pipeline khởi động đầy đủ."""
        report = {"steps": [], "timestamp": datetime.now().isoformat()}

        # 1. Discovery
        discovery_result = self.discovery.discover(fallback_systems)
        contracts = discovery_result["contracts"]
        report["steps"].append({
            "step": "DISCOVERY", "success": True,
            "detail": f"{len(contracts)} systems discovered"
        })

        # 2. Register all
        registered = []
        for contract in contracts:
            if self.system_registry.register(contract):
                registered.append(contract.id)
            self.navigation_registry.register_from_contract(contract)
            self.permission_registry.register_from_contract(contract)
            self.service_registry.register_from_contract(contract)
            self.event_registry.register_from_contract(contract)
            self.dependency_registry.register_from_contract(contract)
        report["steps"].append({
            "step": "REGISTRATION", "success": True,
            "detail": f"{len(registered)} systems registered, total={self.system_registry.count()}"
        })

        # 3. Dependency check
        dep_report = self.dependency_check_report()
        dependency_ok = (
            not dep_report["has_cycles"]
            and not dep_report.get("invalid_dependencies")
        )
        report["steps"].append({
            "step": "DEPENDENCY", "success": dependency_ok,
            "detail": (
                f"cycles={len(dep_report['cycles'])}, "
                f"invalid={len(dep_report.get('invalid_dependencies', {}))}"
            )
        })

        # 4. Health check
        health = self.health_checker.check_all(contracts)
        report["steps"].append({
            "step": "HEALTH", "success": True,
            "detail": f"checked={health['checked_systems']}"
        })

        # 5. RBAC load
        self._load_rbac()
        report["steps"].append({"step": "RBAC", "success": True,
                                "detail": f"{self.permission_registry.count()} permissions"})

        # 6. Navigation build
        nav_count = self.navigation_registry.count()
        report["steps"].append({"step": "NAVIGATION", "success": True,
                                "detail": f"{nav_count} nav items"})

        self._sync_health_to_registry(contracts)
        registration_ok = bool(contracts) and len(registered) == len(contracts)
        self.initialized = bool(registration_ok and dependency_ok)
        report["success"] = self.initialized
        report["initialized"] = self.initialized
        report["total_systems"] = self.system_registry.count()
        return report

    def _load_rbac(self):
        """Nạp quyền mặc định cho 10 roles."""
        self.permission_registry.define_default_roles()
        for role, perms in self.permission_registry._role_permissions.items():
            self.role_manager.define_role(role, list(perms))

    def _sync_health_to_registry(self, contracts: List[SystemContract]):
        """Đồng bộ health status vào system registry."""
        for contract in contracts:
            status = self.health_checker.get_status(contract.id)
            self.system_registry.set_health(contract.id, status)

    def _consume_event(self, event: Dict[str, Any]) -> Dict[str, Any]:
        """Lưu và phân phối một event qua router/handler đã tích hợp."""
        stored = self.event_store.save(event)
        routed = self.event_router.route(event)
        handled = self.event_handler.dispatch(event)
        return {"stored": stored["id"], "routed": routed, "handled": handled}

    # ============================================================
    # PUBLIC API
    # ============================================================
    def dependency_check_report(self) -> Dict[str, Any]:
        return self.discovery.dependency_checker.check(self.system_registry.get_all_contracts())

    def get_system(self, system_id: str) -> Optional[Dict[str, Any]]:
        return self.system_registry.get(system_id)

    def get_systems(self) -> List[Dict[str, Any]]:
        return [self._public_system(e) for e in self.system_registry.get_all()]

    def _public_system(self, entry: Dict[str, Any]) -> Dict[str, Any]:
        c = entry["contract"]
        return {
            "id": c.id,
            "name": c.name,
            "version": c.version,
            "category": c.category,
            "group": c.group,
            "icon": c.icon,
            "port": c.port,
            "status": entry["status"],
            "health_status": entry["health_status"],
        }

    def get_navigation(self, role: str = "guest") -> List[Dict[str, Any]]:
        return self.navigation_service.get_menu(role)

    def get_sidebar(self, role: str = "guest", include_health: bool = True) -> Dict[str, Any]:
        return self.navigation_service.get_sidebar(role, include_health)

    def publish_event(self, event_type: str, payload: Dict[str, Any] = None,
                      source: str = "HUB") -> Dict[str, Any]:
        return self.event_bus.publish(event_type, payload, source)

    def lifecycle_action(self, action: str, system_id: str) -> Dict[str, Any]:
        method = getattr(self.lifecycle, action, None)
        if not method:
            return {"success": False, "error": f"Không hỗ trợ action: {action}"}
        return method(system_id)

    def status(self) -> Dict[str, Any]:
        """Trạng thái tổng thể Control Plane."""
        return {
            "initialized": self.initialized,
            "systems": self.system_registry.count(),
            "navigation_items": self.navigation_registry.count(),
            "permissions": self.permission_registry.count(),
            "services": self.service_registry.count(),
            "events": self.event_registry.count(),
            "dependencies": self.dependency_registry.count(),
            "health": self.health_checker.registry.summary(),
            "dependency": self.dependency_check_report()["status"],
            "event_bus": self.event_bus.summary(),
            "timestamp": datetime.now().isoformat(),
        }


# Singleton
_control_plane = None


def get_control_plane(root: Optional[Path] = None) -> ControlPlane:
    """Lấy singleton ControlPlane."""
    global _control_plane
    if _control_plane is None:
        _control_plane = ControlPlane(root)
    return _control_plane
