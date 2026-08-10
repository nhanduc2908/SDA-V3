"""
ORCHESTRATOR - Dieu phoi SPOF

Dieu phoi toan bo luong xu ly mot request/event:
  RECEIVE -> CONTEXT -> POLICY -> DECISION -> EXECUTE (actions) -> VERIFY -> (ROLLBACK neu loi)
"""

from __future__ import annotations

import logging
from typing import Dict, Any, Optional, Callable
from datetime import datetime

from .request_context import RequestContext
from .policy import PolicyEngine
from .decision import DecisionEngine, Decision


class Orchestrator:
    """Dieu phoi luong xu ly qua SPOF."""

    def __init__(self, policy: Optional[PolicyEngine] = None,
                 decision: Optional[DecisionEngine] = None):
        self.logger = logging.getLogger(__name__)
        self.policy = policy or PolicyEngine()
        self.decision = decision or DecisionEngine()
        self._action_handlers = {}  # action -> handler(payload) -> result
        self._middleware = []  # list[Callable[[RequestContext], None]]

    def register_action(self, action: str, handler: Callable[[Dict[str, Any]], Dict[str, Any]]) -> None:
        """Dang ky handler cho mot action (vd 'lock', 'notify', 'route')."""
        self._action_handlers[action] = handler

    def add_middleware(self, fn: Callable[[RequestContext], None]) -> None:
        """Them middleware chay truoc khi xu ly."""
        self._middleware.append(fn)

    def handle(self, context: RequestContext) -> Dict[str, Any]:
        """Xu ly mot request context qua SPOF."""
        result: Dict[str, Any] = {
            "request_id": context.request_id,
            "source": context.source,
            "action": context.action,
            "timestamp": datetime.now().isoformat(),
        }

        # Middleware
        try:
            for mw in self._middleware:
                mw(context)
        except Exception as e:
            self.logger.error(f"Middleware failed: {e}")
            result["status"] = "error"
            result["error"] = f"middleware: {e}"
            return result

        # Policy evaluate
        ctx_dict = context.to_dict()
        policy_result = self.policy.evaluate(ctx_dict)

        # Decision
        decision = self.decision.decide(context.request_id, context.action, policy_result)
        result["decision"] = decision.decision
        result["decision_id"] = decision.decision_id
        result["reason"] = decision.reason
        result["rule_id"] = decision.rule_id

        if not decision.allowed():
            result["status"] = "denied"
            result["executed"] = []
            return result

        # Execute action handler
        handler = self._action_handlers.get(context.action)
        if handler:
            try:
                exec_result = handler(context.payload)
                result["status"] = "executed"
                result["executed"] = [context.action]
                result["execution_result"] = exec_result
            except Exception as e:
                self.logger.error(f"Action handler failed: {e}")
                result["status"] = "error"
                result["error"] = str(e)
                result["executed"] = []
        else:
            result["status"] = "accepted"
            result["executed"] = []
            result["note"] = "No handler registered for action"

        return result

    def summary(self) -> Dict[str, Any]:
        return {
            "actions_registered": list(self._action_handlers.keys()),
            "policy_rules": self.policy.count(),
            "decisions": self.decision.count(),
            "timestamp": datetime.now().isoformat(),
        }
