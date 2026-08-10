# ============================================================
# 46_PMS - Platform Management System Service
# Subsystems: 46.1_SRO (System Release Orchestration)
#             46.2_DGI (Deployment & Governance Intelligence)
# ============================================================
from __future__ import annotations

import uuid
from datetime import datetime
from typing import Dict, Any, List, Optional

from .core import SystemRecord, DeploymentRecord, SystemRecordRegistry


# ============================================================
# 46.1_SRO - System Release Orchestration
# ============================================================
class ReleaseOrchestrator:
    """Subsystem SRO: điều phối release hệ thống."""

    def __init__(self):
        self._releases: Dict[str, Dict[str, Any]] = {}

    def create_release(self, system_code: str, version: str,
                       changelog: str = "") -> Dict[str, Any]:
        """Tạo phiên bản release."""
        release_id = str(uuid.uuid4())[:12]
        release = {
            "release_id": release_id,
            "system_code": system_code,
            "version": version,
            "changelog": changelog,
            "status": "draft",  # draft -> built -> tested -> released
            "created_at": datetime.now().isoformat(),
        }
        self._releases[release_id] = release
        return release

    def promote_release(self, release_id: str, to_status: str) -> bool:
        """Thăng cấp trạng thái release."""
        rel = self._releases.get(release_id)
        if not rel:
            return False
        rel["status"] = to_status
        return True

    def get_release(self, release_id: str) -> Optional[Dict[str, Any]]:
        """Lấy thông tin release."""
        return self._releases.get(release_id)

    def list_releases(self, system_code: str = None) -> List[Dict[str, Any]]:
        """Danh sách release."""
        if system_code:
            return [r for r in self._releases.values() if r["system_code"] == system_code]
        return list(self._releases.values())

    def count(self) -> int:
        return len(self._releases)


# ============================================================
# 46.2_DGI - Deployment & Governance Intelligence
# ============================================================
class DeploymentGovernance:
    """Subsystem DGI: quản trị & thông minh deployment."""

    def __init__(self):
        self._deployments: Dict[str, DeploymentRecord] = {}
        self._governance_rules: List[Dict[str, Any]] = []

    def add_governance_rule(self, rule: Dict[str, Any]) -> bool:
        """Thêm quy tắc quản trị deployment."""
        rule["rule_id"] = rule.get("rule_id", str(uuid.uuid4())[:12])
        self._governance_rules.append(rule)
        return True

    def deploy(self, system_code: str, version: str, env: str,
               strategy: str = "rolling") -> DeploymentRecord:
        """Tạo deployment."""
        record = DeploymentRecord(system_code, version, env, strategy)
        record.status = "approved" if self._check_governance(system_code) else "blocked"
        record.completed_at = datetime.now().isoformat()
        self._deployments[record.deploy_id] = record
        return record

    def _check_governance(self, system_code: str) -> bool:
        """Kiểm tra quy tắc quản trị."""
        for rule in self._governance_rules:
            if rule.get("system_code") == system_code and not rule.get("active", True):
                return False
        return True

    def rollback(self, deploy_id: str) -> bool:
        """Rollback deployment."""
        rec = self._deployments.get(deploy_id)
        if rec:
            rec.status = "rolled_back"
            rec.rollback_from = rec.version
            return True
        return False

    def get_deployments(self, system_code: str = None) -> List[Dict[str, Any]]:
        """Danh sách deployment."""
        deps = self._deployments.values()
        if system_code:
            deps = [d for d in deps if d.system_code == system_code]
        return [d.to_dict() for d in deps]

    def count(self) -> int:
        return len(self._deployments)


# ============================================================
# 46_PMS - Main Service
# ============================================================
class PlatformManagementService:
    """Dịch vụ quản lý nền tảng (PMS)."""

    def __init__(self):
        self.registry = SystemRecordRegistry()
        self.release_orchestrator = ReleaseOrchestrator()
        self.deployment_governance = DeploymentGovernance()

    def register_system(self, code: str, name: str, version: str,
                        owner: str = "", group: str = "") -> bool:
        """Đăng ký hệ thống."""
        return self.registry.add(SystemRecord(code, name, version, owner, group))

    def create_release(self, system_code: str, version: str,
                       changelog: str = "") -> Dict[str, Any]:
        """Tạo release."""
        return self.release_orchestrator.create_release(system_code, version, changelog)

    def deploy(self, system_code: str, version: str, env: str) -> Dict[str, Any]:
        """Deploy hệ thống."""
        rec = self.deployment_governance.deploy(system_code, version, env)
        return rec.to_dict()

    def get_stats(self) -> Dict[str, Any]:
        """Thống kê PMS."""
        records = self.registry.all()
        return {
            "system": "PMS",
            "status": "healthy",
            "registered_systems": self.registry.count(),
            "releases": self.release_orchestrator.count(),
            "deployments": self.deployment_governance.count(),
            "active_systems": len([r for r in records if r.status not in ("stopped", "retired")]),
            "timestamp": datetime.now().isoformat(),
        }

    def health_check(self) -> Dict[str, Any]:
        return {
            "status": "healthy",
            "system": "PMS",
            "timestamp": datetime.now().isoformat(),
        }
