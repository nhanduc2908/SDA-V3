"""Validation primitives for the System Validation & Assurance service.

The HUB validator intentionally remains small because it is part of the
control-plane bootstrap path.  SVA performs the stricter, operational checks
used before a system is promoted or declared production-ready.
"""

from __future__ import annotations

import inspect
import re
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Callable, Dict, Iterable, List, Mapping, Optional, Protocol


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass(frozen=True)
class ValidationIssue:
    """One machine-readable validation finding."""

    code: str
    message: str
    severity: str = "error"
    path: str = ""
    details: Mapping[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "code": self.code,
            "message": self.message,
            "severity": self.severity,
            "path": self.path,
            "details": dict(self.details),
        }


@dataclass
class ValidationResult:
    """Aggregate result returned by every SVA validator."""

    target: str
    validator: str
    issues: List[ValidationIssue] = field(default_factory=list)
    checked_at: str = field(default_factory=_utc_now)
    metadata: Dict[str, Any] = field(default_factory=dict)

    @property
    def valid(self) -> bool:
        return not any(issue.severity in {"error", "critical"} for issue in self.issues)

    @property
    def error_count(self) -> int:
        return sum(issue.severity in {"error", "critical"} for issue in self.issues)

    @property
    def warning_count(self) -> int:
        return sum(issue.severity == "warning" for issue in self.issues)

    def add_issue(
        self,
        code: str,
        message: str,
        *,
        severity: str = "error",
        path: str = "",
        details: Optional[Mapping[str, Any]] = None,
    ) -> None:
        self.issues.append(
            ValidationIssue(
                code=code,
                message=message,
                severity=severity,
                path=path,
                details=details or {},
            )
        )

    def to_dict(self) -> Dict[str, Any]:
        return {
            "target": self.target,
            "validator": self.validator,
            "valid": self.valid,
            "issue_count": len(self.issues),
            "error_count": self.error_count,
            "warning_count": self.warning_count,
            "issues": [issue.to_dict() for issue in self.issues],
            "checked_at": self.checked_at,
            "metadata": dict(self.metadata),
        }

    def __bool__(self) -> bool:
        return self.valid


class Validator(Protocol):
    """Structural protocol implemented by SVA validators."""

    name: str

    def validate(self, payload: Any, target: str = "unknown") -> ValidationResult:
        ...


