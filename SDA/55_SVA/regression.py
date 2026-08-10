"""In-process regression case registry and exception-safe runner."""

from __future__ import annotations

import inspect
import time
import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Callable, Dict, Iterable, List, Mapping, Optional, Sequence, Set


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


Comparator = Callable[[Any, Any], bool]


@dataclass
class RegressionCase:
    case_id: str
    runner: Callable[..., Any]
    expected: Any = True
    description: str = ""
    comparator: Optional[Comparator] = None
    tags: Set[str] = field(default_factory=set)
    enabled: bool = True
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "case_id": self.case_id,
            "expected": self.expected,
            "description": self.description,
            "tags": sorted(self.tags),
            "enabled": self.enabled,
            "metadata": dict(self.metadata),
        }


@dataclass
class RegressionCaseResult:
    case_id: str
    passed: bool
    expected: Any
    actual: Any = None
    duration_ms: float = 0.0
    error: Optional[str] = None
    tags: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "case_id": self.case_id,
            "passed": self.passed,
            "expected": self.expected,
            "actual": self.actual,
            "duration_ms": round(self.duration_ms, 3),
            "error": self.error,
            "tags": list(self.tags),
        }


@dataclass
class RegressionRun:
    results: List[RegressionCaseResult]
    suite: str = "default"
    run_id: str = field(default_factory=lambda: f"reg-{uuid.uuid4().hex[:12]}")
    started_at: str = field(default_factory=_utc_now)
    completed_at: str = field(default_factory=_utc_now)
    metadata: Dict[str, Any] = field(default_factory=dict)

    @property
    def passed(self) -> bool:
        return bool(self.results) and all(result.passed for result in self.results)

    @property
    def total_cases(self) -> int:
        return len(self.results)

    @property
    def passed_cases(self) -> int:
        return sum(result.passed for result in self.results)

    @property
    def pass_rate(self) -> float:
        return round((self.passed_cases / len(self.results)) * 100.0, 2) if self.results else 0.0

    def to_dict(self) -> Dict[str, Any]:
        return {
            "run_id": self.run_id,
            "suite": self.suite,
            "passed": self.passed,
            "total_cases": self.total_cases,
            "passed_cases": self.passed_cases,
            "failed_cases": len(self.results) - self.passed_cases,
            "pass_rate": self.pass_rate,
            "results": [result.to_dict() for result in self.results],
            "started_at": self.started_at,
            "completed_at": self.completed_at,
            "metadata": dict(self.metadata),
        }


class RegressionRunner:
    """Register deterministic cases and execute selected regression suites."""

    def __init__(self, suite: str = "default") -> None:
        self.suite = suite
        self._cases: Dict[str, RegressionCase] = {}
        self._history: List[RegressionRun] = []

    def register_case(
        self,
        case_id: str,
        runner: Callable[..., Any],
        expected: Any = True,
        *,
        description: str = "",
        comparator: Optional[Comparator] = None,
        tags: Optional[Iterable[str]] = None,
        enabled: bool = True,
        metadata: Optional[Mapping[str, Any]] = None,
        replace: bool = False,
    ) -> bool:
        normalized = str(case_id).strip()
        if not normalized:
            raise ValueError("Regression case id is required")
        if not callable(runner):
            raise TypeError("Regression runner must be callable")
        if normalized in self._cases and not replace:
            return False
        self._cases[normalized] = RegressionCase(
            case_id=normalized,
            runner=runner,
            expected=expected,
            description=description,
            comparator=comparator,
            tags={str(tag) for tag in (tags or ())},
            enabled=enabled,
            metadata=dict(metadata or {}),
        )
        return True

    register = register_case
    add_case = register_case

    def unregister_case(self, case_id: str) -> bool:
        return self._cases.pop(str(case_id).strip(), None) is not None

    remove_case = unregister_case

    def count(self, *, enabled_only: bool = False) -> int:
        if not enabled_only:
            return len(self._cases)
        return sum(case.enabled for case in self._cases.values())

    def list_cases(self) -> List[Dict[str, Any]]:
        return [self._cases[case_id].to_dict() for case_id in sorted(self._cases)]

    @staticmethod
    def _invoke(runner: Callable[..., Any], context: Mapping[str, Any]) -> Any:
        signature = inspect.signature(runner)
        positional = [
            parameter
            for parameter in signature.parameters.values()
            if parameter.kind in (parameter.POSITIONAL_ONLY, parameter.POSITIONAL_OR_KEYWORD)
        ]
        has_varargs = any(
            parameter.kind == parameter.VAR_POSITIONAL
            for parameter in signature.parameters.values()
        )
        return runner(context) if positional or has_varargs else runner()

    @staticmethod
    def _evaluate(case: RegressionCase, actual: Any) -> bool:
        if case.comparator is not None:
            return bool(case.comparator(actual, case.expected))
        return actual == case.expected

    def _run_case(self, case: RegressionCase, context: Mapping[str, Any]) -> RegressionCaseResult:
        started = time.perf_counter()
        try:
            actual = self._invoke(case.runner, context)
            passed = self._evaluate(case, actual)
            return RegressionCaseResult(
                case_id=case.case_id,
                passed=passed,
                expected=case.expected,
                actual=actual,
                duration_ms=(time.perf_counter() - started) * 1000.0,
                tags=sorted(case.tags),
            )
        except Exception as exc:  # a failing case is evidence, not a runner crash
            return RegressionCaseResult(
                case_id=case.case_id,
                passed=False,
                expected=case.expected,
                duration_ms=(time.perf_counter() - started) * 1000.0,
                error=f"{type(exc).__name__}: {exc}",
                tags=sorted(case.tags),
            )

    def run(
        self,
        context: Optional[Mapping[str, Any]] = None,
        *,
        case_ids: Optional[Sequence[str]] = None,
        tags: Optional[Iterable[str]] = None,
        metadata: Optional[Mapping[str, Any]] = None,
    ) -> RegressionRun:
        started_at = _utc_now()
        selected_ids = list(case_ids) if case_ids is not None else sorted(self._cases)
        required_tags = {str(tag) for tag in (tags or ())}
        results: List[RegressionCaseResult] = []
        run_context = dict(context or {})
        for case_id in selected_ids:
            case = self._cases.get(str(case_id))
            if case is None:
                results.append(
                    RegressionCaseResult(
                        case_id=str(case_id),
                        passed=False,
                        expected=True,
                        error="CASE_NOT_FOUND",
                    )
                )
                continue
            if not case.enabled or (required_tags and not required_tags.issubset(case.tags)):
                continue
            results.append(self._run_case(case, run_context))
        run = RegressionRun(
            results=results,
            suite=self.suite,
            started_at=started_at,
            completed_at=_utc_now(),
            metadata=dict(metadata or {}),
        )
        self._history.append(run)
        return run

    run_suite = run

    def history(self, limit: Optional[int] = None) -> List[RegressionRun]:
        values = list(self._history)
        return values[-limit:] if limit is not None else values


RegressionSuite = RegressionRunner


__all__ = [
    "RegressionCase",
    "RegressionCaseResult",
    "RegressionRun",
    "RegressionRunner",
    "RegressionSuite",
]
