"""
LIFECYCLE MANAGER - Quản lý vòng đời hệ thống

DISCOVER → REGISTER → LOAD → START → HEALTH CHECK → RUNNING
         → DEGRADED → STOP

Các thao tác: START, STOP, RESTART, ENABLE, DISABLE, RELOAD
"""

from __future__ import annotations

import logging
from typing import Dict, Any, List
from datetime import datetime

from ..registry.system_registry import SystemRegistry
from .state_machine import StateMachine


class LifecycleManager:
    """Quản lý vòng đời các hệ thống."""

    STATES = ["discovered", "registered", "loading", "running",
              "degraded", "stopped", "disabled", "error"]

    def __init__(self, system_registry: SystemRegistry = None):
        self.logger = logging.getLogger(__name__)
        self.system_registry = system_registry or SystemRegistry()
        self._history: List[Dict[str, Any]] = []
        self._machines: Dict[str, StateMachine] = {}

    def _machine(self, system_id: str) -> StateMachine:
        """Lấy (hoặc tạo) state machine cho hệ thống."""
        if system_id not in self._machines:
            initial = self.system_registry.get_status(system_id) or "discovered"
            self._machines[system_id] = StateMachine(initial)
        return self._machines[system_id]

    @staticmethod
    def _run_transitions(machine: StateMachine, targets: List[str]) -> Dict[str, Any]:
        """Chạy tuần tự và dừng ngay khi một transition không hợp lệ."""
        for target in targets:
            if machine.current() == target:
                continue
            result = machine.transition(target, "lifecycle action")
            if not result["success"]:
                return result
        return {"success": True, "status": machine.current()}

    def _log(self, system_id: str, action: str, result: bool, detail: str = ""):
        self._history.append({
            "system_id": system_id,
            "action": action,
            "result": "success" if result else "failed",
            "detail": detail,
            "timestamp": datetime.now().isoformat(),
        })

    def start(self, system_id: str) -> Dict[str, Any]:
        if self.system_registry.get(system_id) is None:
            self._log(system_id, "START", False, "system not registered")
            return {"system_id": system_id, "action": "START", "success": False,
                    "status": "unknown", "error": "system not registered"}
        machine = self._machine(system_id)
        paths = {
            "DISCOVERED": ["REGISTERED", "LOADING", "STARTING", "RUNNING"],
            "REGISTERED": ["LOADING", "STARTING", "RUNNING"],
            "LOADING": ["STARTING", "RUNNING"],
            "STARTING": ["RUNNING"],
            "STOPPED": ["STARTING", "RUNNING"],
            "DISABLED": ["STARTING", "RUNNING"],
            "DEGRADED": ["RUNNING"],
            "ERROR": ["REGISTERED", "LOADING", "STARTING", "RUNNING"],
            "RUNNING": [],
        }
        targets = paths.get(machine.current())
        transition = (
            self._run_transitions(machine, targets) if targets is not None
            else {"success": False, "status": machine.current()}
        )
        success = bool(transition["success"])
        if success:
            success = self.system_registry.set_status(system_id, "running")
        detail = "" if success else f"invalid state: {machine.current()}"
        self._log(system_id, "START", success, detail)
        result = {"system_id": system_id, "action": "START", "success": success,
                  "status": "running" if success else self.system_registry.get_status(system_id)}
        if not success:
            result["error"] = detail
        return result

    def stop(self, system_id: str) -> Dict[str, Any]:
        if self.system_registry.get(system_id) is None:
            self._log(system_id, "STOP", False, "system not registered")
            return {"system_id": system_id, "action": "STOP", "success": False,
                    "status": "unknown", "error": "system not registered"}
        machine = self._machine(system_id)
        paths = {
            "RUNNING": ["STOPPING", "STOPPED"],
            "DEGRADED": ["STOPPING", "STOPPED"],
            "STOPPING": ["STOPPED"],
            "STOPPED": [],
        }
        targets = paths.get(machine.current())
        transition = (
            self._run_transitions(machine, targets) if targets is not None
            else {"success": False, "status": machine.current()}
        )
        success = bool(transition["success"])
        if success:
            success = self.system_registry.set_status(system_id, "stopped")
        detail = "" if success else f"invalid state: {machine.current()}"
        self._log(system_id, "STOP", success, detail)
        result = {"system_id": system_id, "action": "STOP", "success": success,
                  "status": "stopped" if success else self.system_registry.get_status(system_id)}
        if not success:
            result["error"] = detail
        return result

    def restart(self, system_id: str) -> Dict[str, Any]:
        if self.system_registry.get(system_id) is None:
            self._log(system_id, "RESTART", False, "system not registered")
            return {"system_id": system_id, "action": "RESTART", "success": False,
                    "status": "unknown", "error": "system not registered"}
        state = self._machine(system_id).current()
        stopped = self.stop(system_id) if state in {"RUNNING", "DEGRADED", "STOPPING"} else {"success": True}
        started = self.start(system_id) if stopped["success"] else {"success": False}
        success = bool(stopped["success"] and started["success"])
        self._log(system_id, "RESTART", success)
        return {"system_id": system_id, "action": "RESTART", "success": success,
                "status": self.system_registry.get_status(system_id)}

    def enable(self, system_id: str) -> Dict[str, Any]:
        result = self.start(system_id)
        success = bool(result["success"])
        self._log(system_id, "ENABLE", success)
        return {"system_id": system_id, "action": "ENABLE", "success": success,
                "status": self.system_registry.get_status(system_id)}

    def disable(self, system_id: str) -> Dict[str, Any]:
        if self.system_registry.get(system_id) is None:
            self._log(system_id, "DISABLE", False, "system not registered")
            return {"system_id": system_id, "action": "DISABLE", "success": False,
                    "error": "system not registered"}
        machine = self._machine(system_id)
        transition = (
            {"success": True} if machine.current() == "DISABLED"
            else self._run_transitions(machine, ["DISABLED"])
        )
        success = bool(transition["success"])
        if success:
            success = self.system_registry.set_status(system_id, "disabled")
        self._log(system_id, "DISABLE", success)
        return {"system_id": system_id, "action": "DISABLE", "success": success,
                "status": self.system_registry.get_status(system_id)}

    def reload(self, system_id: str) -> Dict[str, Any]:
        if self.system_registry.get(system_id) is None:
            self._log(system_id, "RELOAD", False, "system not registered")
            return {"system_id": system_id, "action": "RELOAD", "success": False,
                    "error": "system not registered"}
        machine = self._machine(system_id)
        if machine.current() not in {"RUNNING", "DEGRADED"}:
            success = False
        else:
            success = self._run_transitions(
                machine, ["LOADING", "STARTING", "RUNNING"]
            )["success"]
        if success:
            success = self.system_registry.set_status(system_id, "running")
        self._log(system_id, "RELOAD", success)
        return {"system_id": system_id, "action": "RELOAD", "success": success,
                "status": self.system_registry.get_status(system_id)}

    def get_state(self, system_id: str) -> Dict[str, Any]:
        """Lấy trạng thái state machine hiện tại của hệ thống."""
        machine = self._machine(system_id)
        return {"system_id": system_id, **machine.summary()}

    def get_all_states(self) -> Dict[str, str]:
        """Lấy trạng thái hiện tại của tất cả hệ thống đã biết."""
        return {sid: m.current() for sid, m in self._machines.items()}

    def get_history(self, limit: int = 20) -> List[Dict[str, Any]]:
        return self._history[-limit:]

    def summary(self) -> Dict[str, Any]:
        return {
            "total_actions": len(self._history),
            "systems": self.system_registry.count(),
            "tracked_states": len(self._machines),
            "timestamp": datetime.now().isoformat(),
        }