class ManifestValidator:
    """Validate the normalized SDA system manifest contract."""

    name = "manifest"
    REQUIRED_FIELDS = (
        "id",
        "name",
        "version",
        "type",
        "status",
        "owner",
        "group",
        "subsystems",
        "apis",
        "events",
        "permissions",
        "health",
        "lifecycle",
    )
    VALID_STATUSES = {"active", "inactive", "deprecated", "maintenance", "disabled"}
    _ID_PATTERN = re.compile(r"^[A-Z][A-Z0-9_]*$")
    _SEMVER_PATTERN = re.compile(
        r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
        r"(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?$"
    )
    _PERMISSION_PATTERN = re.compile(r"^[A-Z][A-Z0-9_]*\.[A-Z][A-Z0-9_]*$")

    @staticmethod
    def _is_list(value: Any) -> bool:
        return isinstance(value, (list, tuple))

    def validate(self, payload: Any, target: str = "unknown") -> ValidationResult:
        result = ValidationResult(target=target, validator=self.name)
        if not isinstance(payload, Mapping):
            result.add_issue(
                "MANIFEST_NOT_OBJECT",
                "Manifest must be a mapping/object.",
                path="$",
            )
            return result

        system_id = str(payload.get("id", target) or target)
        result.target = system_id

        for field_name in self.REQUIRED_FIELDS:
            value = payload.get(field_name)
            missing = field_name not in payload or value is None
            if field_name in {"id", "name", "version", "type", "status", "owner", "group"}:
                missing = missing or not str(value).strip()
            if missing:
                result.add_issue(
                    "REQUIRED_FIELD_MISSING",
                    f"Required field '{field_name}' is missing.",
                    path=f"$.{field_name}",
                    details={"field": field_name},
                )

        if not payload.get("dependencies") and not isinstance(payload.get("dependencies"), list):
            runtime = payload.get("runtime", {})
            runtime_dependencies = runtime.get("dependencies") if isinstance(runtime, Mapping) else None
            if runtime_dependencies is None:
                result.add_issue(
                    "DEPENDENCIES_NOT_DECLARED",
                    "Dependencies must be declared at the top level or in runtime.dependencies.",
                    severity="warning",
                    path="$.dependencies",
                )

        identifier = payload.get("id")
        if identifier is not None and not self._ID_PATTERN.fullmatch(str(identifier)):
            result.add_issue(
                "INVALID_SYSTEM_ID",
                "System id must be an upper-case identifier.",
                path="$.id",
            )

        version = payload.get("version")
        if version is not None and not self._SEMVER_PATTERN.fullmatch(str(version)):
            result.add_issue(
                "INVALID_VERSION",
                "Version must use semantic versioning (for example 1.0.0).",
                path="$.version",
            )

        status = payload.get("status")
        if status is not None and status not in self.VALID_STATUSES:
            result.add_issue(
                "INVALID_STATUS",
                f"Unsupported status '{status}'.",
                path="$.status",
            )

        for field_name in ("subsystems", "apis", "permissions"):
            value = payload.get(field_name)
            if value is not None and not self._is_list(value):
                result.add_issue(
                    "INVALID_LIST_FIELD",
                    f"Field '{field_name}' must be a list.",
                    path=f"$.{field_name}",
                )

        dependencies = payload.get("dependencies")
        runtime = payload.get("runtime")
        if dependencies is None and isinstance(runtime, Mapping):
            dependencies = runtime.get("dependencies", [])
        if dependencies is not None and not self._is_list(dependencies):
            result.add_issue(
                "INVALID_DEPENDENCIES",
                "Dependencies must be a list.",
                path="$.dependencies",
            )
        elif identifier and identifier in (dependencies or []):
            result.add_issue(
                "SELF_DEPENDENCY",
                "A system cannot depend on itself.",
                path="$.dependencies",
            )

        apis = payload.get("apis", [])
        if self._is_list(apis):
            for index, api in enumerate(apis):
                if not isinstance(api, str) or not api.startswith("/"):
                    result.add_issue(
                        "INVALID_API_PATH",
                        "API paths must be absolute paths beginning with '/'.",
                        path=f"$.apis[{index}]",
                    )

        permissions = payload.get("permissions", [])
        if self._is_list(permissions):
            for index, permission in enumerate(permissions):
                if not isinstance(permission, str) or not self._PERMISSION_PATTERN.fullmatch(permission):
                    result.add_issue(
                        "INVALID_PERMISSION",
                        "Permissions must use PREFIX.ACTION upper-case format.",
                        path=f"$.permissions[{index}]",
                    )

        events = payload.get("events")
        if events is not None and not isinstance(events, Mapping):
            result.add_issue("INVALID_EVENTS", "Events must be an object.", path="$.events")
        elif isinstance(events, Mapping):
            for direction in ("publish", "subscribe"):
                if direction not in events:
                    result.add_issue(
                        "EVENT_DIRECTION_MISSING",
                        f"events.{direction} should be declared.",
                        severity="warning",
                        path=f"$.events.{direction}",
                    )
                elif not self._is_list(events[direction]):
                    result.add_issue(
                        "INVALID_EVENT_LIST",
                        f"events.{direction} must be a list.",
                        path=f"$.events.{direction}",
                    )

        health = payload.get("health")
        if health is not None and not isinstance(health, Mapping):
            result.add_issue("INVALID_HEALTH", "Health must be an object.", path="$.health")
        elif isinstance(health, Mapping):
            endpoint = health.get("endpoint")
            if not isinstance(endpoint, str) or not endpoint.startswith("/"):
                result.add_issue(
                    "INVALID_HEALTH_ENDPOINT",
                    "health.endpoint must be an absolute path.",
                    path="$.health.endpoint",
                )
            for field_name in ("interval", "timeout"):
                value = health.get(field_name)
                if not isinstance(value, (int, float)) or isinstance(value, bool) or value <= 0:
                    result.add_issue(
                        "INVALID_HEALTH_TIMING",
                        f"health.{field_name} must be a positive number.",
                        path=f"$.health.{field_name}",
                    )

        lifecycle = payload.get("lifecycle")
        if lifecycle is not None and not isinstance(lifecycle, Mapping):
            result.add_issue(
                "INVALID_LIFECYCLE",
                "Lifecycle must be an object.",
                path="$.lifecycle",
            )
        elif isinstance(lifecycle, Mapping) and not lifecycle.get("entry"):
            result.add_issue(
                "LIFECYCLE_ENTRY_MISSING",
                "lifecycle.entry must identify the service entry module.",
                path="$.lifecycle.entry",
            )

        if runtime is not None and not isinstance(runtime, Mapping):
            result.add_issue("INVALID_RUNTIME", "Runtime must be an object.", path="$.runtime")
        elif isinstance(runtime, Mapping) and not runtime.get("entry"):
            result.add_issue(
                "RUNTIME_ENTRY_MISSING",
                "runtime.entry should identify the service entry module.",
                severity="warning",
                path="$.runtime.entry",
            )

        navigation = payload.get("navigation")
        if navigation is None:
            result.add_issue(
                "NAVIGATION_MISSING",
                "Navigation metadata is required for HUB discovery.",
                path="$.navigation",
            )
        elif not isinstance(navigation, Mapping) or not navigation.get("route"):
            result.add_issue(
                "NAVIGATION_ROUTE_MISSING",
                "navigation.route is required for HUB discovery.",
                path="$.navigation.route",
            )

        return result


