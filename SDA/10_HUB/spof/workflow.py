"""
WORKFLOW - Quan ly quy trinh SPOF

Quan ly cac buoc (steps) cua mot quy trinh dieu phoi. Moi step co the
chay thanh cong hoac that bai; khi that bai co the rollback.
"""

from __future__ import annotations

import uuid
import logging
from typing import Dict, Any, List, Optional, Callable
from datetime import datetime


class WorkflowStep:
    """Mot buoc trong workflow."""

    def __init__(
        self,
        name: str,
        handler: Optional[Callable[[Dict[str, Any]], Dict[str, Any]]] = None,
        rollback: Optional[Callable[[Dict[str, Any]], None]] = None,
    ):
        self.name = name
        self.handler = handler
        self.rollback = rollback
        self.status = "pending"  # pending/running/success/failed/skipped
        self.result: Optional[Dict[str, Any]] = None
        self.error: Optional[str] = None
        self.started_at: Optional[str] = None
        self.finished_at: Optional[str] = None

    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "status": self.status,
            "result": self.result,
            "error": self.error,
            "started_at": self.started_at,
            "finished_at": self.finished_at,
        }


class WorkflowManager:
    """Quan ly thuc thi cac workflow step theo thu tu."""

    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._workflows = {}  # workflow_id -> steps

    def create_workflow(self, steps: List[WorkflowStep]) -> str:
        """Tao workflow tu danh sach step, tra ve workflow_id."""
        wf_id = str(uuid.uuid4())[:8]
        self._workflows[wf_id] = list(steps)
        return wf_id

    def run(self, workflow_id: str, context_data: Dict[str, Any]) -> Dict[str, Any]:
        """Chay toan bo workflow."""
        steps = self._workflows.get(workflow_id)
        if steps is None:
            return {"success": False, "error": f"Workflow {workflow_id} not found"}

        executed = []
        # Compensation phải chạy ngược thứ tự thực thi để giữ tính nhất quán.
        for step in reversed(steps):
            step.status = "running"
            step.started_at = datetime.now().isoformat()
            try:
                if step.handler:
                    step.result = step.handler(context_data)
                step.status = "success"
                step.finished_at = datetime.now().isoformat()
                executed.append(step.name)
            except Exception as e:
                step.status = "failed"
                step.error = str(e)
                step.finished_at = datetime.now().isoformat()
                self.logger.error(f"Workflow {workflow_id} step {step.name} failed: {e}")
                # Rollback cac step da chay
                self._rollback(executed, steps, context_data)
                return {
                    "success": False,
                    "workflow_id": workflow_id,
                    "failed_step": step.name,
                    "error": str(e),
                    "executed": executed,
                    "steps": [s.to_dict() for s in steps],
                }

        return {
            "success": True,
            "workflow_id": workflow_id,
            "executed": executed,
            "steps": [s.to_dict() for s in steps],
        }

    def _rollback(self, executed: List[str], steps: List[WorkflowStep], context_data: Dict[str, Any]):
        """Rollback cac step da thuc thi thanh cong (neu co rollback handler)."""
        for step in steps:
            if step.name in executed and step.rollback:
                try:
                    step.rollback(context_data)
                    step.status = "rolled_back"
                except Exception as e:
                    self.logger.error(f"Rollback step {step.name} failed: {e}")

    def get_workflow(self, workflow_id: str) -> Optional[List[Dict[str, Any]]]:
        steps = self._workflows.get(workflow_id)
        if steps is None:
            return None
        return [s.to_dict() for s in steps]

    def count(self) -> int:
        return len(self._workflows)

    def summary(self) -> Dict[str, Any]:
        return {
            "workflows": self.count(),
            "timestamp": datetime.now().isoformat(),
        }
