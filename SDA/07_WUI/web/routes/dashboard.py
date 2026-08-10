"""Dashboard routes — API dữ liệu dashboard cho Web Application SDA."""

from __future__ import annotations

import logging
from typing import Any, Dict

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse

from web.api_client import ApiClient

logger = logging.getLogger("sda.wui.routes.dashboard")

router = APIRouter()


def get_api_client(request: Request) -> ApiClient:
    """Lấy ApiClient từ app state."""
    return request.app.state.api_client


@router.get("")
async def get_dashboard(
    request: Request,
    client: ApiClient = Depends(get_api_client),
):
    """Lấy dữ liệu dashboard (KPI, charts, system status)."""
    try:
        data = client.get_dashboard_data()
        return JSONResponse(status_code=200, content={"success": True, "data": data})
    except Exception as exc:
        logger.error("Lỗi lấy dữ liệu dashboard: %s", exc)
        return JSONResponse(
            status_code=500,
            content={"success": False, "message": "Không thể lấy dữ liệu dashboard"},
        )
