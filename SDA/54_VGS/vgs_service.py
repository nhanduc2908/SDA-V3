# ============================================================
# 54_VGS - Validation & Governance System Service
# Kiểm tra tuân thủ, validation, governance, policy audit
# ============================================================
from __future__ import annotations

import uuid
from datetime import datetime
from typing import Dict, Any, List, Optional


class ValidationRule:
    """Model quy tắc validation."""

    def __init__(self, rule_id: str, name: str, description: str,
                 severity: str = "medium"):
        self.rule_id = rule_id
        self.name = name
        self.description = description
        self.severity = severity  # low / medium / high / critical
        self.enabled = True
        self.created_at = datetime.now().isoformat()


class GovernancePolicy:
    """Model chính sách governance."""

    def __init__(self, policy_id: str, name: str, description: str,
                 scope: str = "global"):
        self.policy_id = policy_id
        self.name = name
        self.description = description
        self.scope = scope
        self.enabled = True
        self.created_at = datetime.now().isoformat()


class ValidationService:
    """Dịch vụ validation & governance (VGS)."""

    def __init__(self):
        self._rules: Dict[str, ValidationRule] = {}
        self._policies: Dict[str, GovernancePolicy] = {}
        self._violations: List[Dict[str, Any]] = []

    def add_rule(self, rule_id: str, name: str, description: str,
                 severity: str = "medium") -> bool:
        """Thêm quy tắc validation."""
        self._rules[rule_id] = ValidationRule(rule_id, name, description, severity)
        return True

    def add_policy(self, policy_id: str, name: str, description: str,
                   scope: str = "global") -> bool:
        """Thêm chính sách governance."""
        self._policies[policy_id] = GovernancePolicy(policy_id, name, description, scope)
        return True

    def validate_manifest(self, manifest: Dict[str, Any]) -> Dict[str, Any]:
        """Validate manifest dựa trên quy tắc."""
        required_fields = ["id", "name", "version", "runtime", "navigation"]
        missing = [f for f in required_fields if f not in manifest]
        result = {
            "valid": len(missing) == 0,
            "missing_fields": missing,
            "timestamp": datetime.now().isoformat(),
        }
        if missing:
            self._violations.append({
                "type": "manifest",
                "target": manifest.get("id", "unknown"),
                "issue": f"Missing fields: {', '.join(missing)}",
                "severity": "high",
                "timestamp": datetime.now().isoformat(),
            })
        return result

    def check_compliance(self, system_code: str, permissions: List[str]) -> Dict[str, Any]:
        """Kiểm tra tuân thủ quyền."""
        required = [p for p, r in self._rules.items() if r.severity == "critical"]
        violations = [r for r in required if r not in permissions]
        return {
            "system_code": system_code,
            "compliant": len(violations) == 0,
            "violations": violations,
            "timestamp": datetime.now().isoformat(),
        }

    def get_violations(self) -> List[Dict[str, Any]]:
        """Lấy danh sách vi phạm."""
        return self._violations

    def get_stats(self) -> Dict[str, Any]:
        return {
            "system": "VGS",
            "status": "healthy",
            "rules": len(self._rules),
            "policies": len(self._policies),
            "violations": len(self._violations),
            "timestamp": datetime.now().isoformat(),
        }

    def health_check(self) -> Dict[str, Any]:
        return {
            "status": "healthy",
            "system": "VGS",
            "timestamp": datetime.now().isoformat(),
        }
