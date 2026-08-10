"""
DEPENDENCY CHECKER - Kiểm tra dependency giữa các hệ thống

Phát hiện và ngăn chặn dependency vòng tròn giữa 43 hệ thống.
Các dependency nên hướng về: CORE, DATABASE, SHARED, CONFIG, HUB.
"""

from __future__ import annotations

import logging
from typing import Dict, Any, List, Set, Optional
from datetime import datetime

from ..contracts.system_contract import SystemContract


class DependencyChecker:
    """Kiểm tra và phát hiện dependency vòng tròn."""

    # Các hệ thống nền tảng (dependency phải hướng về đây)
    FOUNDATION = {"CORE", "DATABASE", "SHARED", "CONFIG", "API", "HUB"}

    def __init__(self):
        self.logger = logging.getLogger(__name__)

    def build_dependency_map(self, contracts: List[SystemContract]) -> Dict[str, Set[str]]:
        """Xây dựng bản đồ dependencies: system_id -> set dependency ids."""
        dep_map: Dict[str, Set[str]] = {}
        for contract in contracts:
            dep_map[contract.id] = set(contract.runtime.dependencies)
        return dep_map

    def detect_cycles(self, dep_map: Dict[str, Set[str]]) -> List[List[str]]:
        """Phát hiện các chu trình dependency. Trả về danh sách chu trình."""
        WHITE, GRAY, BLACK = 0, 1, 2
        color: Dict[str, int] = {k: WHITE for k in dep_map}
        stack: List[str] = []
        cycles: List[List[str]] = []

        def dfs(node: str):
            color[node] = GRAY
            stack.append(node)
            for neighbor in dep_map.get(node, set()):
                if neighbor not in dep_map:
                    continue
                if color[neighbor] == GRAY:
                    # Tìm chu trình
                    idx = stack.index(neighbor)
                    cycles.append(stack[idx:] + [neighbor])
                elif color[neighbor] == WHITE:
                    dfs(neighbor)
            stack.pop()
            color[node] = BLACK

        for node in dep_map:
            if color[node] == WHITE:
                dfs(node)

        return cycles

    def check(self, contracts: List[SystemContract]) -> Dict[str, Any]:
        """Kiểm tra toàn bộ dependency."""
        dep_map = self.build_dependency_map(contracts)
        cycles = self.detect_cycles(dep_map)

        # Các dependency không hợp lệ (không nằm trong danh sách hệ thống)
        known = set(dep_map.keys()) | self.FOUNDATION
        invalid = {}
        for system_id, deps in dep_map.items():
            bad = [d for d in deps if d not in known]
            if bad:
                invalid[system_id] = bad

        has_cycles = len(cycles) > 0
        status = "error" if has_cycles else ("warning" if invalid else "ok")

        return {
            "status": status,
            "has_cycles": has_cycles,
            "cycles": cycles,
            "invalid_dependencies": invalid,
            "checked_systems": len(dep_map),
            "timestamp": datetime.now().isoformat(),
        }
