"""
DEPENDENCY RESOLVER - Giải quyết thứ tự khởi động theo dependency

Xác định thứ tự an toàn (topological sort) để khởi động/dừng
các hệ thống sao cho hệ thống phụ thuộc khởi động sau dependency
của nó, và dừng trước hệ thống phụ thuộc vào nó.
"""

from __future__ import annotations

import logging
from typing import Dict, Any, List, Set, Optional
from datetime import datetime

from .dependency_graph import DependencyGraph


class DependencyResolver:
    """Giải quyết thứ tự khởi động/khởi tạo theo dependency."""

    def __init__(self, graph: Optional[DependencyGraph] = None):
        self.logger = logging.getLogger(__name__)
        self.graph = graph or DependencyGraph()

    def resolve_start_order(self, systems: Optional[List[str]] = None) -> List[str]:
        """Thứ tự khởi động: dependency trước, phụ thuộc sau (topological)."""
        deps = self.graph.get_all()
        if systems is not None:
            deps = {s: deps.get(s, set()) for s in systems}

        # Kahn's algorithm
        in_degree = {n: 0 for n in deps}
        for n, d in deps.items():
            for dep in d:
                if dep in deps:
                    in_degree[n] += 1

        # Frontier: nodes with in_degree 0 (không phụ thuộc hệ nào trong phạm vi)
        queue = sorted([n for n, deg in in_degree.items() if deg == 0])
        order: List[str] = []

        while queue:
            node = queue.pop(0)
            order.append(node)
            for potential, d in deps.items():
                if potential not in order and node in d:
                    in_degree[potential] -= 1
                    if in_degree[potential] == 0 and potential not in order:
                        queue.append(potential)
                        queue = sorted(queue)

        # Các node còn lại (chu trình) nối vào cuối
        remaining = [n for n in deps if n not in order]
        order.extend(sorted(remaining))
        return order

    def resolve_stop_order(self) -> List[str]:
        """Thứ tự dừng: phụ thuộc dừng trước, dependency dừng sau (đảo ngược)."""
        start = self.resolve_start_order()
        return list(reversed(start))

    def get_startup_layers(self) -> List[List[str]]:
        """Chia thứ tự khởi động thành các lớp song song được."""
        deps = self.graph.get_all()
        in_degree = {n: 0 for n in deps}
        for n, d in deps.items():
            for dep in d:
                if dep in deps:
                    in_degree[n] += 1

        layers: List[List[str]] = []
        remaining = set(deps.keys())
        while remaining:
            layer = sorted([
                n for n in remaining
                if all(dep not in remaining for dep in deps.get(n, set()))
            ])
            if not layer:
                # chu trình — đưa tất cả còn lại vào 1 layer
                layers.append(sorted(remaining))
                break
            layers.append(layer)
            remaining -= set(layer)
        return layers

    def summary(self) -> Dict[str, Any]:
        layers = self.get_startup_layers()
        return {
            "start_order": self.resolve_start_order(),
            "stop_order": self.resolve_stop_order(),
            "layers": layers,
            "layer_count": len(layers),
            "timestamp": datetime.now().isoformat(),
        }
