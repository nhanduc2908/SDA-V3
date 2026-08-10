"""Immutable baselines and deterministic configuration/state drift detection."""

from __future__ import annotations

import copy
import fnmatch
import hashlib
import json
import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Optional


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _json_default(value: Any) -> Any:
    if isinstance(value, Path):
        return str(value)
    if isinstance(value, set):
        return sorted(value, key=str)
    if hasattr(value, "to_dict"):
        return value.to_dict()
    return repr(value)


def _fingerprint(value: Any) -> str:
    canonical = json.dumps(
        value,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        default=_json_default,
    )
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class Baseline:
    target: str
    value: Any
    baseline_id: str = field(default_factory=lambda: f"bl-{uuid.uuid4().hex[:12]}")
    fingerprint: str = ""
    created_at: str = field(default_factory=_utc_now)
    metadata: Mapping[str, Any] = field(default_factory=dict)

    def to_dict(self, *, include_value: bool = False) -> Dict[str, Any]:
        data = {
            "baseline_id": self.baseline_id,
            "target": self.target,
            "fingerprint": self.fingerprint,
            "created_at": self.created_at,
            "metadata": dict(self.metadata),
        }
        if include_value:
            data["value"] = copy.deepcopy(self.value)
        return data


@dataclass(frozen=True)
class DriftChange:
    path: str
    change_type: str
    baseline_value: Any = None
    current_value: Any = None

    def to_dict(self) -> Dict[str, Any]:
        return {
            "path": self.path,
            "change_type": self.change_type,
            "baseline_value": copy.deepcopy(self.baseline_value),
            "current_value": copy.deepcopy(self.current_value),
        }


@dataclass
class DriftResult:
    target: str
    baseline_id: Optional[str]
    baseline_fingerprint: Optional[str]
    current_fingerprint: str
    changes: List[DriftChange] = field(default_factory=list)
    checked_at: str = field(default_factory=_utc_now)
    baseline_missing: bool = False

    @property
    def drifted(self) -> bool:
        return bool(self.changes)

    @property
    def change_count(self) -> int:
        return len(self.changes)

    @property
    def severity(self) -> str:
        if self.baseline_missing:
            return "unknown"
        if not self.changes:
            return "none"
        if any(change.change_type == "type_changed" for change in self.changes):
            return "high"
        if len(self.changes) >= 10:
            return "high"
        if len(self.changes) >= 3:
            return "medium"
        return "low"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "target": self.target,
            "baseline_id": self.baseline_id,
            "baseline_fingerprint": self.baseline_fingerprint,
            "current_fingerprint": self.current_fingerprint,
            "baseline_missing": self.baseline_missing,
            "drifted": self.drifted,
            "has_drift": self.drifted,
            "change_count": self.change_count,
            "severity": self.severity,
            "changes": [change.to_dict() for change in self.changes],
            "checked_at": self.checked_at,
        }


class DriftDetector:
    """Store target baselines and compare nested JSON-like states."""

    def __init__(self) -> None:
        self._baselines: Dict[str, Baseline] = {}
        self._history: List[DriftResult] = []

    def set_baseline(
        self,
        target: str,
        value: Any,
        metadata: Optional[Mapping[str, Any]] = None,
    ) -> Baseline:
        normalized = str(target).strip()
        if not normalized:
            raise ValueError("Baseline target is required")
        stored = copy.deepcopy(value)
        baseline = Baseline(
            target=normalized,
            value=stored,
            fingerprint=_fingerprint(stored),
            metadata=dict(metadata or {}),
        )
        self._baselines[normalized] = baseline
        return baseline

    establish_baseline = set_baseline
    record_baseline = set_baseline

    def get_baseline(self, target: str) -> Optional[Baseline]:
        return self._baselines.get(str(target).strip())

    def remove_baseline(self, target: str) -> bool:
        return self._baselines.pop(str(target).strip(), None) is not None

    def count(self) -> int:
        return len(self._baselines)

    def list_baselines(self) -> List[Dict[str, Any]]:
        return [self._baselines[target].to_dict() for target in sorted(self._baselines)]

    @staticmethod
    def _ignored(path: str, patterns: Iterable[str]) -> bool:
        for pattern in patterns:
            normalized = str(pattern).strip()
            if not normalized:
                continue
            if fnmatch.fnmatchcase(path, normalized):
                return True
            prefix = normalized.rstrip(".*")
            if prefix and (path.startswith(prefix + ".") or path.startswith(prefix + "[")):
                return True
        return False

    def _compare(
        self,
        baseline: Any,
        current: Any,
        path: str,
        ignore_paths: Iterable[str],
        changes: List[DriftChange],
    ) -> None:
        if self._ignored(path, ignore_paths):
            return
        if type(baseline) is not type(current):
            changes.append(DriftChange(path, "type_changed", baseline, current))
            return
        if isinstance(baseline, Mapping):
            baseline_keys = set(baseline)
            current_keys = set(current)
            for key in sorted(baseline_keys - current_keys, key=str):
                child = f"{path}.{key}"
                if not self._ignored(child, ignore_paths):
                    changes.append(DriftChange(child, "removed", baseline[key], None))
            for key in sorted(current_keys - baseline_keys, key=str):
                child = f"{path}.{key}"
                if not self._ignored(child, ignore_paths):
                    changes.append(DriftChange(child, "added", None, current[key]))
            for key in sorted(baseline_keys & current_keys, key=str):
                self._compare(
                    baseline[key],
                    current[key],
                    f"{path}.{key}",
                    ignore_paths,
                    changes,
                )
            return
        if isinstance(baseline, (list, tuple)):
            common_length = min(len(baseline), len(current))
            for index in range(common_length):
                self._compare(
                    baseline[index],
                    current[index],
                    f"{path}[{index}]",
                    ignore_paths,
                    changes,
                )
            for index in range(common_length, len(baseline)):
                child = f"{path}[{index}]"
                if not self._ignored(child, ignore_paths):
                    changes.append(DriftChange(child, "removed", baseline[index], None))
            for index in range(common_length, len(current)):
                child = f"{path}[{index}]"
                if not self._ignored(child, ignore_paths):
                    changes.append(DriftChange(child, "added", None, current[index]))
            return
        if baseline != current:
            changes.append(DriftChange(path, "changed", baseline, current))

    def detect(
        self,
        target: str,
        current: Any,
        *,
        ignore_paths: Optional[Iterable[str]] = None,
        update_baseline: bool = False,
    ) -> DriftResult:
        normalized = str(target).strip()
        baseline = self.get_baseline(normalized)
        current_copy = copy.deepcopy(current)
        current_fingerprint = _fingerprint(current_copy)
        if baseline is None:
            result = DriftResult(
                target=normalized,
                baseline_id=None,
                baseline_fingerprint=None,
                current_fingerprint=current_fingerprint,
                baseline_missing=True,
            )
        else:
            changes: List[DriftChange] = []
            self._compare(baseline.value, current_copy, "$", tuple(ignore_paths or ()), changes)
            result = DriftResult(
                target=normalized,
                baseline_id=baseline.baseline_id,
                baseline_fingerprint=baseline.fingerprint,
                current_fingerprint=current_fingerprint,
                changes=changes,
            )
        self._history.append(result)
        if update_baseline:
            self.set_baseline(normalized, current_copy)
        return result

    detect_drift = detect

    def history(self, limit: Optional[int] = None) -> List[DriftResult]:
        values = list(self._history)
        return values[-limit:] if limit is not None else values


DriftMonitor = DriftDetector


__all__ = [
    "Baseline",
    "DriftChange",
    "DriftResult",
    "DriftDetector",
    "DriftMonitor",
]
