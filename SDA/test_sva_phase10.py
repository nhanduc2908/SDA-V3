"""Focused Phase 10 tests for 55_SVA."""

from __future__ import annotations

import importlib
import json
import sys
from pathlib import Path


BASE = Path(__file__).resolve().parent
if str(BASE) not in sys.path:
    sys.path.insert(0, str(BASE))

SVA = importlib.import_module("55_SVA")
MANIFEST_PATH = BASE / "55_SVA" / "manifest.json"


def load_manifest() -> dict:
    return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))


def test_manifest_is_normalized_and_hub_loadable():
    manifest = load_manifest()
    result = SVA.ManifestValidator().validate(manifest)

    assert result.valid, result.to_dict()
    assert manifest["id"] == "SVA"
    assert manifest["group"] == "sva"
    assert manifest["subsystems"] == [
        "validators",
        "assurance",
        "drift",
        "regression",
        "scoring",
        "reports",
    ]
    assert set(manifest["dependencies"]) == {"CMS", "EMS", "DGS", "VGS"}
    assert all(permission.startswith("SVA.") for permission in manifest["permissions"])

    loader_module = importlib.import_module("10_HUB.discovery.manifest_loader")
    contract = loader_module.ManifestLoader().load_and_parse(MANIFEST_PATH)
    assert contract is not None
    assert contract.id == "SVA"
    assert contract.runtime.entry == "sva_service.py"
    assert contract.runtime.dependencies == manifest["dependencies"]
    assert contract.health.endpoint == "/api/sva/health"
    assert contract.navigation.route == "/sva"


def test_validators_report_structured_findings_and_isolate_plugins():
    invalid = load_manifest()
    invalid.pop("id")
    invalid["version"] = "latest"
    invalid["apis"] = ["relative"]
    invalid["permissions"] = ["bad permission"]
    invalid["health"]["timeout"] = 0

    result = SVA.ManifestValidator().validate(invalid, target="broken")
    codes = {issue.code for issue in result.issues}
    assert not result.valid
    assert {
        "REQUIRED_FIELD_MISSING",
        "INVALID_VERSION",
        "INVALID_API_PATH",
        "INVALID_PERMISSION",
        "INVALID_HEALTH_TIMING",
    }.issubset(codes)
    assert result.error_count >= 5

    registry = SVA.ValidatorRegistry()
    assert registry.register("positive", lambda payload: payload["value"] > 0)
    assert not registry.register("positive", lambda payload: True)
    assert registry.validate("positive", {"value": 1}, "sample").valid
    assert not registry.validate("positive", {"value": -1}, "sample").valid

    def exploding(_payload):
        raise RuntimeError("isolated validator failure")

    registry.register("exploding", exploding)
    plugin_result = registry.validate("exploding", {}, "sample")
    assert not plugin_result.valid
    assert plugin_result.issues[0].code == "VALIDATOR_EXECUTION_ERROR"


def test_drift_baselines_are_immutable_and_nested_changes_are_deterministic():
    detector = SVA.DriftDetector()
    original = {
        "version": 1,
        "features": {"enabled": True, "limits": [10, 20]},
        "volatile": "first",
    }
    baseline = detector.set_baseline("system-a", original, {"approved_by": "qa"})
    original["features"]["limits"][0] = 999

    unchanged = detector.detect(
        "system-a",
        {
            "version": 1,
            "features": {"enabled": True, "limits": [10, 20]},
            "volatile": "second",
        },
        ignore_paths=["$.volatile"],
    )
    assert not unchanged.drifted
    assert unchanged.baseline_id == baseline.baseline_id

    changed = detector.detect(
        "system-a",
        {
            "version": 2,
            "features": {"enabled": False, "limits": [10, 20, 30]},
            "new_field": "added",
            "volatile": "third",
        },
        ignore_paths=["$.volatile"],
    )
    assert changed.drifted
    assert changed.change_count == 4
    assert [item.path for item in changed.changes] == [
        "$.new_field",
        "$.features.enabled",
        "$.features.limits[2]",
        "$.version",
    ]
    assert detector.detect("missing", {}).baseline_missing


