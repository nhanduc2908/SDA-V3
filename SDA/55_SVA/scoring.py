"""Normalized weighted assurance scoring."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Dict, List, Mapping, Optional


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _field(value: Any, name: str, default: Any = None) -> Any:
    if value is None:
        return default
    if isinstance(value, Mapping):
        return value.get(name, default)
    return getattr(value, name, default)


@dataclass(frozen=True)
class ScoreComponent:
    name: str
    score: float
    weight: float
    details: Mapping[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "score": round(self.score, 2),
            "weight": round(self.weight, 4),
            "details": dict(self.details),
        }


@dataclass
class AssuranceScore:
    total: float
    grade: str
    status: str
    components: List[ScoreComponent]
    threshold: float = 80.0
    generated_at: str = field(default_factory=_utc_now)

    @property
    def passed(self) -> bool:
        return self.total >= self.threshold

    def to_dict(self) -> Dict[str, Any]:
        return {
            "total": round(self.total, 2),
            "score": round(self.total, 2),
            "grade": self.grade,
            "status": self.status,
            "threshold": self.threshold,
            "passed": self.passed,
            "components": [component.to_dict() for component in self.components],
            "generated_at": self.generated_at,
        }


class AssuranceScorer:
    """Calculate a 0-100 score from available SVA evidence."""

    DEFAULT_WEIGHTS = {
        "validation": 0.30,
        "assurance": 0.25,
        "drift": 0.20,
        "regression": 0.25,
    }

    def __init__(
        self,
        weights: Optional[Mapping[str, float]] = None,
        *,
        pass_threshold: float = 80.0,
    ) -> None:
        configured = dict(self.DEFAULT_WEIGHTS)
        if weights:
            configured.update({str(key): float(value) for key, value in weights.items()})
        if any(value < 0 for value in configured.values()) or not any(configured.values()):
            raise ValueError("Scoring weights must be non-negative with at least one positive value")
        self.weights = configured
        self.pass_threshold = float(pass_threshold)

    @staticmethod
    def _validation_score(value: Any) -> tuple[float, Dict[str, Any]]:
        error_count = int(_field(value, "error_count", 0) or 0)
        warning_count = int(_field(value, "warning_count", 0) or 0)
        valid = bool(_field(value, "valid", error_count == 0))
        score = max(0.0, 100.0 - (error_count * 30.0) - (warning_count * 5.0))
        if not valid and error_count == 0:
            score = min(score, 50.0)
        return score, {
            "valid": valid,
            "error_count": error_count,
            "warning_count": warning_count,
        }

    @staticmethod
    def _assurance_score(value: Any) -> tuple[float, Dict[str, Any]]:
        executed = int(_field(value, "executed_checks", _field(value, "total_checks", 0)) or 0)
        passed = int(_field(value, "passed_checks", 0) or 0)
        pass_rate = _field(value, "pass_rate", None)
        score = float(pass_rate) if pass_rate is not None else ((passed / executed) * 100.0 if executed else 0.0)
        return score, {"executed_checks": executed, "passed_checks": passed}

    @staticmethod
    def _drift_score(value: Any) -> tuple[float, Dict[str, Any]]:
        baseline_missing = bool(_field(value, "baseline_missing", False))
        change_count = int(_field(value, "change_count", 0) or 0)
        if baseline_missing:
            score = 50.0
        else:
            score = max(0.0, 100.0 - (change_count * 15.0))
        return score, {
            "baseline_missing": baseline_missing,
            "change_count": change_count,
            "drifted": bool(_field(value, "drifted", _field(value, "has_drift", change_count > 0))),
        }

    @staticmethod
    def _regression_score(value: Any) -> tuple[float, Dict[str, Any]]:
        total = int(_field(value, "total_cases", 0) or 0)
        passed = int(_field(value, "passed_cases", 0) or 0)
        pass_rate = _field(value, "pass_rate", None)
        score = float(pass_rate) if pass_rate is not None else ((passed / total) * 100.0 if total else 0.0)
        return score, {"total_cases": total, "passed_cases": passed}

    @staticmethod
    def _grade(score: float) -> str:
        if score >= 90:
            return "A"
        if score >= 80:
            return "B"
        if score >= 70:
            return "C"
        if score >= 60:
            return "D"
        return "F"

    def calculate(
        self,
        validation: Any = None,
        assurance: Any = None,
        drift: Any = None,
        regression: Any = None,
    ) -> AssuranceScore:
        raw_components = {
            "validation": validation,
            "assurance": assurance,
            "drift": drift,
            "regression": regression,
        }
        calculators = {
            "validation": self._validation_score,
            "assurance": self._assurance_score,
            "drift": self._drift_score,
            "regression": self._regression_score,
        }
        available_weight = sum(
            self.weights[name]
            for name, value in raw_components.items()
            if value is not None and self.weights.get(name, 0) > 0
        )
        components: List[ScoreComponent] = []
        total = 0.0
        if available_weight:
            for name, value in raw_components.items():
                if value is None or self.weights.get(name, 0) <= 0:
                    continue
                component_score, details = calculators[name](value)
                normalized_weight = self.weights[name] / available_weight
                component_score = min(100.0, max(0.0, component_score))
                components.append(
                    ScoreComponent(name, component_score, normalized_weight, details)
                )
                total += component_score * normalized_weight
        total = round(total, 2)
        status = "assured" if total >= self.pass_threshold else ("conditional" if total >= 60 else "failed")
        return AssuranceScore(
            total=total,
            grade=self._grade(total),
            status=status,
            components=components,
            threshold=self.pass_threshold,
        )

    score = calculate


ScoringEngine = AssuranceScorer


__all__ = [
    "ScoreComponent",
    "AssuranceScore",
    "AssuranceScorer",
    "ScoringEngine",
]
