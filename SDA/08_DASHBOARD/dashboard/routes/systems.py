"""Systems routes — API quản lý hệ thống cho Dashboard System SDA."""

from __future__ import annotations

import logging
from typing import Any, Dict, Optional

from fastapi import APIRouter, Depends, Query, Request
from fastapi.responses import JSONResponse

from dashboard.data_provider import DataProvider
from dashboard.exceptions import DataProviderError

logger = logging.getLogger("sda.dashboard.routes.systems")

router = APIRouter()


def get_data_provider(request: Request) -> DataProvider:
    """Lấy DataProvider từ app state."""
    return request.app.state.data_provider


@router.get("")
async def get_systems(
    request: Request,
    group: Optional[str] = Query(None, description="Lọc theo nhóm"),
    status: Optional[str] = Query(None, description="Lọc theo trạng thái"),
    provider: DataProvider = Depends(get_data_provider),
):
    """Lấy danh sách 44 hệ thống."""
    try:
        systems = provider.get_systems()

        # Lọc theo nhóm
        if group:
            systems = [s for s in systems if s["group"] == group]

        # Lọc theo trạng thái
        if status:
            systems = [s for s in systems if s["status"] == status]

        return JSONResponse(status_code=200, content={"success": True, "data": systems})
    except Exception as exc:
        logger.error("Lỗi lấy danh sách hệ thống: %s", exc)
        return JSONResponse(
            status_code=500,
            content={"success": False, "message": "Không thể lấy danh sách hệ thống"},
        )


@router.patch("/{system_code}")
async def update_system_status(
    system_code: str,
    request: Request,
    provider: DataProvider = Depends(get_data_provider),
):
    """Cập nhật trạng thái hệ thống."""
    try:
        body = await request.json()
        new_status = body.get("status", "")

        if not new_status:
            return JSONResponse(
                status_code=400,
                content={"success": False, "message": "Thiếu trường status"},
            )

        result = provider.update_system_status(system_code, new_status)
        return JSONResponse(status_code=200, content={"success": True, "data": result})
    except DataProviderError as exc:
        return JSONResponse(
            status_code=400,
            content={"success": False, "message": str(exc)},
        )
    except Exception as exc:
        logger.error("Lỗi cập nhật trạng thái hệ thống %s: %s", system_code, exc)
        return JSONResponse(
            status_code=500,
            content={"success": False, "message": "Không thể cập nhật trạng thái"},
        )
