"""
STATE MACHINE - Máy trạng thái vòng đời hệ thống

Quản lý chuyển trạng thái hợp lệ của hệ thống theo LIFECYCLE_STATES
chuẩn từ constants. Chặn các chuyển trạng thái không hợp lệ.
"""

from __future__ import annotations

import logging
from typing import Dict, Any, Set, Optional, List
from datetime import datetime

from ..constants import LIFECYCLE_STATES


class StateMachine:
    """Máy trạng thái cho vòng đời hệ thống."""

    # Bảng chuyển trạng thái hợp lệ: trạng thái hiện tại -> set trạng thái kế tiếp
    TRANSITIONS: Dict[str, Set[str]] = {
        "DISCOVERED": {"REGISTERED", "ERROR"},
        "REGISTERED": {"LOADING", "DISABLED", "ERROR"},
        "LOADING": {"STARTING", "ERROR"},
        "STARTING": {"RUNNING", "DEGRADED", "ERROR"},
        "RUNNING": {"LOADING", "DEGRADED", "STOPPING", "DISABLED", "ERROR"},
        "DEGRADED": {"LOADING", "RUNNING", "STOPPING", "DISABLED", "ERROR"},
        "STOPPING": {"STOPPED", "ERROR"},
        "STOPPED": {"STARTING", "DISABLED", "ERROR"},
        "DISABLED": {"STARTING", "REGISTERED", "ERROR"},
        "ERROR": {"DISCOVERED", "REGISTERED", "STOPPED"},
    }

    def __init__(self, initial_state: str = "DISCOVERED"):
        self.logger = logging.getLogger(__name__)
        self._state = self._normalize(initial_state)
        self._history: List[Dict[str, Any]] = []

    def _normalize(self, state: str) -> str:
        """Chuẩn hóa trạng thái sang in hoa & hợp lệ."""
        s = str(state).strip().upper()
        known = set(LIFECYCLE_STATES) | set(self.TRANSITIONS.keys())
        return s if s in known else "ERROR"

    def current(self) -> str:
        return self._state

    def can_transition(self, target: str) -> bool:
        """Kiểm tra chuyển trạng thái có hợp lệ không."""
        target = self._normalize(target)
        allowed = self.TRANSITIONS.get(self._state, set())
        return target in allowed

    def transition(self, target: str, reason: str = "") -> Dict[str, Any]:
        """Thực hiện chuyển trạng thái. Trả kết quả."""
        target = self._normalize(target)
        success = self.can_transition(target)
        old = self._state
        if success:
            self._state = target
        self._history.append({
            "from": old,
            "to": target,
            "success": success,
            "reason": reason,
            "timestamp": datetime.now().isoformat(),
        })
        if not success:
            self.logger.warning(
                f"Invalid transition {old} -> {target}: {reason or 'not allowed'}"
            )
        return {
            "from": old,
            "to": target,
            "success": success,
            "status": target if success else old,
        }

    def get_history(self, limit: int = 30) -> List[Dict[str, Any]]:
        return self._history[-limit:]

    def allowed_next(self) -> Set[str]:
        return self.TRANSITIONS.get(self._state, set())

    def summary(self) -> Dict[str, Any]:
        return {
            "current": self._state,
            "allowed_next": sorted(self.allowed_next()),
            "transitions": len(self._history),
            "timestamp": datetime.now().isoformat(),
        }
