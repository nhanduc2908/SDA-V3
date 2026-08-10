"""
DEPENDENCY GRAPH - Biểu đồ phụ thuộc giữa các hệ thống

Xây dựng đồ thị có hướng (DAG) từ contracts, phát hiện chu trình,
truy vấn danh sách hệ thống phụ thuộc trực tiếp/gián tiếp.
"""

from __future__ import annotations

import logging
from typing import Dict, Any, List, Set, Optional
from datetime import datetime

from ..contracts.system_contract import SystemContract


class DependencyGraph:
    """Đồ thị phụ thuộc của các hệ thống."""

    # Hệ thống nền tảng (dependency hướng về đây, không phụ thuộc ngược)
    FOUNDATION: Set[str] = {"CORE", "DATABASE", "SHARED", "CONFIG", "API", "HUB"}

    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._deps: Dict[str, Set[str]] = {}  # system_id -> set của dependencies
        self._dependents: Dict[str, Set[str]] = {}  # system_id -> set hệ phụ thuộc vào nó

    def build(self, contracts: List[SystemContract]) -> Dict[str, Any]:
        """Xây dựng đồ thị từ danh sách contracts."""
        self._deps = {}
        self._dependents = {}
        for contract in contracts:
            if not contract or not contract.id:
                continue
            deps = set(contract.runtime.dependencies) if contract.runtime else set()
            self._deps[contract.id] = deps
            for dep in deps:
                self._dependents.setdefault(dep, set()).add(contract.id)

        cycles = self.detect_cycles()
        return {
            "nodes": len(self._deps),
            "edges": sum(len(d) for d in self._deps.values()),
            "has_cycles": len(cycles) > 0,
            "cycles": cycles,
            "timestamp": datetime.now().isoformat(),
        }

    def detect_cycles(self) -> List[List[str]]:
        """Phát hiện chu trình (Không đưa FOUNDATION vào chu trình khép)."""
        WHITE, GRAY, BLACK = 0, 1, 2
        color: Dict[str, int] = {k: WHITE for k in self._deps}
        stack: List[str] = []
        cycles: List[List[str]] = []

        def dfs(node: str):
            color[node] = GRAY
            stack.append(node)
            for neighbor in self._deps.get(node, set()):
                if neighbor not in self._deps:
                    continue
                if color[neighbor] == GRAY:
                    idx = stack.index(neighbor)
                    cycle = stack[idx:] + [neighbor]
                    # Bỏ qua chu trình chỉ gồm FOUNDATION tự tham chiếu
                    if not all(n in self.FOUNDATION for n in cycle):
                        cycles.append(cycle)
                elif color[neighbor] == WHITE:
                    dfs(neighbor)
            stack.pop()
            color[node] = BLACK

        for node in self._deps:
            if color[node] == WHITE:
                dfs(node)

        return cycles

    def get_dependencies(self, system_id: str) -> Set[str]:
        """Lấy dependency trực tiếp."""
        return set(self._deps.get(system_id, set()))

    def get_dependents(self, system_id: str) -> Set[str]:
        """Lấy các hệ phụ thuộc trực tiếp vào system_id."""
        return set(self._dependents.get(system_id, set()))

    def get_all_dependents(self, system_id: str) -> Set[str]:
        """Lấy tất cả hệ phụ thuộc (trực tiếp + gián tiếp)."""
        result: Set[str] = set()
        visited: Set[str] = set()

        def walk(node: str):
            for dep in self.get_dependents(node):
                if dep not in visited:
                    visited.add(dep)
                    result.add(dep)
                    walk(dep)

        walk(system_id)
        return result

    def get_all_dependencies(self, system_id: str) -> Set[str]:
        """Lấy tất cả dependency (trực tiếp + gián tiếp)."""
        result: Set[str] = set()
        visited: Set[str] = set()

        def walk(node: str):
            for dep in self.get_dependencies(node):
                if dep not in visited:
                    visited.add(dep)
                    result.add(dep)
                    walk(dep)

        walk(system_id)
        return result

    def get_leaf_systems(self) -> List[str]:
        """Hệ thống không có dependency."""
        return [k for k, v in self._deps.items() if not v]

    def get_all(self) -> Dict[str, Set[str]]:
        return {k: set(v) for k, v in self._deps.items()}

    def count(self) -> int:
        return len(self._deps)

    def summary(self) -> Dict[str, Any]:
        return {
            "total_systems": self.count(),
            "total_edges": sum(len(v) for v in self._deps.values()),
            "has_cycles": len(self.detect_cycles()) > 0,
            "leaf_systems": len(self.get_leaf_systems()),
            "timestamp": datetime.now().isoformat(),
        }
