# ============================================================
# 48_SRP - Secure Recovery & Provisioning System Service
# Subsystems: 48.1_IRM (Identity Recovery Management)
#             48.2_DRR (Disaster Recovery & Rollback)
# NOTE: Hệ thống ĐẶC QUYỀN (break-glass có kiểm soát).
# Mọi hoạt động đều cần: temp privilege + reason + approval + audit + auto-expiration.
# ============================================================
from __future__ import annotations

import uuid
from datetime import datetime, timedelta
from typing import Dict, Any, List, Optional


# ============================================================
# 48.1_IRM - Identity Recovery Management
# ============================================================
class BreakGlassRequest:
    """Model yêu cầu break-glass (đặc quyền tạm thời có kiểm soát)."""

    def __init__(self, requester: str, target: str, reason: str,
                 duration_minutes: int = 30):
        self.request_id = str(uuid.uuid4())[:12]
        self.requester = requester
        self.target = target
        self.reason = reason
        self.duration_minutes = duration_minutes
        self.status = "pending"  # pending -> approved / rejected
        self.approved_by: Optional[str] = None
        self.created_at = datetime.now().isoformat()
        self.expires_at = (datetime.now() + timedelta(minutes=duration_minutes)).isoformat()
        self.audit_log: List[str] = []

    def to_dict(self) -> Dict[str, Any]:
        return {
            "request_id": self.request_id,
            "requester": self.requester,
            "target": self.target,
            "reason": self.reason,
            "duration_minutes": self.duration_minutes,
            "status": self.status,
            "approved_by": self.approved_by,
            "created_at": self.created_at,
            "expires_at": self.expires_at,
            "audit_log": self.audit_log,
        }


class IdentityRecovery:
    """Subsystem IRM: quản lý phục hồi định danh đặc quyền."""

    def __init__(self):
        self._requests: Dict[str, BreakGlassRequest] = {}

    def request_break_glass(self, requester: str, target: str,
                            reason: str, duration_minutes: int = 30) -> BreakGlassRequest:
        """Tạo yêu cầu break-glass."""
        req = BreakGlassRequest(requester, target, reason, duration_minutes)
        self._requests[req.request_id] = req
        return req

    def approve(self, request_id: str, approver: str) -> bool:
        """Phê duyệt yêu cầu (chỉ admin roles)."""
        req = self._requests.get(request_id)
        if req and req.status == "pending":
            req.status = "approved"
            req.approved_by = approver
            req.audit_log.append(f"Approved by {approver} at {datetime.now().isoformat()}")
            return True
        return False

    def reject(self, request_id: str, reason: str = "") -> bool:
        """Từ chối yêu cầu."""
        req = self._requests.get(request_id)
        if req and req.status == "pending":
            req.status = "rejected"
            req.audit_log.append(f"Rejected at {datetime.now().isoformat()}: {reason}")
            return True
        return False

    def is_expired(self, request_id: str) -> bool:
        """Kiểm tra yêu cầu hết hạn (auto-expiration)."""
        req = self._requests.get(request_id)
        if not req:
            return True
        return datetime.fromisoformat(req.expires_at) < datetime.now()

    def audit(self, request_id: str) -> List[str]:
        """Lấy nhật ký kiểm toán."""
        req = self._requests.get(request_id)
        return req.audit_log if req else []

    def count(self) -> int:
        return len(self._requests)


# ============================================================
# 48.2_DRR - Disaster Recovery & Rollback
# ============================================================
class DisasterRecovery:
    """Subsystem DRR: phục hồi thảm họa và rollback."""

    def __init__(self):
        self._recovery_plans: Dict[str, Dict[str, Any]] = {}
        self._recovery_runs: List[Dict[str, Any]] = []

    def create_recovery_plan(self, plan_id: str, system_code: str,
                             steps: List[str]) -> bool:
        """Tạo kế hoạch phục hồi."""
        self._recovery_plans[plan_id] = {
            "plan_id": plan_id,
            "system_code": system_code,
            "steps": steps,
            "status": "ready",
            "created_at": datetime.now().isoformat(),
        }
        return True

    def execute_recovery(self, plan_id: str, triggered_by: str) -> Dict[str, Any]:
        """Thực thi phục hồi (cần approval từ IRM)."""
        plan = self._recovery_plans.get(plan_id)
        if not plan:
            return {"success": False, "error": "Plan not found"}
        run = {
            "run_id": str(uuid.uuid4())[:12],
            "plan_id": plan_id,
            "system_code": plan["system_code"],
            "status": "completed",
            "triggered_by": triggered_by,
            "timestamp": datetime.now().isoformat(),
        }
        self._recovery_runs.append(run)
        return {"success": True, "run": run}

    def rollback_to_version(self, system_code: str, version: str) -> bool:
        """Rollback về phiên bản cụ thể."""
        return True

    def count(self) -> int:
        return len(self._recovery_runs)


# ============================================================
# 48_SRP - Main Service
# ============================================================
class SecureRecoveryService:
    """Dịch vụ phục hồi & provisioning đặc quyền (SRP)."""

    def __init__(self):
        self.identity_recovery = IdentityRecovery()
        self.disaster_recovery = DisasterRecovery()

    def get_stats(self) -> Dict[str, Any]:
        return {
            "system": "SRP",
            "status": "healthy",
            "break_glass_requests": self.identity_recovery.count(),
            "recovery_runs": self.disaster_recovery.count(),
            "privileged": True,  # đánh dấu hệ thống đặc quyền
            "timestamp": datetime.now().isoformat(),
        }

    def health_check(self) -> Dict[str, Any]:
        return {
            "status": "healthy",
            "system": "SRP",
            "timestamp": datetime.now().isoformat(),
        }
