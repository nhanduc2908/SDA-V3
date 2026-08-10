"""Alerts routes — API cảnh báo cho Dashboard System SDA."""

from __future__ import annotations

import logging
from typing import Optional

from fastapi import APIRouter, Depends, Query, Request
from fastapi.responses import JSONResponse

from dashboard.data_provider import DataProvider

logger = logging.getLogger("sda.dashboard.routes.alerts")

router = APIRouter()


def get_data_provider(request: Request) -> DataProvider:
    """Lấy DataProvider từ app state."""
    return request.app.state.data_provider


@router.get("")
async def get_alerts(
    request: Request,
    limit: int = Query(50, ge=1, le=200, description="Số lượng tối đa"),
    severity: Optional[str] = Query(None, description="Lọc theo mức độ"),
    provider: DataProvider = Depends(get_data_provider),
):
    """Lấy danh sách cảnh báo."""
    try:
        alerts = provider.get_alerts(limit=limit, severity=severity)
        return JSONResponse(status_code=200, content={"success": True, "data": alerts})
    except Exception as exc:
        logger.error("Lỗi lấy danh sách cảnh báo: %s", exc)
        return JSONResponse(
            status_code=500,
            content={"success": False, "message": "Không thể lấy danh sách cảnh báo"},
        )
