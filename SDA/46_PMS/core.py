# ============================================================
# 46_PMS - Platform Management System (CORE)
# Core models & registry for system lifecycle management
# ============================================================
from __future__ import annotations

import uuid
from datetime import datetime
from typing import Dict, Any, List, Optional


class SystemRecord:
    """Model hồ sơ hệ thống."""

    def __init__(self, code: str, name: str, version: str = "1.0.0",
                 owner: str = "", group: str = ""):
        self.record_id = str(uuid.uuid4())[:12]
        self.code = code
        self.name = name
        self.version = version
        self.owner = owner
        self.group = group
        self.status = "provisioned"
        self.deployed_at = datetime.now().isoformat()
        self.updated_at = self.deployed_at
        self.deployments: List[str] = []

    def to_dict(self) -> Dict[str, Any]:
        return {
            "record_id": self.record_id,
            "code": self.code,
            "name": self.name,
            "version": self.version,
            "owner": self.owner,
            "group": self.group,
            "status": self.status,
            "deployed_at": self.deployed_at,
            "updated_at": self.updated_at,
            "deployments": self.deployments,
        }


class DeploymentRecord:
    """Model hồ sơ deployment."""

    def __init__(self, system_code: str, version: str, env: str,
                 strategy: str = "rolling"):
        self.deploy_id = str(uuid.uuid4())[:12]
        self.system_code = system_code
        self.version = version
        self.env = env  # dev / staging / prod
        self.strategy = strategy
        self.status = "pending"
        self.started_at = datetime.now().isoformat()
        self.completed_at: Optional[str] = None
        self.rollback_from: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        return {
            "deploy_id": self.deploy_id,
            "system_code": self.system_code,
            "version": self.version,
            "env": self.env,
            "strategy": self.strategy,
            "status": self.status,
            "started_at": self.started_at,
            "completed_at": self.completed_at,
            "rollback_from": self.rollback_from,
        }


class SystemRecordRegistry:
    """Registry hồ sơ hệ thống."""

    def __init__(self):
        self._records: Dict[str, SystemRecord] = {}

    def add(self, record: SystemRecord) -> bool:
        """Thêm hồ sơ."""
        self._records[record.code] = record
        return True

    def get(self, code: str) -> Optional[SystemRecord]:
        """Lấy hồ sơ theo mã."""
        return self._records.get(code)

    def all(self) -> List[SystemRecord]:
        """Lấy tất cả hồ sơ."""
        return list(self._records.values())

    def count(self) -> int:
        """Số hồ sơ."""
        return len(self._records)

    def update_status(self, code: str, status: str) -> bool:
        """Cập nhật trạng thái hồ sơ."""
        rec = self._records.get(code)
        if rec:
            rec.status = status
            rec.updated_at = datetime.now().isoformat()
            return True
        return False
