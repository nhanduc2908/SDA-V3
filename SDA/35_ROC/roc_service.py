# ============================================================
# 30_ROC - Resource Optimization Center Service
# Tối ưu CPU, RAM, storage; autoscaling; load balancing
# ============================================================

from __future__ import annotations

from datetime import datetime
from typing import Dict, Any, List, Optional


class ResourceMetric:
    """Model metric tài nguyên."""

    def __init__(self, node: str, cpu: float, memory: float, storage: float):
        self.node = node
        self.cpu = cpu          # % usage
        self.memory = memory    # % usage
        self.storage = storage  # % usage
        self.timestamp = datetime.now().isoformat()


class ResourceNode:
    """Model node tài nguyên."""

    def __init__(self, node_id: str, name: str, max_cpu: float = 100.0,
                 max_memory: float = 100.0, max_storage: float = 100.0):
        self.node_id = node_id
        self.name = name
        self.cpu = 0.0
        self.memory = 0.0
        self.storage = 0.0
        self.max_cpu = max_cpu
        self.max_memory = max_memory
        self.max_storage = max_storage


class ROCService:
    """Dịch vụ tối ưu tài nguyên."""

    CPU_THRESHOLD = 80.0
    MEMORY_THRESHOLD = 80.0
    STORAGE_THRESHOLD = 85.0

    def __init__(self):
        self.nodes: Dict[str, ResourceNode] = {}
        self.recommendations: List[Dict] = []
        self.scale_events: List[Dict] = []

    def register_node(self, node_id: str, name: str) -> ResourceNode:
        """Đăng ký node."""
        node = ResourceNode(node_id, name)
        self.nodes[node_id] = node
        return node

    def update_usage(self, node_id: str, cpu: float, memory: float, storage: float):
        """Cập nhật mức sử dụng tài nguyên."""
        node = self.nodes.get(node_id)
        if node:
            node.cpu = cpu
            node.memory = memory
            node.storage = storage

    def get_node_health(self, node_id: str) -> Dict:
        """Lấy sức khỏe node."""
        node = self.nodes.get(node_id)
        if not node:
            return {"error": "node not found"}
        load = (node.cpu + node.memory) / 2
        status = "healthy"
        if load >= self.CPU_THRESHOLD:
            status = "overloaded"
        elif load >= 60:
            status = "degraded"
        return {
            "node": node.name,
            "cpu": node.cpu,
            "memory": node.memory,
            "storage": node.storage,
            "load": round(load, 1),
            "status": status,
        }

    def optimize_node(self, node_id: str) -> Dict:
        """Đề xuất tối ưu cho node."""
        health = self.get_node_health(node_id)
        if "error" in health:
            return health
        recommendations = []
        if health["cpu"] > self.CPU_THRESHOLD:
            recommendations.append(f"Giảm tải CPU - hiện {health['cpu']}%")
        if health["memory"] > self.MEMORY_THRESHOLD:
            recommendations.append(f"Giải phóng RAM - hiện {health['memory']}%")
        if health["storage"] > self.STORAGE_THRESHOLD:
            recommendations.append(f"Dọn dẹp storage - hiện {health['storage']}%")
        if not recommendations:
            recommendations.append("Tài nguyên đang ở mức tối ưu")
        rec = {"node_id": node_id, "recommendations": recommendations,
               "timestamp": datetime.now().isoformat()}
        self.recommendations.append(rec)
        return rec

    def scale_resource(self, node_id: str, resource: str, amount: float) -> bool:
        """Tăng/giảm tài nguyên (autoscaling)."""
        node = self.nodes.get(node_id)
        if not node:
            return False
        event = {
            "node_id": node_id,
            "action": f"scale_{resource}",
            "amount": amount,
            "timestamp": datetime.now().isoformat(),
        }
        self.scale_events.append(event)
        return True

    def rebalance_load(self) -> List[Dict]:
        """Cân bằng tải giữa các node."""
        if not self.nodes:
            return []
        nodes = list(self.nodes.values())
        avg_load = sum(n.cpu for n in nodes) / len(nodes)
        actions = []
        for n in nodes:
            if n.cpu > avg_load + 15:
                actions.append({"node": n.name, "action": "reduce_load",
                                "target": round(avg_load, 1)})
        return actions

    def get_stats(self) -> Dict:
        """Lấy thống kê."""
        return {
            "total_nodes": len(self.nodes),
            "total_recommendations": len(self.recommendations),
            "scale_events": len(self.scale_events),
        }
