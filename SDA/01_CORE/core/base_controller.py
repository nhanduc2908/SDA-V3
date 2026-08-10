"""BaseController - Lớp controller nền tảng cho FastAPI."""

from __future__ import annotations

import logging
from typing import Any, Optional

from fastapi import APIRouter, Request

from core.exceptions import CoreException

logger = logging.getLogger("sda.core.base_controller")


class BaseController:
    """Lớp cơ sở cho mọi controller/route trong hệ thống SDA.

    Cung cấp router chuẩn, xử lý lỗi thống nhất và tiện ích response.
    """

    # Tiền tố route mặc định (ghi đè trong class con)
    _prefix: str = ""
    # Thẻ (tag) cho OpenAPI
    _tags: list[str] = []

    def __init__(self) -> None:
        self._logger = logging.getLogger(f"sda.controller.{self.__class__.__name__}")
        self.router: APIRouter = APIRouter(prefix=self._prefix, tags=self._tags)
        self._register_routes()

    @property
    def logger(self) -> logging.Logger:
        return self._logger

    def _register_routes(self) -> None:
        """Đăng ký routes (ghi đè trong class con)."""
        raise NotImplementedError

    # ------------------------------------------------------------------
    # Xử lý response/error
    # ------------------------------------------------------------------
    @staticmethod
    def ok(data: Any = None, message: str = "Success") -> dict:
        """Tạo response thành công chuẩn."""
        return {"success": True, "message": message, "data": data}

    @staticmethod
    def created(data: Any = None, message: str = "Created") -> dict:
        """Tạo response tạo mới thành công."""
        return {"success": True, "message": message, "data": data}

    @staticmethod
    def handle_core_error(exc: CoreException) -> dict:
        """Chuyển CoreException thành response lỗi chuẩn."""
        return {
            "success": False,
            **exc.to_dict(),
        }

    async def get_request_data(self, request: Request) -> dict:
        """Lấy dữ liệu từ request (json body)."""
        try:
            return await request.json() or {}
        except Exception:
            return {}

