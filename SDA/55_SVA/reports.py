"""Structured assurance reports with optional local JSON persistence."""

from __future__ import annotations

import json
import re
import uuid
from dataclasses import asdict, dataclass, field, is_dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Union


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _serializable(value: Any) -> Any:
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    if hasattr(value, "to_dict") and callable(value.to_dict):
        return _serializable(value.to_dict())
    if is_dataclass(value):
        return _serializable(asdict(value))
    if isinstance(value, Mapping):
        return {str(key): _serializable(item) for key, item in value.items()}
    if isinstance(value, (list, tuple, set)):
        return [_serializable(item) for item in value]
    if isinstance(value, Path):
        return str(value)
    return repr(value)


@dataclass
class AssuranceReport:
    target: str
    status: str
    summary: Dict[str, Any]
    sections: Dict[str, Any]
    report_id: str = field(default_factory=lambda: f"sva-{uuid.uuid4().hex[:12]}")
    created_at: str = field(default_factory=_utc_now)
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "report_id": self.report_id,
            "target": self.target,
            "status": self.status,
            "summary": _serializable(self.summary),
            "sections": _serializable(self.sections),
            "created_at": self.created_at,
            "metadata": _serializable(self.metadata),
        }


class ReportGenerator:
    """Build a stable report schema from SVA evidence objects or mappings."""

    def create(
        self,
        target: str,
        *,
        validation: Any = None,
        assurance: Any = None,
        drift: Any = None,
        regression: Any = None,
        score: Any = None,
        metadata: Optional[Mapping[str, Any]] = None,
    ) -> AssuranceReport:
        sections = {
            name: _serializable(value)
            for name, value in {
                "validation": validation,
                "assurance": assurance,
                "drift": drift,
                "regression": regression,
                "score": score,
            }.items()
            if value is not None
        }
        score_data = sections.get("score", {})
        status = str(score_data.get("status", "unknown")) if isinstance(score_data, Mapping) else "unknown"
        summary = {
            "score": score_data.get("score", score_data.get("total", 0)) if isinstance(score_data, Mapping) else 0,
            "grade": score_data.get("grade", "N/A") if isinstance(score_data, Mapping) else "N/A",
            "passed": bool(score_data.get("passed", False)) if isinstance(score_data, Mapping) else False,
            "validation_valid": (
                sections.get("validation", {}).get("valid")
                if isinstance(sections.get("validation"), Mapping)
                else None
            ),
            "drift_detected": (
                sections.get("drift", {}).get("drifted")
                if isinstance(sections.get("drift"), Mapping)
                else None
            ),
            "regression_passed": (
                sections.get("regression", {}).get("passed")
                if isinstance(sections.get("regression"), Mapping)
                else None
            ),
        }
        return AssuranceReport(
            target=str(target),
            status=status,
            summary=summary,
            sections=sections,
            metadata=dict(metadata or {}),
        )

    generate = create


StoredReport = Union[AssuranceReport, Dict[str, Any]]


class ReportRepository:
    """In-memory report repository; optionally mirrors reports to a local folder."""

    _SAFE_ID = re.compile(r"[^A-Za-z0-9_.-]+")

    def __init__(self, root: Optional[Path] = None) -> None:
        self.root = Path(root).resolve() if root is not None else None
        self._reports: Dict[str, StoredReport] = {}
        self._load_existing()

    def _load_existing(self) -> None:
        if self.root is None or not self.root.is_dir():
            return
        for path in sorted(self.root.glob("*.json")):
            try:
                if path.resolve().parent != self.root:
                    continue
                data = json.loads(path.read_text(encoding="utf-8"))
                report_id = data.get("report_id") if isinstance(data, Mapping) else None
                if report_id:
                    self._reports[str(report_id)] = dict(data)
            except (OSError, ValueError, TypeError, json.JSONDecodeError):
                continue

    def _path_for(self, report_id: str) -> Path:
        assert self.root is not None
        safe_id = self._SAFE_ID.sub("_", report_id).strip("._")
        if not safe_id:
            raise ValueError("Invalid report id")
        path = (self.root / f"{safe_id}.json").resolve()
        if self.root != path.parent:
            raise ValueError("Report path escaped repository root")
        return path

    def save(self, report: AssuranceReport) -> AssuranceReport:
        self._reports[report.report_id] = report
        if self.root is not None:
            self.root.mkdir(parents=True, exist_ok=True)
            target = self._path_for(report.report_id)
            temporary = target.with_suffix(".json.tmp")
            temporary.write_text(
                json.dumps(report.to_dict(), ensure_ascii=False, indent=2),
                encoding="utf-8",
            )
            temporary.replace(target)
        return report

    def get(self, report_id: str) -> Optional[StoredReport]:
        report = self._reports.get(report_id)
        if report is not None:
            return report
        if self.root is None:
            return None
        path = self._path_for(report_id)
        if not path.is_file():
            return None
        loaded = json.loads(path.read_text(encoding="utf-8"))
        self._reports[report_id] = loaded
        return loaded

    def list_reports(
        self,
        *,
        target: Optional[str] = None,
        status: Optional[str] = None,
    ) -> List[StoredReport]:
        reports = list(self._reports.values())

        def value(report: StoredReport, key: str) -> Any:
            return report.get(key) if isinstance(report, Mapping) else getattr(report, key)

        if target is not None:
            reports = [report for report in reports if value(report, "target") == target]
        if status is not None:
            reports = [report for report in reports if value(report, "status") == status]
        return sorted(reports, key=lambda report: str(value(report, "created_at")), reverse=True)

    def delete(self, report_id: str) -> bool:
        existed = self._reports.pop(report_id, None) is not None
        if self.root is not None:
            path = self._path_for(report_id)
            if path.is_file():
                path.unlink()
                existed = True
        return existed

    def count(self) -> int:
        return len(self._reports)


ReportStore = ReportRepository


__all__ = [
    "AssuranceReport",
    "ReportGenerator",
    "ReportRepository",
    "ReportStore",
]
