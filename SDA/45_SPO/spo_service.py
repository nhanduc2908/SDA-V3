# ============================================================
# 45_SPO - System Platform Optimization Service
# Subsystems: 45.1_RIO (Resource Intelligence & Optimization)
#             45.2_PEO (Performance Evaluation & Optimization)
# ============================================================
from __future__ import annotations

import uuid
from datetime import datetime
from typing import Dict, Any, List, Optional


# ============================================================
# 45.1_RIO - Resource Intelligence & Optimization
# ============================================================
class ResourceIntelligence:
    """Subsystem RIO: đo, phân tích, dự đoán và đề xuất tối ưu tài nguyên."""

    def __init__(self):
        self._metrics: List[Dict[str, Any]] = []
        self._optimizations: List[Dict[str, Any]] = []

    def record_metric(self, resource: str, value: float, unit: str = "%") -> Dict[str, Any]:
        """Ghi nhận chỉ số tài nguyên."""
        metric = {
            "metric_id": str(uuid.uuid4())[:12],
            "resource": resource,
            "value": value,
            "unit": unit,
            "timestamp": datetime.now().isoformat(),
        }
        self._metrics.append(metric)
        return metric

    def analyze(self) -> Dict[str, Any]:
        """Phân tích trạng thái tài nguyên."""
        if not self._metrics:
            return {"status": "no_data", "recommendations": []}
        avg = sum(m["value"] for m in self._metrics) / len(self._metrics)
        recommendations = []
        if avg > 80:
            recommendations.append({"resource": "general", "action": "scale_up", "reason": "High utilization"})
        elif avg < 20:
            recommendations.append({"resource": "general", "action": "scale_down", "reason": "Low utilization"})
        return {
            "status": "ok",
            "avg_utilization": round(avg, 2),
            "recommendations": recommendations,
        }

    def apply_optimization(self, resource: str, action: str) -> Dict[str, Any]:
        """Áp dụng tối ưu."""
        opt = {
            "opt_id": str(uuid.uuid4())[:12],
            "resource": resource,
            "action": action,
            "status": "applied",
            "timestamp": datetime.now().isoformat(),
        }
        self._optimizations.append(opt)
        return opt

    def count(self) -> int:
        return len(self._metrics)


# ============================================================
# 45.2_PEO - Performance Evaluation & Optimization
# ============================================================
class PerformanceEvaluator:
    """Subsystem PEO: đánh giá hiệu năng và tối ưu."""

    def __init__(self):
        self._benchmarks: List[Dict[str, Any]] = []

    def run_benchmark(self, system_code: str, metric: str, value: float) -> Dict[str, Any]:
        """Chạy benchmark."""
        bench = {
            "bench_id": str(uuid.uuid4())[:12],
            "system_code": system_code,
            "metric": metric,
            "value": value,
            "timestamp": datetime.now().isoformat(),
        }
        self._benchmarks.append(bench)
        return bench

    def evaluate(self, system_code: str) -> Dict[str, Any]:
        """Đánh giá hiệu năng hệ thống."""
        benches = [b for b in self._benchmarks if b["system_code"] == system_code]
        if not benches:
            return {"system_code": system_code, "score": 0, "grade": "N/A"}
        avg = sum(b["value"] for b in benches) / len(benches)
        grade = "A" if avg >= 90 else ("B" if avg >= 75 else ("C" if avg >= 50 else "D"))
        return {
            "system_code": system_code,
            "score": round(avg, 2),
            "grade": grade,
            "benchmarks": len(benches),
        }

    def count(self) -> int:
        return len(self._benchmarks)


# ============================================================
# 45_SPO - Main Service
# ============================================================
class PlatformOptimizationService:
    """Dịch vụ tối ưu nền tảng (SPO)."""

    def __init__(self):
        self.resource_intelligence = ResourceIntelligence()
        self.performance_evaluator = PerformanceEvaluator()

    def get_stats(self) -> Dict[str, Any]:
        return {
            "system": "SPO",
            "status": "healthy",
            "metrics_recorded": self.resource_intelligence.count(),
            "benchmarks": self.performance_evaluator.count(),
            "optimizations": len(self.resource_intelligence._optimizations),
            "analysis": self.resource_intelligence.analyze(),
            "timestamp": datetime.now().isoformat(),
        }

    def health_check(self) -> Dict[str, Any]:
        return {
            "status": "healthy",
            "system": "SPO",
            "timestamp": datetime.now().isoformat(),
        }
