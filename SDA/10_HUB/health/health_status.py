"""
HEALTH STATUS - Định nghĩa trạng thái sức khỏe hệ thống

Chuẩn hóa các trạng thái sức khỏe và helper đánh giá mức độ.
"""

from __future__ import annotations

from typing import Dict, Any, Optional
from datetime import datetime


class HealthStatus:
    """Hằng số trạng thái sức khỏe."""

    ONLINE = "online"
    DEGRADED = "degraded"
    OFFLINE = "offline"
    UNKNOWN = "unknown"

    ALL = [ONLINE, DEGRADED, OFFLINE, UNKNOWN]

    # Icon hiển thị
    ICONS = {
        ONLINE: "🟢",
        DEGRADED: "🟡",
        OFFLINE: "🔴",
        UNKNOWN: "⚪",
    }

    # Màu hiển thị
    COLORS = {
        ONLINE: "#64ffda",
        DEGRADED: "#fdcb6e",
        OFFLINE: "#ff6b6b",
        UNKNOWN: "#8892b0",
    }

    # Điểm sức khỏe (0-100)
    SCORES = {
        ONLINE: 100,
        DEGRADED: 60,
        OFFLINE: 0,
        UNKNOWN: 30,
    }

    # Ưu tiên (lớn hơn = xấu hơn) để tính tổng hợp
    SEVERITY = {
        ONLINE: 0,
        DEGRADED: 1,
        UNKNOWN: 2,
        OFFLINE: 3,
    }

    @classmethod
    def is_valid(cls, status: str) -> bool:
        return status in cls.ALL

    @classmethod
    def icon(cls, status: str) -> str:
        return cls.ICONS.get(status, cls.ICONS[cls.UNKNOWN])

    @classmethod
    def color(cls, status: str) -> str:
        return cls.COLORS.get(status, cls.COLORS[cls.UNKNOWN])

    @classmethod
    def score(cls, status: str) -> int:
        return cls.SCORES.get(status, cls.SCORES[cls.UNKNOWN])

    @classmethod
    def worst(cls, statuses) -> str:
        """Trả về trạng thái xấu nhất trong danh sách."""
        if not statuses:
            return cls.UNKNOWN
        return max(statuses, key=lambda s: cls.SEVERITY.get(s, cls.SEVERITY[cls.UNKNOWN]))

    @classmethod
    def overall_score(cls, counts: Dict[str, int]) -> int:
        """Tính điểm tổng thể từ dict đếm trạng thái."""
        total = sum(counts.values()) or 1
        weighted = sum(
            cls.SCORES.get(st, cls.SCORES[cls.UNKNOWN]) * cnt
            for st, cnt in counts.items()
        )
        return round(weighted / total)


def make_health_entry(system_id: str, status: str, detail: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Tạo entry sức khỏe chuẩn."""
    return {
        "system": system_id,
        "status": status,
        "icon": HealthStatus.icon(status),
        "score": HealthStatus.score(status),
        "checked_at": datetime.now().isoformat(),
        **(detail or {}),
    }
