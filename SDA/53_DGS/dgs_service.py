# ============================================================
# 53_DGS - Dependency & Graph System Service
# Phân tích dependency graph, impact, topology
# ============================================================
from __future__ import annotations

import uuid
from datetime import datetime
from typing import Dict, Any, List, Optional, Set, Tuple


class DependencyGraph:
    """Đồ thị phụ thuộc giữa các hệ thống."""

    def __init__(self):
        self._nodes: Set[str] = set()
        self._edges: Dict[str, Set[str]] = {}  # node -> set of dependencies

    def add_node(self, node: str) -> bool:
        """Thêm node."""
        self._nodes.add(node)
        self._edges.setdefault(node, set())
        return True

    def add_dependency(self, node: str, depends_on: str) -> bool:
        """Thêm dependency node -> depends_on."""
        self.add_node(node)
        self.add_node(depends_on)
        self._edges[node].add(depends_on)
        return True

    def get_dependencies(self, node: str) -> Set[str]:
        """Lấy danh sách dependency của node."""
        return self._edges.get(node, set())

    def get_dependents(self, node: str) -> Set[str]:
        """Lấy danh sách node phụ thuộc vào node này."""
        dependents = set()
        for n, deps in self._edges.items():
            if node in deps:
                dependents.add(n)
        return dependents

    def detect_cycles(self) -> List[List[str]]:
        """Phát hiện vòng lặp trong đồ thị (DFS)."""
        cycles = []
        visited: Dict[str, int] = {}  # 0=unvisited, 1=in_stack, 2=done
        stack: List[str] = []

        def dfs(node: str):
            visited[node] = 1
            stack.append(node)
            for dep in self._edges.get(node, set()):
                if visited.get(dep, 0) == 1:
                    # Found cycle
                    idx = stack.index(dep) if dep in stack else 0
                    cycles.append(stack[idx:] + [dep])
                elif visited.get(dep, 0) == 0:
                    dfs(dep)
            stack.pop()
            visited[node] = 2

        for n in self._nodes:
            if visited.get(n, 0) == 0:
                dfs(n)
        return cycles

    def count(self) -> int:
        return len(self._nodes)


class DependencyAnalysisService:
    """Dịch vụ phân tích dependency (DGS)."""

    def __init__(self):
        self.graph = DependencyGraph()

    def register_dependency(self, node: str, depends_on: str) -> bool:
        """Đăng ký dependency."""
        return self.graph.add_dependency(node, depends_on)

    def analyze_cycles(self) -> Dict[str, Any]:
        """Phân tích vòng lặp."""
        cycles = self.graph.detect_cycles()
        return {
            "has_cycles": len(cycles) > 0,
            "cycles": cycles,
            "cycle_count": len(cycles),
        }

    def impact_analysis(self, node: str) -> Dict[str, Any]:
        """Phân tích tác động khi node thay đổi."""
        dependents = self.graph.get_dependents(node)
        impact_chain = []
        frontier = list(dependents)
        while frontier:
            current = frontier.pop(0)
            impact_chain.append(current)
            frontier.extend(self.graph.get_dependents(current))
        return {
            "node": node,
            "direct_dependents": list(dependents),
            "impact_chain": impact_chain,
            "impact_count": len(impact_chain),
        }

    def get_topology(self) -> List[str]:
        """Lấy topo hệ thống."""
        return list(self._topological_sort())

    def _topological_sort(self) -> List[str]:
        """Sắp xếp topo (Kahn's algorithm)."""
        in_degree = {n: 0 for n in self.graph._nodes}
        for deps in self.graph._edges.values():
            for d in deps:
                in_degree[d] = in_degree.get(d, 0) + 1
        queue = [n for n in self.graph._nodes if in_degree.get(n, 0) == 0]
        result = []
        while queue:
            node = queue.pop(0)
            result.append(node)
            for dependent in self.graph.get_dependents(node):
                in_degree[dependent] -= 1
                if in_degree[dependent] == 0:
                    queue.append(dependent)
        return result

    def get_stats(self) -> Dict[str, Any]:
        return {
            "system": "DGS",
            "status": "healthy",
            "nodes": self.graph.count(),
            "edges": sum(len(d) for d in self.graph._edges.values()),
            "cycles": self.analyze_cycles()["cycle_count"],
            "timestamp": datetime.now().isoformat(),
        }

    def health_check(self) -> Dict[str, Any]:
        return {
            "status": "healthy",
            "system": "DGS",
            "timestamp": datetime.now().isoformat(),
        }
