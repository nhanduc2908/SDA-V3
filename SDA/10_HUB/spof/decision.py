"""
DECISION - Quyết định SPOF

Sau khi Policy đánh giá, DecisionEngine tổng hợp thành quyết định cuối cùng:
- allow/deny/block
- kèm lý do, rule khớp, thời điểm
- có thể đính kèm hành động bổ sung (route, notify, lock...)
"""

from __future__ import annotations

import uuid
import logging
from typing import Dict, Any, Optional
from datetime import datetime


class Decision:
    """Kết quả quyết định của SPOF."""

    def __init__(
        self,
        request_id: str,
        action: str,
        decision: str = "allow",
        reason: str = "",
        rule_id: Optional[str] = None,
        details: Optional[Dict[str, Any]] = None,
    ):
        self.decision_id = str(uuid.uuid4())[:8]
        self.request_id = request_id
        self.action = action
        self.decision = decision  # allow/deny/block/defer
        self.reason = reason
        self.rule_id = rule_id
        self.details = details or {}
        self.created_at = datetime.now().isoformat()

    def allowed(self) -> bool:
        return self.decision == "allow"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "decision_id": self.decision_id,
            "request_id": self.request_id,
            "action": self.action,
            "decision": self.decision,
            "reason": self.reason,
            "rule_id": self.rule_id,
            "details": self.details,
            "created_at": self.created_at,
        }


class DecisionEngine:
    """Tổng hợp quyết định dựa trên Policy."""

    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._decisions = []

    def decide(self, request_id: str, action: str, policy_result: Dict[str, Any]) -> Decision:
        """Tạo quyết định từ kết quả policy."""
        matched = policy_result.get("matched")
        policy_action = policy_result.get("action", "allow")

        if not matched:
            decision = Decision(
                request_id=request_id,
                action=action,
                decision="allow",
                reason="No policy matched -> allow by default",
            )
        elif policy_action == "allow":
            decision = Decision(
                request_id=request_id,
                action=action,
                decision="allow",
                reason="Policy allows",
                rule_id=policy_result.get("rule_id"),
            )
        else:
            decision = Decision(
                request_id=request_id,
                action=action,
                decision="deny",
                reason=policy_result.get("description") or f"Policy denies via {policy_action}",
                rule_id=policy_result.get("rule_id"),
                details={"policy_action": policy_action, "priority": policy_result.get("priority")},
            )

        self._decisions.append(decision.to_dict())
        return decision

    def history(self, limit: int = 20) -> list:
        return list(self._decisions[-limit:])

    def count(self) -> int:
        return len(self._decisions)

    def summary(self) -> Dict[str, Any]:
        return {
            "decisions": self.count(),
            "timestamp": datetime.now().isoformat(),
        }
