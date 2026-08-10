"""
MANIFEST VALIDATOR - Kiểm tra hợp lệ System Contract

Trước khi hệ thống được đăng ký, manifest phải vượt qua:
- schema validation
- dependency validation
- permission validation
- navigation validation
- health validation
"""

from __future__ import annotations

from typing import Dict, Any, List, Optional
from dataclasses import dataclass, field

from .system_contract import SystemContract


@dataclass
class ValidationReport:
    """Kết quả validation."""
    valid: bool = True
    errors: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)

    def add_error(self, msg: str):
        self.valid = False
        self.errors.append(msg)

    def add_warning(self, msg: str):
        self.warnings.append(msg)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "valid": self.valid,
            "errors": self.errors,
            "warnings": self.warnings,
        }


class ManifestValidator:
    """Validator cho System Contract."""

    REQUIRED_FIELDS = ["id", "name"]

    def validate(self, manifest: Dict[str, Any]) -> ValidationReport:
        """Validate một manifest dict."""
        report = ValidationReport()

        if not isinstance(manifest, dict):
            report.add_error("Manifest phải là một dict/object.")
            return report

        # 1) Schema / required fields
        for field_name in self.REQUIRED_FIELDS:
            val = manifest.get(field_name)
            if not val or not str(val).strip():
                report.add_error(f"Thiếu trường bắt buộc: '{field_name}'.")

        # 2) Navigation validation
        nav = manifest.get("navigation", {})
        if manifest.get("id") and not nav.get("route"):
            report.add_error("navigation.route là bắt buộc.")

        # 3) Health validation
        health = manifest.get("health", {})
        if manifest.get("id") and not health.get("endpoint"):
            report.add_warning("health.endpoint chưa được khai báo.")

        # 4) Permission validation
        perms = manifest.get("permissions", [])
        if not perms:
            report.add_warning("Chưa khai báo permissions.")

        # 5) Dependency validation (chỉ cảnh báo vòng lặp ở đây)
        deps = manifest.get("dependencies", [])
        if manifest.get("id") in deps:
            report.add_error(f"Hệ thống '{manifest.get('id')}' không thể phụ thuộc chính nó.")

        return report

    def validate_contract(self, contract: SystemContract) -> ValidationReport:
        """Validate trực tiếp một SystemContract."""
        return self.validate(contract.to_dict())

    def try_parse(self, manifest: Dict[str, Any]) -> Optional[SystemContract]:
        """Cố gắng parse manifest. Trả None nếu lỗi."""
        report = self.validate(manifest)
        if not report.valid:
            return None
        try:
            return SystemContract.from_dict(manifest)
        except Exception:
            return None
