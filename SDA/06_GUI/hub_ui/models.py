"""Headless view models for the Phase 11 HUB user interface."""

from __future__ import annotations

from dataclasses import dataclass, field, replace
from typing import Any, Dict, Iterable, Mapping, Optional, Tuple


class HubPayloadError(ValueError):
    """Raised when a HUB API payload cannot be represented by the GUI."""


def _mapping(value: Any) -> Mapping[str, Any]:
    return value if isinstance(value, Mapping) else {}


def _iter_mappings(value: Any) -> Iterable[Mapping[str, Any]]:
    if isinstance(value, (str, bytes, Mapping)):
        return ()
    try:
        return (item for item in value if isinstance(item, Mapping))
    except TypeError:
        return ()


def _strings(value: Any) -> Tuple[str, ...]:
    if value is None:
        return ()
    if isinstance(value, str):
        return (value,) if value else ()
    if isinstance(value, Mapping):
        value = value.keys()
    try:
        return tuple(str(item) for item in value if item not in (None, ""))
    except TypeError:
        return (str(value),)


def _text(value: Any, default: str = "") -> str:
    return default if value in (None, "") else str(value)


def _unwrap(response: Mapping[str, Any], key: str) -> Mapping[str, Any]:
    if response.get("success") is False:
        raise HubPayloadError(_text(response.get("error"), "HUB API request failed"))
    value = response.get(key, response)
    if not isinstance(value, Mapping):
        raise HubPayloadError(f"HUB response field '{key}' must be an object")
    return value


@dataclass(frozen=True)
class SidebarItem:
    system_id: str
    label: str
    icon: str = ""
    route: str = ""
    health: str = ""

    @classmethod
    def from_mapping(cls, data: Mapping[str, Any]) -> "SidebarItem":
        system_id = _text(data.get("system_id") or data.get("id") or data.get("code"))
        return cls(
            system_id=system_id,
            label=_text(data.get("label") or data.get("name"), system_id),
            icon=_text(data.get("icon")),
            route=_text(data.get("route")),
            health=_text(data.get("health") or data.get("health_status")),
        )


@dataclass(frozen=True)
class SidebarGroup:
    key: str
    label: str
    icon: str = ""
    items: Tuple[SidebarItem, ...] = ()

    @classmethod
    def from_mapping(cls, data: Mapping[str, Any]) -> "SidebarGroup":
        key = _text(data.get("key") or data.get("group"), "other")
        items = tuple(
            item
            for item in (
                SidebarItem.from_mapping(raw)
                for raw in _iter_mappings(data.get("items", ()))
            )
            if item.system_id
        )
        return cls(
            key=key,
            label=_text(data.get("label"), key.upper()),
            icon=_text(data.get("icon")),
            items=items,
        )


@dataclass(frozen=True)
class SidebarModel:
    role: str
    overview_label: str = "Overview"
    overview_icon: str = ""
    overview_route: str = "/"
    groups: Tuple[SidebarGroup, ...] = ()
    total_systems: int = 0

    @classmethod
    def from_response(cls, response: Mapping[str, Any]) -> "SidebarModel":
        sidebar = _unwrap(response, "sidebar")
        overview = _mapping(sidebar.get("overview"))
        groups = tuple(
            group
            for group in (
                SidebarGroup.from_mapping(raw)
                for raw in _iter_mappings(sidebar.get("menu", ()))
            )
            if group.items
        )
        derived_total = sum(len(group.items) for group in groups)
        try:
            declared_total = int(sidebar.get("total_systems", derived_total))
        except (TypeError, ValueError):
            declared_total = derived_total
        # The rendered content is authoritative if a producer reports a stale
        # total.  This also makes role-filtered navigation deterministic.
        total = derived_total if declared_total != derived_total else declared_total
        return cls(
            role=_text(sidebar.get("role"), "guest").lower(),
            overview_label=_text(overview.get("label"), "Overview"),
            overview_icon=_text(overview.get("icon")),
            overview_route=_text(overview.get("route"), "/"),
            groups=groups,
            total_systems=total,
        )

    @property
    def system_ids(self) -> Tuple[str, ...]:
        return tuple(item.system_id for group in self.groups for item in group.items)

    def find(self, system_id: str) -> Optional[SidebarItem]:
        wanted = str(system_id or "").upper()
        return next(
            (
                item
                for group in self.groups
                for item in group.items
                if item.system_id.upper() == wanted
            ),
            None,
        )


@dataclass(frozen=True)
class SystemSummary:
    system_id: str
    name: str
    version: str = ""
    category: str = ""
    group: str = ""
    icon: str = ""
    port: Optional[int] = None
    status: str = "unknown"
    health_status: str = "unknown"

    @classmethod
    def from_mapping(cls, data: Mapping[str, Any]) -> "SystemSummary":
        system_id = _text(data.get("id") or data.get("system_id") or data.get("code"))
        raw_port = data.get("port")
        try:
            port = int(raw_port) if raw_port not in (None, "", 0, "0") else None
        except (TypeError, ValueError):
            port = None
        return cls(
            system_id=system_id,
            name=_text(data.get("name") or data.get("label"), system_id),
            version=_text(data.get("version")),
            category=_text(data.get("category")),
            group=_text(data.get("group") or data.get("category"), "other").lower(),
            icon=_text(data.get("icon")),
            port=port,
            status=_text(data.get("status"), "unknown").lower(),
            health_status=_text(data.get("health_status"), "unknown").lower(),
        )


