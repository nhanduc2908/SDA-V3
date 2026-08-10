"""
VERIFICATION - Xac minh SPOF

Xac minh truoc khi thuc hien (pre-condition) va sau khi thuc hien (post-condition).
Dung de dam bao hanh dong chi duoc thuc hien neu cac dieu kien dau vao hop le,
va ket qua phai thoa man cac dieu kien dau ra.
"""

from __future__ import annotations

import logging
from typing import Dict, Any, List, Callable, Optional
from datetime import datetime


class VerificationService:
    """Xac minh truoc/sau hanh dong."""

    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._pre_checks: List[Callable[[Dict[str, Any]], bool]] = []
        self._post_checks: List[Callable[[Dict[str, Any]], bool]] = []
        self._history = []

    def add_pre_check(self, fn: Callable[[Dict[str, Any]], bool]) -> None:
        """Them dieu kien xac minh truoc."""
        self._pre_checks.append(fn)

    def add_post_check(self, fn: Callable[[Dict[str, Any]], bool]) -> None:
        """Them dieu kien xac minh sau."""
        self._post_checks.append(fn)

    def verify_pre(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        """Kiem tra cac dieu kien truoc."""
        failures = []
        for check in self._pre_checks:
            try:
                if not check(payload):
                    failures.append(getattr(check, "__name__", "pre_check"))
            except Exception as e:
                failures.append(f"{getattr(check, '__name__', 'pre_check')}: {e}")
        ok = len(failures) == 0
        self._record("pre", ok, failures)
        return {"status": "pass" if ok else "fail", "failures": failures}

    def verify_post(self, result: Dict[str, Any]) -> Dict[str, Any]:
        """Kiem tra cac dieu kien sau."""
        failures = []
        for check in self._post_checks:
            try:
                if not check(result):
                    failures.append(getattr(check, "__name__", "post_check"))
            except Exception as e:
                failures.append(f"{getattr(check, '__name__', 'post_check')}: {e}")
        ok = len(failures) == 0
        self._record("post", ok, failures)
        return {"status": "pass" if ok else "fail", "failures": failures}

    def _record(self, phase: str, ok: bool, failures: List[str]):
        self._history.append({
            "phase": phase,
            "status": "pass" if ok else "fail",
            "failures": failures,
            "timestamp": datetime.now().isoformat(),
        })

    def history(self, limit: int = 20) -> list:
        return list(self._history[-limit:])

    def count(self) -> int:
        return len(self._history)

    def summary(self) -> Dict[str, Any]:
        return {
            "checks": self.count(),
            "pre_checks": len(self._pre_checks),
            "post_checks": len(self._post_checks),
            "timestamp": datetime.now().isoformat(),
        }
