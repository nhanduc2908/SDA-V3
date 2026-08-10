"""
ROLLBACK - Khoi phuc khi loi SPOF

Quan ly cac hanh dong khoi phuc (rollback handler) de dua he thong ve
trang thai an toan khi mot thao tac phuc tap that bai.
"""

from __future__ import annotations

import uuid
import logging
from typing import Dict, Any, List, Callable, Optional
from datetime import datetime


class RollbackManager:
    """Quan ly rollback cho cac thao tac."""

    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._registered: Dict[str, List[Callable[[Dict[str, Any]], None]]] = {}
        self._executed = []

    def register(self, operation_id: str, rollback_fn: Callable[[Dict[str, Any]], None]) -> None:
        """Dang ky ham rollback cho mot operation."""
        self._registered.setdefault(operation_id, []).append(rollback_fn)

    def rollback(self, operation_id: str, context_data: Dict[str, Any]) -> Dict[str, Any]:
        """Thuc hien rollback cho operation."""
        fns = self._registered.get(operation_id, [])
        if not fns:
            return {"success": False, "operation_id": operation_id, "error": "No rollback registered"}

        results = []
        for fn in fns:
            try:
                fn(context_data)
                results.append({"status": "rolled_back"})
            except Exception as e:
                self.logger.error(f"Rollback for {operation_id} failed: {e}")
                results.append({"status": "failed", "error": str(e)})

        record = {
            "operation_id": operation_id,
            "results": results,
            "timestamp": datetime.now().isoformat(),
        }
        self._executed.append(record)
        ok = all(r["status"] == "rolled_back" for r in results)
        return {
            "success": ok,
            "operation_id": operation_id,
            "results": results,
        }

    def history(self, limit: int = 20) -> list:
        return list(self._executed[-limit:])

    def count(self) -> int:
        return len(self._executed)

    def summary(self) -> Dict[str, Any]:
        return {
            "rollbacks": self.count(),
            "registered_operations": len(self._registered),
            "timestamp": datetime.now().isoformat(),
        }
