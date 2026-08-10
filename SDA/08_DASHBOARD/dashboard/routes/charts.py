"""Charts routes — API dữ liệu biểu đồ cho Dashboard System SDA."""

from __future__ import annotations

import logging

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse

from dashboard.data_provider import DataProvider

logger = logging.getLogger("sda.dashboard.routes.charts")

router = APIRouter()


def get_data_provider(request: Request) -> DataProvider:
    """Lấy DataProvider từ app state."""
    return request.app.state.data_provider


@router.get("")
async def get_charts(
    request: Request,
    provider: DataProvider = Depends(get_data_provider),
):
    """Lấy dữ liệu biểu đồ."""
    try:
        data = provider.get_charts()
        return JSONResponse(status_code=200, content={"success": True, "data": data})
    except Exception as exc:
        logger.error("Lỗi lấy dữ liệu biểu đồ: %s", exc)
        return JSONResponse(
            status_code=500,
            content={"success": False, "message": "Không thể lấy dữ liệu biểu đồ"},
        )
