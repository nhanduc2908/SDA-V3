"""Adapter between the GUI and the public API facade of ``10_HUB``."""

from __future__ import annotations

import importlib
import runpy
import sys
import threading
from pathlib import Path
from typing import Any, Dict, Mapping, Optional

from .models import (
    DashboardModel,
    HubPayloadError,
    SidebarModel,
    SystemDetailModel,
    WorkspaceSnapshot,
)


class HubGatewayError(RuntimeError):
    """The HUB is unavailable or returned an invalid API response."""


class HubControlPlaneGateway:
    """Lazy, thread-safe access to the HUB API facade.

    ``control_plane`` is injectable so the complete GUI data flow can be
    tested headlessly.  In production the adapter imports ``10_HUB`` only on
    first use, leaving the existing login startup path lightweight.
    """

    def __init__(
        self,
        control_plane: Any = None,
        sda_root: Optional[Path] = None,
    ) -> None:
        self._control_plane = control_plane
        self.sda_root = Path(sda_root or Path(__file__).resolve().parents[2])
        self._lock = threading.RLock()

    def _load_fallback_catalog(self) -> list[dict[str, Any]]:
        """Load the established SDA catalog without importing its GUI package."""
        catalog_path = self.sda_root / "gui" / "systems_config.py"
        if not catalog_path.is_file():
            return []
        try:
            namespace = runpy.run_path(str(catalog_path))
            systems = namespace.get("SYSTEMS", [])
            return [dict(item) for item in systems if isinstance(item, Mapping)]
        except Exception:
            return []

    def connect(self) -> Any:
        with self._lock:
            if self._control_plane is None:
                root_text = str(self.sda_root)
                if root_text not in sys.path:
                    sys.path.insert(0, root_text)
                try:
                    module = importlib.import_module("10_HUB.control_plane")
                    self._control_plane = module.ControlPlane(root=self.sda_root)
                except Exception as exc:
                    raise HubGatewayError(f"Không thể kết nối HUB Control Plane: {exc}") from exc

            control_plane = self._control_plane
            if not getattr(control_plane, "initialized", False):
                try:
                    report = control_plane.bootstrap(
                        fallback_systems=self._load_fallback_catalog() or None
                    )
                except Exception as exc:
                    raise HubGatewayError(f"Không thể khởi tạo HUB Control Plane: {exc}") from exc
                if not isinstance(report, Mapping) or not report.get("success", False):
                    raise HubGatewayError("HUB Control Plane bootstrap không thành công")
            return control_plane

    @staticmethod
    def _require_success(payload: Any, operation: str) -> Mapping[str, Any]:
        if not isinstance(payload, Mapping):
            raise HubGatewayError(f"HUB trả dữ liệu không hợp lệ cho {operation}")
        if payload.get("success") is False:
            raise HubGatewayError(str(payload.get("error") or f"HUB {operation} thất bại"))
        return payload

    @staticmethod
    def _refresh_health(control_plane: Any) -> None:
        """Refresh health through public checker/registry methods when present."""
        checker = getattr(control_plane, "health_checker", None)
        registry = getattr(control_plane, "system_registry", None)
        if checker is None or registry is None:
            return
        get_contracts = getattr(registry, "get_all_contracts", None)
        check_all = getattr(checker, "check_all", None)
        set_health = getattr(registry, "set_health", None)
        if not callable(get_contracts) or not callable(check_all):
            return
        result = check_all(get_contracts())
        if not callable(set_health) or not isinstance(result, Mapping):
            return
        for item in result.get("results", ()):
            if isinstance(item, Mapping) and item.get("system"):
                set_health(str(item["system"]), str(item.get("status", "unknown")))

    def fetch_workspace(
        self,
        role: str,
        refresh_health: bool = True,
    ) -> Dict[str, Mapping[str, Any]]:
        with self._lock:
            control_plane = self.connect()
            if refresh_health:
                try:
                    self._refresh_health(control_plane)
                except Exception:
                    # A failed live probe must not make the whole desktop
                    # unusable; the HUB retains its last known health state.
                    pass
            api = getattr(control_plane, "api", None)
            if api is None:
                raise HubGatewayError("HUB API facade chưa sẵn sàng")
            try:
                navigation = api.navigation.get_sidebar(role, include_health=True)
                systems = api.systems.list_systems(role)
                health = api.health.get_health()
            except Exception as exc:
                raise HubGatewayError(f"Không thể đọc dữ liệu HUB: {exc}") from exc
            return {
                "navigation": self._require_success(navigation, "navigation"),
                "systems": self._require_success(systems, "systems"),
                "health": self._require_success(health, "health"),
            }

    def fetch_system(self, system_id: str, role: str) -> Mapping[str, Any]:
        with self._lock:
            control_plane = self.connect()
            api = getattr(control_plane, "api", None)
            if api is None:
                raise HubGatewayError("HUB API facade chưa sẵn sàng")
            try:
                payload = api.systems.get_system(str(system_id), role)
            except Exception as exc:
                raise HubGatewayError(f"Không thể đọc chi tiết {system_id}: {exc}") from exc
            return self._require_success(payload, f"system {system_id}")


class HubWorkspaceController:
    """Headless controller shared by the Tk workspace and Phase 11 tests."""

    def __init__(self, gateway: Any = None, role: str = "guest") -> None:
        self.gateway = gateway or HubControlPlaneGateway()
        self.role = str(role or "guest").strip().lower()
        self.snapshot: Optional[WorkspaceSnapshot] = None

    def load(self, refresh_health: bool = True) -> WorkspaceSnapshot:
        try:
            payload = self.gateway.fetch_workspace(
                self.role, refresh_health=refresh_health
            )
            snapshot = WorkspaceSnapshot(
                sidebar=SidebarModel.from_response(payload["navigation"]),
                dashboard=DashboardModel.from_responses(
                    self.role,
                    payload["systems"],
                    payload["health"],
                ),
            )
        except (HubGatewayError, HubPayloadError):
            raise
        except Exception as exc:
            raise HubGatewayError(f"Không thể dựng workspace HUB: {exc}") from exc
        self.snapshot = snapshot
        return snapshot

    def get_system(self, system_id: str) -> SystemDetailModel:
        try:
            payload = self.gateway.fetch_system(system_id, self.role)
            return SystemDetailModel.from_response(payload)
        except (HubGatewayError, HubPayloadError):
            raise
        except Exception as exc:
            raise HubGatewayError(f"Không thể dựng chi tiết {system_id}: {exc}") from exc