def test_regression_and_assurance_capture_failures_without_aborting():
    runner = SVA.RegressionRunner("phase10")
    runner.register_case("constant", lambda: True)
    runner.register_case("context", lambda context: context["version"], expected=3, tags={"smoke"})
    runner.register_case("mismatch", lambda: 1, expected=2)

    def exploding_case():
        raise ValueError("expected test error")

    runner.register_case("error", exploding_case)
    run = runner.run({"version": 3})
    assert run.total_cases == 4
    assert run.passed_cases == 2
    assert not run.passed
    assert next(item for item in run.results if item.case_id == "error").error.startswith("ValueError")

    smoke_run = runner.run({"version": 3}, tags={"smoke"})
    assert smoke_run.total_cases == 1
    assert smoke_run.passed

    engine = SVA.AssuranceEngine()
    engine.register_check("ok", lambda context: {"passed": context["ready"]})
    engine.register_check("boom", lambda: 1 / 0, critical=False)
    assurance = engine.run("SVA", {"ready": True})
    assert assurance.total_checks == 2
    assert assurance.passed_checks == 1
    assert not assurance.passed
    assert next(item for item in assurance.results if item.name == "boom").error == "division by zero"


def test_scoring_normalizes_available_evidence():
    scorer = SVA.AssuranceScorer()
    perfect = scorer.calculate(
        {"valid": True, "error_count": 0, "warning_count": 0},
        {"total_checks": 3, "executed_checks": 3, "passed_checks": 3, "pass_rate": 100},
        {"baseline_missing": False, "change_count": 0, "drifted": False},
        {"total_cases": 2, "passed_cases": 2, "pass_rate": 100},
    )
    assert perfect.total == 100
    assert perfect.grade == "A"
    assert perfect.status == "assured"
    assert perfect.passed

    partial = scorer.calculate(
        validation={"valid": False, "error_count": 2, "warning_count": 1},
        drift={"baseline_missing": True, "change_count": 0},
    )
    assert 0 < partial.total < scorer.pass_threshold
    assert sum(component.weight for component in partial.components) == 1.0


def test_sva_service_runs_end_to_end_and_persists_report(tmp_path):
    service = SVA.ValidationAssuranceService(report_dir=tmp_path / "reports")
    manifest = load_manifest()
    state = {"version": "1.0.0", "enabled": True, "policy": {"mode": "strict"}}

    baseline = service.establish_baseline("SVA", state, {"source": "approved"})
    assert baseline["target"] == "SVA"
    service.register_regression_case(
        "service-health",
        lambda context: context["health"],
        expected="healthy",
        tags={"smoke"},
    )

    report = service.run_assurance(
        "SVA",
        manifest=manifest,
        current_state=state,
        regression_context={"health": "healthy"},
        metadata={"release": "1.0.0"},
    )
    assert report["status"] == "assured"
    assert report["summary"]["score"] == 100
    assert report["sections"]["validation"]["valid"]
    assert not report["sections"]["drift"]["drifted"]
    assert report["sections"]["regression"]["passed"]
    assert report["sections"]["assurance"]["passed"]
    json.dumps(report)

    report_id = report["report_id"]
    assert service.get_report(report_id) == report
    assert (tmp_path / "reports" / f"{report_id}.json").is_file()
    assert len(service.list_reports(target="SVA")) == 1
    reloaded_repository = SVA.ReportRepository(tmp_path / "reports")
    assert reloaded_repository.count() == 1
    assert reloaded_repository.get(report_id) == report

    drifted = service.detect_drift(
        "SVA",
        {"version": "1.0.1", "enabled": True, "policy": {"mode": "strict"}},
    )
    assert drifted["drifted"]
    assert drifted["changes"][0]["path"] == "$.version"

    stats = service.get_stats()
    assert stats["system"] == "SVA"
    assert stats["reports"] == 1
    assert stats["baselines"] == 1
    assert stats["regression_cases"] == 1
    health = service.health_check()
    assert health["status"] == "healthy"
    assert all(health["checks"].values())


if __name__ == "__main__":
    try:
        import pytest
    except ModuleNotFoundError:
        import tempfile

        direct_tests = [
            test_manifest_is_normalized_and_hub_loadable,
            test_validators_report_structured_findings_and_isolate_plugins,
            test_drift_baselines_are_immutable_and_nested_changes_are_deterministic,
            test_regression_and_assurance_capture_failures_without_aborting,
            test_scoring_normalizes_available_evidence,
        ]
        for direct_test in direct_tests:
            direct_test()
        with tempfile.TemporaryDirectory() as temporary:
            test_sva_service_runs_end_to_end_and_persists_report(Path(temporary))
        print("sva_phase10: 6 passed")
        raise SystemExit(0)
    else:
        raise SystemExit(pytest.main([__file__, "-q"]))
