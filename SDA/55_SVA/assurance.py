"""Composable assurance checks and run summaries."""

from __future__ import annotations

import inspect
import time
import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Callable, Dict, Iterable, List, Mapping, Optional

from .validators import ValidationResult


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


@dataclass
class AssuranceCheck:
    name: str
    callback: Callable[..., Any]
    description: str = ""
    critical: bool = True
    enabled: bool = True
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "description": self.description,
            "critical": self.critical,
            "enabled": self.enabled,
            "metadata": dict(self.metadata),
        }


@dataclass
class AssuranceCheckResult:
    name: str
    passed: bool
    critical: bool
    message: str = ""
    skipped: bool = False
    duration_ms: float = 0.0
    details: Dict[str, Any] = field(default_factory=dict)
    error: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "passed": self.passed,
            "critical": self.critical,
            "message": self.message,
            "skipped": self.skipped,
            "duration_ms": round(self.duration_ms, 3),
            "details": dict(self.details),
            "error": self.error,
        }


@dataclass
class AssuranceRun:
    target: str
    results: List[AssuranceCheckResult]
    run_id: str = field(default_factory=lambda: f"asr-{uuid.uuid4().hex[:12]}")
    started_at: str = field(default_factory=_utc_now)
    completed_at: str = field(default_factory=_utc_now)
    metadata: Dict[str, Any] = field(default_factory=dict)

    @property
    def executed_results(self) -> List[AssuranceCheckResult]:
        return [result for result in self.results if not result.skipped]

    @property
    def total_checks(self) -> int:
        return len(self.results)

    @property
    def executed_checks(self) -> int:
        return len(self.executed_results)

    @property
    def passed(self) -> bool:
        executed = self.executed_results
        return bool(executed) and all(result.passed for result in executed)

    @property
    def passed_checks(self) -> int:
        return sum(result.passed for result in self.executed_results)

    @property
    def pass_rate(self) -> float:
        executed = self.executed_results
        return round((self.passed_checks / len(executed)) * 100.0, 2) if executed else 0.0

    def to_dict(self) -> Dict[str, Any]:
        return {
            "run_id": self.run_id,
            "target": self.target,
            "passed": self.passed,
            "total_checks": self.total_checks,
            "executed_checks": self.executed_checks,
            "passed_checks": self.passed_checks,
            "failed_checks": sum(not result.passed for result in self.executed_results),
            "skipped_checks": sum(result.skipped for result in self.results),
            "pass_rate": self.pass_rate,
            "results": [result.to_dict() for result in self.results],
            "started_at": self.started_at,
            "completed_at": self.completed_at,
            "metadata": dict(self.metadata),
        }


