"""BaseService - Lớp service nền tảng, tất cả service trong SDA kế thừa."""

from __future__ import annotations

import logging
from abc import ABC
from typing import Any, Dict, Generic, Optional, TypeVar

from core.event_bus import Event, EventBus, event_bus
from core.exceptions import ServiceError

logger = logging.getLogger("sda.core.base_service")

T = TypeVar("T")


class BaseService(ABC, Generic[T]):
    """Lớp cơ sở cho mọi service nghiệp vụ trong hệ thống SDA.

    Cung cấp các tiện ích chung: logging, event bus, kiểm tra nghiệp vụ.
    Khai báo domain model để khởi tạo và truy cập dữ liệu thống nhất.
    """

    # Tên service (ghi đè trong class con)
    _service_name: str = "base_service"
    # Domain model (ghi đè trong class con)
    _model: Optional[T] = None

    def __init__(self, event_bus_impl: Optional[EventBus] = None) -> None:
        self._logger = logging.getLogger(f"sda.service.{self._service_name}")
        self._event_bus = event_bus_impl or event_bus

    # ------------------------------------------------------------------
    # Truy cập logger
    # ------------------------------------------------------------------
    @property
    def logger(self) -> logging.Logger:
        return self._logger

# ------------------------------------------------------------------
    # Phát sự kiện
    # ------------------------------------------------------------------
    def emit(self, name: str, data: Optional[Dict[str, Any]] = None) -> None:
        """Phát một sự kiện lên event bus."""
        self._event_bus.publish(Event(name=name, data=data or {}, source=self._service_name))

    # ------------------------------------------------------------------
    # Kiểm tra nghiệp vụ
    # ------------------------------------------------------------------
    @staticmethod
    def validate_required(data: Dict[str, Any], fields: list[str]) -> None:
        """Kiểm tra các trường bắt buộc có mặt."""
        missing = [f for f in fields if f not in data or data[f] in (None, "")]
        if missing:
            from core.exceptions import ValidationError

            raise ValidationError(
                "Missing required fields",
                details={"fields": missing},
            )

    def ensure_not_none(self, value: Any, message: str = "Value must not be None") -> Any:
        """Đảm bảo giá trị không None."""
        if value is None:
            raise ServiceError(message)
        return value

    # ------------------------------------------------------------------
    # Vòng đời (hook)
    # ------------------------------------------------------------------
    def on_startup(self) -> None:
        """Hook gọi khi service khởi động."""
        self._logger.info("%s started", self._service_name)

    def on_shutdown(self) -> None:
        """Hook gọi khi service tắt."""
        self._logger.info("%s stopped", self._service_name)

    # ------------------------------------------------------------------
    # CRUD mẫu (ghi đè trong class con)
    # ------------------------------------------------------------------
    async def get(self, obj_id: str) -> Optional[T]:
        """Lấy một đối tượng theo id (triển khai trong class con)."""
        raise NotImplementedError

    async def list(self, **filters: Any) -> list[T]:
        """Danh sách đối tượng (triển khai trong class con)."""
        raise NotImplementedError

    async def create(self, data: Dict[str, Any]) -> T:
        """Tạo mới đối tượng (triển khai trong class con)."""
        raise NotImplementedError

    async def update(self, obj_id: str, data: Dict[str, Any]) -> T:
        """Cập nhật đối tượng (triển khai trong class con)."""
        raise NotImplementedError

    async def delete(self, obj_id: str) -> None:
        """Xóa đối tượng (triển khai trong class con)."""
        raise NotImplementedError

