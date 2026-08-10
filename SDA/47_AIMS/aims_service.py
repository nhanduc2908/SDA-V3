# ============================================================
# 47_AIMS - Account Information Management System Service
# Subsystems: 47.1_ALM (Account Lifecycle Management)
#             47.2_ARI (Account Risk Intelligence)
# ============================================================
from __future__ import annotations

import uuid
from datetime import datetime
from typing import Dict, Any, List, Optional


# ============================================================
# 47.1_ALM - Account Lifecycle Management
# ============================================================
class Account:
    """Model tài khoản."""

    def __init__(self, account_id: str, owner: str, account_type: str = "standard"):
        self.account_id = account_id
        self.owner = owner
        self.account_type = account_type
        self.status = "active"  # active / suspended / locked / closed
        self.risk_level = "low"
        self.created_at = datetime.now().isoformat()
        self.updated_at = self.created_at
        self.lock_reason: Optional[str] = None


class AccountLifecycle:
    """Subsystem ALM: quản lý vòng đời tài khoản."""

    def __init__(self):
        self._accounts: Dict[str, Account] = {}

    def create(self, account_id: str, owner: str, account_type: str = "standard") -> Account:
        """Tạo tài khoản."""
        account = Account(account_id, owner, account_type)
        self._accounts[account_id] = account
        return account

    def suspend(self, account_id: str, reason: str = "") -> bool:
        """Tạm khóa tài khoản."""
        acc = self._accounts.get(account_id)
        if acc:
            acc.status = "suspended"
            acc.lock_reason = reason
            acc.updated_at = datetime.now().isoformat()
            return True
        return False

    def lock(self, account_id: str, reason: str) -> bool:
        """Khóa tài khoản."""
        acc = self._accounts.get(account_id)
        if acc:
            acc.status = "locked"
            acc.lock_reason = reason
            acc.updated_at = datetime.now().isoformat()
            return True
        return False

    def activate(self, account_id: str) -> bool:
        """Kích hoạt lại tài khoản."""
        acc = self._accounts.get(account_id)
        if acc:
            acc.status = "active"
            acc.lock_reason = None
            acc.updated_at = datetime.now().isoformat()
            return True
        return False

    def close(self, account_id: str) -> bool:
        """Đóng tài khoản."""
        acc = self._accounts.get(account_id)
        if acc:
            acc.status = "closed"
            acc.updated_at = datetime.now().isoformat()
            return True
        return False

    def get(self, account_id: str) -> Optional[Account]:
        """Lấy tài khoản."""
        return self._accounts.get(account_id)

    def count(self) -> int:
        return len(self._accounts)


# ============================================================
# 47.2_ARI - Account Risk Intelligence
# ============================================================
class AccountRiskIntelligence:
    """Subsystem ARI: phát hiện rủi ro tài khoản."""

    def __init__(self):
        self._risk_events: List[Dict[str, Any]] = []
        self._risk_levels: Dict[str, str] = {}

    def assess(self, account_id: str, factors: List[Dict[str, Any]]) -> str:
        """Đánh giá mức rủi ro dựa trên yếu tố."""
        score = 0
        for f in factors:
            score += f.get("weight", 0)
        if score >= 70:
            level = "high"
        elif score >= 40:
            level = "medium"
        else:
            level = "low"
        self._risk_levels[account_id] = level
        return level

    def report_risk_event(self, account_id: str, event_type: str,
                          payload: Dict[str, Any]) -> Dict[str, Any]:
        """Báo cáo sự kiện rủi ro (gửi lên SPOF qua HUB)."""
        event = {
            "event_id": str(uuid.uuid4())[:12],
            "account_id": account_id,
            "event_type": event_type,  # VD: ACCOUNT.RISK_HIGH
            "payload": payload,
            "timestamp": datetime.now().isoformat(),
        }
        self._risk_events.append(event)
        return event

    def get_risk_level(self, account_id: str) -> str:
        """Lấy mức rủi ro tài khoản."""
        return self._risk_levels.get(account_id, "unknown")

    def count(self) -> int:
        return len(self._risk_events)


# ============================================================
# 47_AIMS - Main Service
# ============================================================
class AccountInformationService:
    """Dịch vụ quản lý thông tin tài khoản (AIMS)."""

    def __init__(self):
        self.account_lifecycle = AccountLifecycle()
        self.risk_intelligence = AccountRiskIntelligence()

    def register_account(self, account_id: str, owner: str) -> bool:
        """Đăng ký tài khoản."""
        self.account_lifecycle.create(account_id, owner)
        return True

    def get_stats(self) -> Dict[str, Any]:
        lifecycle = self.account_lifecycle
        total = lifecycle.count()
        active = sum(1 for a in lifecycle._accounts.values() if a.status == "active")
        return {
            "system": "AIMS",
            "status": "healthy",
            "total_accounts": total,
            "active_accounts": active,
            "suspended_locked": total - active,
            "risk_events": self.risk_intelligence.count(),
            "timestamp": datetime.now().isoformat(),
        }

    def health_check(self) -> Dict[str, Any]:
        return {
            "status": "healthy",
            "system": "AIMS",
            "timestamp": datetime.now().isoformat(),
        }
