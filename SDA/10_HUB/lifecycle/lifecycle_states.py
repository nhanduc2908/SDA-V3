"""
LIFECYCLE STATES - Định nghĩa trạng thái & chuyển đổi vòng đời

Cung cấp ánh xạ action -> trạng thái đích, mô tả trạng thái,
và các trạng thái cuối (terminal) để LifecycleManager dùng chung.
"""

from __future__ import annotations

from typing import Dict, Any, List

from ..constants import LIFECYCLE_STATES, LIFECYCLE_ACTIONS


class LifecycleStates:
    """Định nghĩa trạng thái vòng đời."""

    # Các trạng thái hợp lệ (constant source of truth)
    STATES = list(LIFECYCLE_STATES)

    # Ánh xạ action -> trạng thái đích
    ACTION_TO_STATE: Dict[str, str] = {
        "start": "STARTING",
        "stop": "STOPPING",
        "restart": "STARTING",
        "reload": "LOADING",
        "enable": "STARTING",
        "disable": "DISABLED",
    }

    # Mô tả trạng thái
    DESCRIPTIONS: Dict[str, str] = {
        "DISCOVERED": "Hệ thống được phát hiện nhưng chưa đăng ký",
        "REGISTERED": "Đã đăng ký vào registry",
        "LOADING": "Đang nạp module/contract",
        "STARTING": "Đang khởi động",
        "RUNNING": "Đang chạy bình thường",
        "DEGRADED": "Chạy suy giảm / có lỗi một phần",
        "STOPPING": "Đang dừng",
        "STOPPED": "Đã dừng",
        "DISABLED": "Bị vô hiệu hóa",
        "ERROR": "Trạng thái lỗi",
    }

    # Trạng thái cuối (terminal) dùng để xác nhận khởi động/dừng thành công
    RUNNING_STATES = {"RUNNING", "DEGRADED"}
    STOPPED_STATES = {"STOPPED", "DISABLED", "ERROR"}

    @classmethod
    def state_for_action(cls, action: str) -> str:
        """Chuyển action thành trạng thái đích."""
        return cls.ACTION_TO_STATE.get(action.lower(), "RUNNING")

    @classmethod
    def describe(cls, state: str) -> str:
        return cls.DESCRIPTIONS.get(state.upper(), "Không rõ trạng thái")

    @classmethod
    def is_running(cls, state: str) -> bool:
        return state.upper() in cls.RUNNING_STATES

    @classmethod
    def is_stopped(cls, state: str) -> bool:
        return state.upper() in cls.STOPPED_STATES

    @classmethod
    def all(cls) -> List[str]:
        return list(cls.STATES)

    @classmethod
    def actions(cls) -> List[str]:
        return list(LIFECYCLE_ACTIONS)