@dataclass(frozen=True)
class DashboardModel:
    role: str
    systems: Tuple[SystemSummary, ...] = ()
    health_counts: Dict[str, int] = field(default_factory=dict)
    status_counts: Dict[str, int] = field(default_factory=dict)
    group_counts: Dict[str, int] = field(default_factory=dict)

    @classmethod
    def from_responses(
        cls,
        role: str,
        systems_response: Mapping[str, Any],
        health_response: Mapping[str, Any],
    ) -> "DashboardModel":
        if systems_response.get("success") is False:
            raise HubPayloadError(
                _text(systems_response.get("error"), "Cannot load HUB systems")
            )
        if health_response.get("success") is False:
            raise HubPayloadError(
                _text(health_response.get("error"), "Cannot load HUB health")
            )

        health_by_id = _mapping(health_response.get("health"))
        systems = []
        for raw in _iter_mappings(systems_response.get("systems", ())):
            system = SystemSummary.from_mapping(raw)
            if not system.system_id:
                continue
            health_entry = _mapping(health_by_id.get(system.system_id))
            current_health = _text(
                health_entry.get("status"), system.health_status or "unknown"
            ).lower()
            systems.append(replace(system, health_status=current_health))

        systems.sort(key=lambda item: (item.group, item.system_id))
        health_counts: Dict[str, int] = {}
        status_counts: Dict[str, int] = {}
        group_counts: Dict[str, int] = {}
        for system in systems:
            health = system.health_status or "unknown"
            status = system.status or "unknown"
            group = system.group or "other"
            health_counts[health] = health_counts.get(health, 0) + 1
            status_counts[status] = status_counts.get(status, 0) + 1
            group_counts[group] = group_counts.get(group, 0) + 1

        return cls(
            role=str(role or "guest").strip().lower(),
            systems=tuple(systems),
            health_counts=health_counts,
            status_counts=status_counts,
            group_counts=group_counts,
        )

    @property
    def total_systems(self) -> int:
        return len(self.systems)

    @property
    def online_systems(self) -> int:
        return self.health_counts.get("online", 0)

    @property
    def attention_systems(self) -> int:
        return self.health_counts.get("degraded", 0) + self.health_counts.get("offline", 0)

    def get_system(self, system_id: str) -> Optional[SystemSummary]:
        wanted = str(system_id or "").upper()
        return next((item for item in self.systems if item.system_id.upper() == wanted), None)


@dataclass(frozen=True)
class SystemDetailModel:
    system_id: str
    name: str
    version: str = ""
    system_type: str = ""
    status: str = "unknown"
    health_status: str = "unknown"
    owner: str = ""
    group: str = ""
    category: str = ""
    description: str = ""
    path: str = ""
    icon: str = ""
    port: Optional[int] = None
    enabled: bool = True
    subsystems: Tuple[str, ...] = ()
    apis: Tuple[str, ...] = ()
    dependencies: Tuple[str, ...] = ()
    permissions: Tuple[str, ...] = ()
    roles: Tuple[str, ...] = ()
    published_events: Tuple[str, ...] = ()
    subscribed_events: Tuple[str, ...] = ()
    health_endpoint: str = ""
    lifecycle: Dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_response(cls, response: Mapping[str, Any]) -> "SystemDetailModel":
        system = _unwrap(response, "system")
        system_id = _text(system.get("id") or system.get("code") or system.get("system_id"))
        if not system_id:
            raise HubPayloadError("HUB system detail does not contain an id")

        runtime = _mapping(system.get("runtime"))
        security = _mapping(system.get("security"))
        events = _mapping(system.get("events"))
        health = _mapping(system.get("health"))
        raw_port = system.get("port", runtime.get("port"))
        try:
            port = int(raw_port) if raw_port not in (None, "", 0, "0") else None
        except (TypeError, ValueError):
            port = None

        return cls(
            system_id=system_id,
            name=_text(system.get("name"), system_id),
            version=_text(system.get("version")),
            system_type=_text(system.get("type"), _text(runtime.get("type"))),
            status=_text(system.get("status"), "unknown").lower(),
            health_status=_text(system.get("health_status"), "unknown").lower(),
            owner=_text(system.get("owner")),
            group=_text(system.get("group"), "other").lower(),
            category=_text(system.get("category")),
            description=_text(system.get("description") or system.get("desc")),
            path=_text(system.get("path")),
            icon=_text(system.get("icon")),
            port=port,
            enabled=bool(system.get("enabled", True)),
            subsystems=_strings(system.get("subsystems")),
            apis=_strings(system.get("apis")),
            dependencies=_strings(
                runtime.get("dependencies", system.get("dependencies"))
            ),
            permissions=_strings(
                security.get("permissions", system.get("permissions"))
            ),
            roles=_strings(security.get("roles", system.get("roles"))),
            published_events=_strings(
                events.get("publish", system.get("publish"))
            ),
            subscribed_events=_strings(
                events.get("subscribe", system.get("subscribe"))
            ),
            health_endpoint=_text(health.get("endpoint")),
            lifecycle=dict(_mapping(system.get("lifecycle"))),
        )


@dataclass(frozen=True)
class WorkspaceSnapshot:
    sidebar: SidebarModel
    dashboard: DashboardModel

