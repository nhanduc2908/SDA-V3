"""
DEPENDENCY TOPOLOGY - Xây dựng topology hệ thống

Tổng hợp dependency graph thành dạng topology phân tầng dễ hiểu
để hiển thị (bao gồm layer, bậc trong đồ thị, và hệ nền tảng).
"""

from __future__ import annotations

import logging
from typing import Dict, Any, List, Set, Optional
from datetime import datetime

from .dependency_graph import DependencyGraph


class DependencyTopology:
    """Topology phân tầng các hệ thống SDA."""

    def __init__(self, graph: Optional[DependencyGraph] = None):
        self.logger = logging.getLogger(__name__)
        self.graph = graph or DependencyGraph()

    def _depth(self, system_id: str, memo: Dict[str, int]) -> int:
        """Độ sâu = số dependency dài nhất đến root."""
        if system_id in memo:
            return memo[system_id]
        deps = self.graph.get_dependencies(system_id)
        if not deps:
            memo[system_id] = 0
            return 0
        depth = 1 + max(self._depth(d, memo) for d in deps if d in self.graph.get_all())
        memo[system_id] = depth
        return depth

    def get_layers(self) -> List[List[str]]:
        """Chia hệ thống thành các layer theo độ sâu dependency."""
        memo: Dict[str, int] = {}
        by_depth: Dict[int, List[str]] = {}
        for node in self.graph.get_all():
            d = self._depth(node, memo)
            by_depth.setdefault(d, []).append(node)
        # Layer 0 = hệ thống độc lập / nền tảng gần nhất
        return [sorted(nodes) for _, nodes in sorted(by_depth.items())]

    def get_foundation(self) -> List[str]:
        """Hệ thống nền tảng (không phụ thuộc hệ khác hoặc thuộc FOUNDATION)."""
        foundation = []
        for node in self.graph.get_all():
            deps = self.graph.get_dependencies(node)
            if not deps or all(d in self.graph.FOUNDATION for d in deps):
                foundation.append(node)
        return sorted(foundation)

    def get_leaves(self) -> List[str]:
        """Hệ thống không có ai phụ thuộc vào (leaf)."""
        return sorted(self.graph.get_leaf_systems()) if hasattr(self.graph, "get_leaf_systems") else []

    def node_degree(self, system_id: str) -> Dict[str, int]:
        """Bậc của node: in (số dependency), out (số dependents)."""
        return {
            "in": len(self.graph.get_dependencies(system_id)),
            "out": len(self.graph.get_dependents(system_id)),
        }

    def summary(self) -> Dict[str, Any]:
        layers = self.get_layers()
        return {
            "total": self.graph.count(),
            "layer_count": len(layers),
            "layers": layers,
            "foundation": self.get_foundation(),
            "leaves": self.get_leaves(),
            "timestamp": datetime.now().isoformat(),
        }
