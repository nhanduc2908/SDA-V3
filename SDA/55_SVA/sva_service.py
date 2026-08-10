"""Facade for SDA's System Validation & Assurance (SVA) capability."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Dict, Iterable, List, Mapping, Optional, Sequence

from .assurance import AssuranceEngine, AssuranceRun
from .drift import Baseline, DriftDetector, DriftResult
from .regression import Comparator, RegressionRun, RegressionRunner
from .reports import AssuranceReport, ReportGenerator, ReportRepository
from .scoring import AssuranceScore, AssuranceScorer
from .validators import (
    ContractValidator,
    ManifestValidator,
    ValidationResult,
    ValidatorRegistry,
)


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _to_dict(value: Any) -> Any:
    return value.to_dict() if hasattr(value, "to_dict") else value


class ValidationAssuranceService:
    """Coordinate validation, drift, regression, scoring, and reports.

    The facade deliberately returns dictionaries at the public service boundary
    to match the 45-54 service convention.  Component classes remain available
    for callers that need typed result objects.
    """

    SYSTEM_CODE = "SVA"

    def __init__(self, report_dir: Optional[Path] = None) -> None:
        self.validators = ValidatorRegistry()
        self.validators.register("manifest", ManifestValidator())
        self.validators.register("contract", ContractValidator())

        self.assurance = AssuranceEngine()
        self.drift = DriftDetector()
        self.regression = RegressionRunner(suite="SVA")
        self.scorer = AssuranceScorer()
        self.report_generator = ReportGenerator()
        self.reports = ReportRepository(report_dir)

        self._validation_runs = 0
        self._last_run_at: Optional[str] = None
        self._last_status: Optional[str] = None
        self._register_core_assurance_checks()

    # ------------------------------------------------------------------
    # Validation
    # ------------------------------------------------------------------
    def register_validator(self, name: str, validator: Any, *, replace: bool = False) -> bool:
        return self.validators.register(name, validator, replace=replace)

    def validate_manifest(self, manifest: Mapping[str, Any], target: Optional[str] = None) -> Dict[str, Any]:
        system_id = target or str(manifest.get("id", "unknown"))
        result = self.validators.validate("manifest", manifest, system_id)
        self._validation_runs += 1
        return result.to_dict()

    def validate_contract(self, contract: Mapping[str, Any], target: Optional[str] = None) -> Dict[str, Any]:
        system_id = target or str(contract.get("id", "unknown"))
        result = self.validators.validate("contract", contract, system_id)
        self._validation_runs += 1
        return result.to_dict()

    validate = validate_manifest

    # ------------------------------------------------------------------
    # Drift
    # ------------------------------------------------------------------
    def establish_baseline(
        self,
        target: str,
        state: Any,
        metadata: Optional[Mapping[str, Any]] = None,
    ) -> Dict[str, Any]:
        return self.drift.set_baseline(target, state, metadata).to_dict()

    set_baseline = establish_baseline

    def detect_drift(
        self,
        target: str,
        current_state: Any,
        *,
        ignore_paths: Optional[Iterable[str]] = None,
        update_baseline: bool = False,
    ) -> Dict[str, Any]:
        return self.drift.detect(
            target,
            current_state,
            ignore_paths=ignore_paths,
            update_baseline=update_baseline,
        ).to_dict()

    # ------------------------------------------------------------------
    # Regression
    # ------------------------------------------------------------------
    def register_regression_case(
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
        return self.regression.register_case(
            case_id,
            runner,
            expected,
            description=description,
            comparator=comparator,
            tags=tags,
            enabled=enabled,
            metadata=metadata,
            replace=replace,
        )

    add_regression_case = register_regression_case

    def run_regression(
        self,
        context: Optional[Mapping[str, Any]] = None,
        *,
        case_ids: Optional[Sequence[str]] = None,
        tags: Optional[Iterable[str]] = None,
        metadata: Optional[Mapping[str, Any]] = None,
    ) -> Dict[str, Any]:
        return self.regression.run(
            context,
            case_ids=case_ids,
            tags=tags,
            metadata=metadata,
        ).to_dict()

    # ------------------------------------------------------------------
    # Assurance and scoring
    # ------------------------------------------------------------------
    def register_assurance_check(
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
        return self.assurance.register_check(
            name,
            callback,
            description=description,
            critical=critical,
            enabled=enabled,
            metadata=metadata,
            replace=replace,
        )

    def run_checks(
        self,
        target: str,
        context: Optional[Mapping[str, Any]] = None,
        check_names: Optional[Iterable[str]] = None,
    ) -> Dict[str, Any]:
        return self.assurance.run(target, context, check_names).to_dict()

    def calculate_score(
        self,
        *,
        validation: Any = None,
        assurance: Any = None,
        drift: Any = None,
        regression: Any = None,
    ) -> Dict[str, Any]:
        return self.scorer.calculate(validation, assurance, drift, regression).to_dict()

    score = calculate_score

    @staticmethod
    def _validation_check(context: Mapping[str, Any]) -> Dict[str, Any]:
        evidence = context.get("validation")
        if evidence is None:
            return {"skipped": True, "message": "No manifest/contract evidence supplied"}
        data = _to_dict(evidence)
        return {
            "passed": bool(data.get("valid", False)),
            "message": "Contract validation passed" if data.get("valid") else "Contract validation failed",
            "details": data,
        }

    @staticmethod
    def _drift_check(context: Mapping[str, Any]) -> Dict[str, Any]:
        evidence = context.get("drift")
        if evidence is None:
            return {"skipped": True, "message": "No current state supplied"}
        data = _to_dict(evidence)
        if data.get("baseline_missing"):
            return {
                "passed": False,
                "message": "No baseline exists for drift comparison",
                "details": data,
            }
        return {
            "passed": not bool(data.get("drifted")),
            "message": "No drift detected" if not data.get("drifted") else "State drift detected",
            "details": data,
        }

    @staticmethod
    def _regression_check(context: Mapping[str, Any]) -> Dict[str, Any]:
        evidence = context.get("regression")
        if evidence is None:
            return {"skipped": True, "message": "No enabled regression cases"}
        data = _to_dict(evidence)
        return {
            "passed": bool(data.get("passed", False)),
            "message": "Regression suite passed" if data.get("passed") else "Regression suite failed",
            "details": data,
        }

    def _register_core_assurance_checks(self) -> None:
        self.assurance.register_check(
            "contract_validation",
            self._validation_check,
            description="The system manifest satisfies the normalized contract.",
            critical=True,
        )
        self.assurance.register_check(
            "state_drift",
            self._drift_check,
            description="Runtime/configuration state matches its approved baseline.",
            critical=False,
        )
        self.assurance.register_check(
            "regression_suite",
            self._regression_check,
            description="Registered regression cases continue to pass.",
            critical=True,
        )

    # ------------------------------------------------------------------
    # End-to-end report flow
    # ------------------------------------------------------------------
    def run_assurance(
        self,
        target: str,
        *,
        manifest: Optional[Mapping[str, Any]] = None,
        current_state: Any = None,
        regression_context: Optional[Mapping[str, Any]] = None,
        case_ids: Optional[Sequence[str]] = None,
        check_names: Optional[Iterable[str]] = None,
        ignore_paths: Optional[Iterable[str]] = None,
        metadata: Optional[Mapping[str, Any]] = None,
    ) -> Dict[str, Any]:
        validation_result: Optional[ValidationResult] = None
        drift_result: Optional[DriftResult] = None
        regression_result: Optional[RegressionRun] = None

        if manifest is not None:
            validation_result = self.validators.validate("manifest", manifest, target)
            self._validation_runs += 1
        if current_state is not None:
            drift_result = self.drift.detect(target, current_state, ignore_paths=ignore_paths)
        if self.regression.count(enabled_only=True) or case_ids is not None:
            regression_result = self.regression.run(
                regression_context,
                case_ids=case_ids,
                metadata=metadata,
            )

        evidence = {
            "validation": validation_result,
            "drift": drift_result,
            "regression": regression_result,
        }
        assurance_result: AssuranceRun = self.assurance.run(
            target,
            evidence,
            check_names,
            metadata,
        )
        score_result: AssuranceScore = self.scorer.calculate(
            validation_result,
            assurance_result,
            drift_result,
            regression_result,
        )
        report: AssuranceReport = self.report_generator.create(
            target,
            validation=validation_result,
            assurance=assurance_result,
            drift=drift_result,
            regression=regression_result,
            score=score_result,
            metadata=metadata,
        )
        self.reports.save(report)
        self._last_run_at = report.created_at
        self._last_status = report.status
        return report.to_dict()

    assure = run_assurance

    def get_report(self, report_id: str) -> Optional[Dict[str, Any]]:
        report = self.reports.get(report_id)
        if report is None:
            return None
        return report.to_dict() if isinstance(report, AssuranceReport) else dict(report)

    def list_reports(
        self,
        *,
        target: Optional[str] = None,
        status: Optional[str] = None,
    ) -> List[Dict[str, Any]]:
        return [
            report.to_dict() if isinstance(report, AssuranceReport) else dict(report)
            for report in self.reports.list_reports(target=target, status=status)
        ]

    # ------------------------------------------------------------------
    # Standard SDA service contract
    # ------------------------------------------------------------------
    def get_stats(self) -> Dict[str, Any]:
        return {
            "system": self.SYSTEM_CODE,
            "status": "healthy",
            "validators": self.validators.count(),
            "validation_runs": self._validation_runs,
            "assurance_checks": self.assurance.count(),
            "assurance_runs": len(self.assurance.history()),
            "baselines": self.drift.count(),
            "drift_checks": len(self.drift.history()),
            "regression_cases": self.regression.count(),
            "regression_runs": len(self.regression.history()),
            "reports": self.reports.count(),
            "last_assurance_at": self._last_run_at,
            "last_assurance_status": self._last_status,
            "timestamp": _utc_now(),
        }

    def health_check(self) -> Dict[str, Any]:
        checks = {
            "validator_registry": self.validators.get("manifest") is not None,
            "assurance_engine": self.assurance.count() >= 3,
            "drift_detector": self.drift is not None,
            "regression_runner": self.regression is not None,
            "scoring_engine": self.scorer is not None,
            "report_repository": self.reports is not None,
        }
        healthy = all(checks.values())
        return {
            "status": "healthy" if healthy else "degraded",
            "system": self.SYSTEM_CODE,
            "checks": checks,
            "timestamp": _utc_now(),
        }


SVAService = ValidationAssuranceService
SystemValidationAssuranceService = ValidationAssuranceService
SystemValidationAndAssuranceService = ValidationAssuranceService


__all__ = [
    "ValidationAssuranceService",
    "SVAService",
    "SystemValidationAssuranceService",
    "SystemValidationAndAssuranceService",
]
