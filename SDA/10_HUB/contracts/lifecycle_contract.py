"""
LIFECYCLE CONTRACT - Hợp đồng vòng đời cho các hệ thống SDA

Định nghĩa chuẩn lifecycle states và actions để HUB LifecycleManager
quản lý start/stop/restart/enable/disable/reload đồng nhất.
"""

from __future__ import annotations

from typing import Dict, Any, Optional, List
from dataclasses import dataclass, field, asdict

# States chuẩn (khớp constants.LIFECYCLE_STATES)
LIFECYCLE_STATES = [
    "DISCOVERED", "REGISTERED", "LOADING", "STARTING", "RUNNING",
    "DEGRADED", "STOPPING", "STOPPED", "ERROR",
]

# Actions chuẩn (khớp constants.LIFECYCLE_ACTIONS)
LIFECYCLE_ACTIONS = ["start", "stop", "restart", "reload", "enable", "disable"]


@dataclass
class TransitionRule:
    """Quy tắc chuyển trạng thái."""
    from_state: str = ""
    action: str = ""
    to_state: str = ""


@dataclass
class LifecycleContract:
    """Hợp đồng vòng đời của một hệ thống SDA."""
    system_id: str = ""
    allowed_states: List[str] = field(default_factory=lambda: list(LIFECYCLE_STATES))
    allowed_actions: List[str] = field(default_factory=lambda: list(LIFECYCLE_ACTIONS))
    transitions: List[TransitionRule] = field(default_factory=list)
    start_timeout: int = 30
    stop_timeout: int = 30
    depends_on: List[str] = field(default_factory=list)

    def add_transition(self, from_state: str, action: str, to_state: str) -> None:
        self.transitions.append(TransitionRule(
            from_state=from_state, action=action, to_state=to_state,
        ))

    def can_action(self, from_state: str, action: str) -> bool:
        """Kiểm tra action hợp lệ từ một state."""
        if action not in self.allowed_actions:
            return False
        return any(
            t.from_state == from_state and t.action == action
            for t in self.transitions
        )

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "LifecycleContract":
        transitions = [
            TransitionRule(**t) if isinstance(t, dict) else t
            for t in data.get("transitions", [])
        ]
        return cls(
            system_id=data.get("system_id", ""),
            allowed_states=data.get("allowed_states", list(LIFECYCLE_STATES)),
            allowed_actions=data.get("allowed_actions", list(LIFECYCLE_ACTIONS)),
            transitions=transitions,
            start_timeout=data.get("start_timeout", 30),
            stop_timeout=data.get("stop_timeout", 30),
            depends_on=data.get("depends_on", []),
        )

    def summary(self) -> Dict[str, Any]:
        return {
            "system_id": self.system_id,
            "states": self.allowed_states,
            "actions": self.allowed_actions,
            "transitions": len(self.transitions),
            "depends_on": self.depends_on,
        }
