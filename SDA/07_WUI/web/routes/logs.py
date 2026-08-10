"""Logs routes — API xem log hệ thống cho Web Application SDA."""

from __future__ import annotations

import logging
from typing import Any, Dict, List, Optional

from fastapi import APIRouter, Depends, Query, Request
from fastapi.responses import JSONResponse

from web.api_client import ApiClient
from web.constants import LOG_LEVELS, DEFAULT_LOG_LIMIT

logger = logging.getLogger("sda.wui.routes.logs")

router = APIRouter()


def get_api_client(request: Request) -> ApiClient:
    """Lấy ApiClient từ app state."""
    return request.app.state.api_client


@router.get("")
async def get_logs(
    request: Request,
    limit: int = Query(DEFAULT_LOG_LIMIT, ge=1, le=1000),
    level: Optional[str] = Query(None),
    client: ApiClient = Depends(get_api_client),
):
    """Lấy log hệ thống."""
    if level and level not in LOG_LEVELS:
        return JSONResponse(
            status_code=400,
            content={
                "success": False,
                "message": f"Mức log không hợp lệ. Hợp lệ: {', '.join(LOG_LEVELS)}",
            },
        )

    try:
        logs = client.get_logs(limit=limit, level=level)
        return JSONResponse(status_code=200, content={"success": True, "data": logs})
    except Exception as exc:
        logger.error("Lỗi lấy log: %s", exc)
        return JSONResponse(
            status_code=500,
            content={"success": False, "message": "Không thể lấy log hệ thống"},
        )
