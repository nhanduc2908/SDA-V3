"""BaseRepository - Lớp truy cập dữ liệu nền tảng."""

from __future__ import annotations

import logging
from abc import ABC
from typing import Any, Dict, Generic, List, Optional, TypeVar

T = TypeVar("T")

logger = logging.getLogger("sda.core.base_repository")


class BaseRepository(ABC, Generic[T]):
    """Lớp cơ sở cho mọi repository truy cập dữ liệu.

    Abstraction hóa việc truy cập CSDL, giúp service không phụ thuộc
    trực tiếp vào database cụ thể.
    """

    # Entity model (ghi đè trong class con)
    _entity: Optional[T] = None

    def __init__(self) -> None:
        self._logger = logging.getLogger(f"sda.repository.{self.__class__.__name__}")

    @property
    def logger(self) -> logging.Logger:
        return self._logger

    # ------------------------------------------------------------------
    # CRUD cơ bản (triển khai trong class con)
    # ------------------------------------------------------------------
    async def get(self, obj_id: str) -> Optional[T]:
        """Lấy một bản ghi theo id."""
        raise NotImplementedError

    async def list(
        self,
        filters: Optional[Dict[str, Any]] = None,
        page: int = 1,
        page_size: int = 100,
    ) -> List[T]:
        """Lấy danh sách bản ghi với phân trang."""
        raise NotImplementedError

    async def create(self, data: Dict[str, Any]) -> T:
        """Tạo mới bản ghi."""
        raise NotImplementedError

    async def update(self, obj_id: str, data: Dict[str, Any]) -> Optional[T]:
        """Cập nhật bản ghi."""
        raise NotImplementedError

    async def delete(self, obj_id: str) -> bool:
        """Xóa bản ghi, trả về True nếu thành công."""
        raise NotImplementedError

    async def count(self, filters: Optional[Dict[str, Any]] = None) -> int:
        """Đếm số bản ghi."""
        raise NotImplementedError

    # ------------------------------------------------------------------
    # Tiện ích chung
    # ------------------------------------------------------------------
    @staticmethod
    def paginate(query: Any, page: int, page_size: int) -> Any:
        """Áp dụng phân trang cho query."""
        page = max(page, 1)
        page_size = max(1, min(page_size, 1000))
        return query.offset((page - 1) * page_size).limit(page_size)

    def normalize_filters(self, filters: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        """Loại bỏ các filter rỗng."""
        if not filters:
            return {}
        return {k: v for k, v in filters.items() if v is not None}

