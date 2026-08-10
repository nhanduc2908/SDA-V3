"""
POLICY - Chính sách SPOF

Quản lý các quy tắc (policy rules) đánh giá request/event để đi đến quyết định.
Policy Engine đánh giá theo thứ tự ưu tiên; rule đầu tiên khớp quyết định kết quả.
"""

from __future__ import annotations

import logging
from typing import Dict, Any, Optional, List, Callable
from datetime import datetime


class PolicyRule:
    """Một quy tắc chính sách."""

    def __init__(
        self,
        rule_id: str,
        pattern: str,
        action: str,
        priority: int = 100,
        condition: Optional[Callable[[Dict[str, Any]], bool]] = None,
        description: str = "",
    ):
        """
        rule_id: định danh rule
        pattern: event type / action pattern (hỗ trợ wildcard)
        action: action điều phối khi rule khớp (vd 'block', 'notify', 'route', 'lock')
        priority: cao hơn -> xét trước
        condition: hàm điều kiện bổ sung (optional)
        """
        self.rule_id = rule_id
        self.pattern = pattern
        self.action = action
        self.priority = priority
        self.condition = condition
        self.description = description

    def matches(self, context: Dict[str, Any]) -> bool:
        """Kiểm tra rule có khớp với context không."""
        action = context.get("action", "")
        source = context.get("source", "")
        # wildcard
        if self.pattern == "*":
            matches_pattern = True
        elif "/" in self.pattern:
            # dạng "SOURCE/ACTION"
            src, act = self.pattern.split("/", 1)
            matches_pattern = (src == "*" or src == source) and (act == "*" or act == action)
        else:
            matches_pattern = self.pattern == action
        if not matches_pattern:
            return False
        if self.condition:
            try:
                return bool(self.condition(context))
            except Exception:
                return False
        return True

    def to_dict(self) -> Dict[str, Any]:
        return {
            "rule_id": self.rule_id,
            "pattern": self.pattern,
            "action": self.action,
            "priority": self.priority,
            "description": self.description,
        }


class PolicyEngine:
    """Đánh giá request theo các PolicyRule."""

    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._rules: List[PolicyRule] = []

    def add_rule(self, rule: PolicyRule) -> None:
        """Thêm rule, sắp xếp theo priority giảm dần."""
        self._rules.append(rule)
        self._rules.sort(key=lambda r: r.priority, reverse=True)

    def add_rule_simple(self, rule_id: str, pattern: str, action: str,
                        priority: int = 100, condition=None, description: str = "") -> None:
        """Thêm rule bằng tham số đơn giản."""
        self.add_rule(PolicyRule(rule_id, pattern, action, priority, condition, description))

    def evaluate(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """Đánh giá context, trả về quyết định policy."""
        for rule in self._rules:
            if rule.matches(context):
                return {
                    "matched": True,
                    "rule_id": rule.rule_id,
                    "action": rule.action,
                    "description": rule.description,
                    "priority": rule.priority,
                }
        return {"matched": False, "action": "allow", "rule_id": None}

    def count(self) -> int:
        return len(self._rules)

    def list_rules(self) -> List[Dict[str, Any]]:
        return [r.to_dict() for r in self._rules]

    def clear(self) -> None:
        self._rules = []

    def summary(self) -> Dict[str, Any]:
        return {
            "rules": self.count(),
            "timestamp": datetime.now().isoformat(),
        }
