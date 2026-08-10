"""
IMPACT ANALYZER - Phân tích tác động khi hệ thống gián đoạn

Xác định hệ thống nào bị ảnh hưởng (trực tiếp/gián tiếp) khi một
hệ thống ngừng hoạt động, để HUB chủ động cảnh báo & điều phối.
"""

from __future__ import annotations

import logging
from typing import Dict, Any, List, Set, Optional
from datetime import datetime

from .dependency_graph import DependencyGraph


class ImpactAnalyzer:
    """Phân tích phạm vi tác động của sự cố."""

    # Mức ảnh hưởng
    DIRECT = "direct"
    INDIRECT = "indirect"
    NONE = "none"

    def __init__(self, graph: Optional[DependencyGraph] = None):
        self.logger = logging.getLogger(__name__)
        self.graph = graph or DependencyGraph()

    def analyze_impact(self, system_id: str) -> Dict[str, Any]:
        """Phân tích tác động khi system_id gián đoạn."""
        affected = self.graph.get_all_dependents(system_id)
        direct = self.graph.get_dependents(system_id)

        # Phân tầng ảnh hưởng theo bfs
        layers: List[Set[str]] = []
        visited: Set[str] = set()
        frontier = set(direct)
        while frontier:
            layers.append(frontier)
            visited |= frontier
            next_frontier: Set[str] = set()
            for node in frontier:
                next_frontier |= self.graph.get_dependents(node)
            next_frontier -= visited
            frontier = next_frontier

        return {
            "system": system_id,
            "affected_count": len(affected),
            "direct": sorted(direct),
            "indirect": sorted(affected - direct),
            "affected": sorted(affected),
            "layers": [sorted(l) for l in layers],
            "severity": self._severity(len(affected)),
            "timestamp": datetime.now().isoformat(),
        }

    def _severity(self, affected_count: int) -> str:
        if affected_count == 0:
            return "none"
        if affected_count <= 3:
            return "low"
        if affected_count <= 10:
            return "medium"
        return "high"

    def analyze_multi(self, system_ids: List[str]) -> Dict[str, Any]:
        """Phân tích tác động của nhiều hệ cùng gián đoạn."""
        all_affected: Set[str] = set()
        for sid in system_ids:
            all_affected |= self.graph.get_all_dependents(sid)
        return {
            "systems": system_ids,
            "affected_count": len(all_affected),
            "affected": sorted(all_affected),
            "timestamp": datetime.now().isoformat(),
        }

    def critical_path(self, system_id: str) -> List[str]:
        """Đường ảnh hưởng dài nhất từ system_id xuống (chuỗi phụ thuộc)."""
        best: List[str] = []

        def walk(node: str, path: List[str]):
            nonlocal best
            dependents = self.graph.get_dependents(node)
            if not dependents:
                if len(path) > len(best):
                    best = list(path)
                return
            for dep in dependents:
                walk(dep, path + [dep])

        walk(system_id, [system_id])
        return best

    def summary(self) -> Dict[str, Any]:
        return {
            "graph_nodes": self.graph.count(),
            "timestamp": datetime.now().isoformat(),
        }
