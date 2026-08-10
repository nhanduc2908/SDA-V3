"""Activity routes — API nhật ký hoạt động cho Dashboard System SDA."""

from __future__ import annotations

import logging
from typing import Optional

from fastapi import APIRouter, Depends, Query, Request
from fastapi.responses import JSONResponse

from dashboard.data_provider import DataProvider

logger = logging.getLogger("sda.dashboard.routes.activity")

router = APIRouter()


def get_data_provider(request: Request) -> DataProvider:
    """Lấy DataProvider từ app state."""
    return request.app.state.data_provider


@router.get("")
async def get_activity(
    request: Request,
    limit: int = Query(100, ge=1, le=500, description="Số lượng tối đa"),
    activity_type: Optional[str] = Query(None, description="Lọc theo loại hoạt động"),
    provider: DataProvider = Depends(get_data_provider),
):
    """Lấy nhật ký hoạt động."""
    try:
        activities = provider.get_activity(limit=limit, activity_type=activity_type)
        return JSONResponse(
            status_code=200, content={"success": True, "data": activities}
        )
    except Exception as exc:
        logger.error("Lỗi lấy nhật ký hoạt động: %s", exc)
        return JSONResponse(
            status_code=500,
            content={"success": False, "message": "Không thể lấy nhật ký hoạt động"},
        )