class AssuranceEngine:
    """Register and execute assurance checks without leaking exceptions."""

    def __init__(self) -> None:
        self._checks: Dict[str, AssuranceCheck] = {}
        self._history: List[AssuranceRun] = []

    def register_check(
        self,
        name: str,
        callback: Callable[..., Any],
        *,
        description: str = "",
        critical: bool = True,
        enabled: bool = True,
        metadata: Optional[Mapping[str, Any]] = None,
        replace: bool = False,
    ) -> bool:
        normalized = str(name).strip().lower()
        if not normalized:
            raise ValueError("Assurance check name is required")
        if not callable(callback):
            raise TypeError("Assurance check callback must be callable")
        if normalized in self._checks and not replace:
            return False
        self._checks[normalized] = AssuranceCheck(
            name=normalized,
            callback=callback,
            description=description,
            critical=critical,
            enabled=enabled,
            metadata=dict(metadata or {}),
        )
        return True

    register = register_check

    def unregister_check(self, name: str) -> bool:
        return self._checks.pop(str(name).strip().lower(), None) is not None

    def count(self) -> int:
        return len(self._checks)

    def list_checks(self) -> List[Dict[str, Any]]:
        return [self._checks[name].to_dict() for name in sorted(self._checks)]

    @staticmethod
    def _invoke(callback: Callable[..., Any], target: str, context: Mapping[str, Any]) -> Any:
        signature = inspect.signature(callback)
        positional = [
            parameter
            for parameter in signature.parameters.values()
            if parameter.kind in (parameter.POSITIONAL_ONLY, parameter.POSITIONAL_OR_KEYWORD)
        ]
        has_varargs = any(
            parameter.kind == parameter.VAR_POSITIONAL
            for parameter in signature.parameters.values()
        )
        if has_varargs or len(positional) >= 2:
            return callback(target, context)
        if len(positional) == 1:
            return callback(context)
        return callback()

    @staticmethod
    def _coerce(check: AssuranceCheck, raw: Any, duration_ms: float) -> AssuranceCheckResult:
        if isinstance(raw, AssuranceCheckResult):
            raw.duration_ms = duration_ms
            raw.critical = check.critical
            return raw
        if isinstance(raw, ValidationResult):
            return AssuranceCheckResult(
                name=check.name,
                passed=raw.valid,
                critical=check.critical,
                message="Validation passed" if raw.valid else "Validation failed",
                duration_ms=duration_ms,
                details=raw.to_dict(),
            )
        if isinstance(raw, Mapping):
            skipped = bool(raw.get("skipped", False))
            passed = bool(raw.get("passed", raw.get("valid", raw.get("success", False))))
            return AssuranceCheckResult(
                name=check.name,
                passed=passed or skipped,
                critical=check.critical,
                message=str(raw.get("message", "")),
                skipped=skipped,
                duration_ms=duration_ms,
                details=dict(raw.get("details", {})) if isinstance(raw.get("details"), Mapping) else {},
                error=str(raw["error"]) if raw.get("error") else None,
            )
        passed = bool(raw)
        return AssuranceCheckResult(
            name=check.name,
            passed=passed,
            critical=check.critical,
            message="Check passed" if passed else "Check failed",
            duration_ms=duration_ms,
        )

    def run(
        self,
        target: str,
        context: Optional[Mapping[str, Any]] = None,
        check_names: Optional[Iterable[str]] = None,
        metadata: Optional[Mapping[str, Any]] = None,
    ) -> AssuranceRun:
        started_at = _utc_now()
        selected = (
            [str(name).strip().lower() for name in check_names]
            if check_names is not None
            else sorted(self._checks)
        )
        results: List[AssuranceCheckResult] = []
        run_context = dict(context or {})

        for name in selected:
            check = self._checks.get(name)
            if check is None:
                results.append(
                    AssuranceCheckResult(
                        name=name,
                        passed=False,
                        critical=True,
                        message="Assurance check is not registered",
                        error="CHECK_NOT_FOUND",
                    )
                )
                continue
            if not check.enabled:
                results.append(
                    AssuranceCheckResult(
                        name=name,
                        passed=True,
                        critical=check.critical,
                        message="Check is disabled",
                        skipped=True,
                    )
                )
                continue
            started = time.perf_counter()
            try:
                raw = self._invoke(check.callback, target, run_context)
                duration_ms = (time.perf_counter() - started) * 1000.0
                results.append(self._coerce(check, raw, duration_ms))
            except Exception as exc:  # assurance must report, not crash the caller
                duration_ms = (time.perf_counter() - started) * 1000.0
                results.append(
                    AssuranceCheckResult(
                        name=name,
                        passed=False,
                        critical=check.critical,
                        message=f"Check raised {type(exc).__name__}",
                        duration_ms=duration_ms,
                        error=str(exc),
                    )
                )

        run = AssuranceRun(
            target=target,
            results=results,
            started_at=started_at,
            completed_at=_utc_now(),
            metadata=dict(metadata or {}),
        )
        self._history.append(run)
        return run

    run_checks = run

    def history(self, limit: Optional[int] = None) -> List[AssuranceRun]:
        values = list(self._history)
        return values[-limit:] if limit is not None else values


AssuranceService = AssuranceEngine


__all__ = [
    "AssuranceCheck",
    "AssuranceCheckResult",
    "AssuranceRun",
    "AssuranceEngine",
    "AssuranceService",
]