class ContractValidator(ManifestValidator):
    """Named manifest-contract validator for registry/API use."""

    name = "contract"


ValidatorCallable = Callable[[Any], Any]


class ValidatorRegistry:
    """Registry and safe execution boundary for built-in/custom validators."""

    def __init__(self) -> None:
        self._validators: Dict[str, Any] = {}

    def register(self, name: str, validator: Any, *, replace: bool = False) -> bool:
        normalized = str(name).strip().lower()
        if not normalized:
            raise ValueError("Validator name is required")
        if not callable(validator) and not callable(getattr(validator, "validate", None)):
            raise TypeError("Validator must be callable or implement validate()")
        if normalized in self._validators and not replace:
            return False
        self._validators[normalized] = validator
        return True

    register_validator = register

    def unregister(self, name: str) -> bool:
        return self._validators.pop(str(name).strip().lower(), None) is not None

    def get(self, name: str) -> Optional[Any]:
        return self._validators.get(str(name).strip().lower())

    def names(self) -> List[str]:
        return sorted(self._validators)

    def count(self) -> int:
        return len(self._validators)

    @staticmethod
    def _coerce(name: str, target: str, raw: Any) -> ValidationResult:
        if isinstance(raw, ValidationResult):
            return raw
        result = ValidationResult(target=target, validator=name)
        if isinstance(raw, bool):
            if not raw:
                result.add_issue("CUSTOM_VALIDATION_FAILED", f"Validator '{name}' failed.")
            return result
        if isinstance(raw, Mapping):
            is_valid = raw.get("valid", raw.get("passed", raw.get("success", False)))
            if not is_valid:
                result.add_issue(
                    str(raw.get("code", "CUSTOM_VALIDATION_FAILED")),
                    str(raw.get("message", f"Validator '{name}' failed.")),
                    severity=str(raw.get("severity", "error")),
                    details=raw.get("details") if isinstance(raw.get("details"), Mapping) else {},
                )
            return result
        if not raw:
            result.add_issue("CUSTOM_VALIDATION_FAILED", f"Validator '{name}' failed.")
        return result

    def validate(self, name: str, payload: Any, target: str = "unknown") -> ValidationResult:
        normalized = str(name).strip().lower()
        validator = self._validators.get(normalized)
        if validator is None:
            result = ValidationResult(target=target, validator=normalized or "unknown")
            result.add_issue(
                "VALIDATOR_NOT_FOUND",
                f"Validator '{name}' is not registered.",
                severity="critical",
            )
            return result
        try:
            method = getattr(validator, "validate", None)
            if callable(method):
                signature = inspect.signature(method)
                accepts_target = "target" in signature.parameters or any(
                    parameter.kind == parameter.VAR_KEYWORD
                    for parameter in signature.parameters.values()
                )
                raw = method(payload, target=target) if accepts_target else method(payload)
            else:
                raw = validator(payload)
            return self._coerce(normalized, target, raw)
        except Exception as exc:  # validator plugins must not break SVA
            result = ValidationResult(target=target, validator=normalized)
            result.add_issue(
                "VALIDATOR_EXECUTION_ERROR",
                f"Validator '{normalized}' raised {type(exc).__name__}: {exc}",
                severity="critical",
            )
            return result

    def validate_all(
        self,
        payload: Any,
        target: str = "unknown",
        names: Optional[Iterable[str]] = None,
    ) -> Dict[str, ValidationResult]:
        selected = list(names) if names is not None else self.names()
        return {name: self.validate(name, payload, target) for name in selected}


ValidationEngine = ValidatorRegistry


__all__ = [
    "ValidationIssue",
    "ValidationResult",
    "Validator",
    "ManifestValidator",
    "ContractValidator",
    "ValidatorRegistry",
    "ValidationEngine",
]
