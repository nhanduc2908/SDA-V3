"""Systems routes — API quản lý 44 hệ thống cho Web Application SDA."""

from __future__ import annotations

import logging
from typing import Any, Dict, Optional

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from web.api_client import ApiClient
from web.constants import SystemStatus

logger = logging.getLogger("sda.wui.routes.systems")

router = APIRouter()


def get_api_client(request: Request) -> ApiClient:
    """Lấy ApiClient từ app state."""
    return request.app.state.api_client


class UpdateStatusRequest(BaseModel):
    """Request cập nhật trạng thái hệ thống."""

    status: str


@router.get("")
async def get_systems(
    request: Request,
    client: ApiClient = Depends(get_api_client),
):
    """Lấy danh sách 44 hệ thống."""
    try:
        systems = client.get_systems()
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
    body: UpdateStatusRequest,
    request: Request,
    client: ApiClient = Depends(get_api_client),
):
    """Cập nhật trạng thái hệ thống."""
    valid_statuses = [s.value for s in SystemStatus]
    if body.status not in valid_statuses:
        return JSONResponse(
            status_code=400,
            content={
                "success": False,
                "message": f"Trạng thái không hợp lệ. Hợp lệ: {', '.join(valid_statuses)}",
            },
        )

    try:
        result = client.update_system_status(system_code, body.status)
        return JSONResponse(status_code=200, content={"success": True, "data": result})
    except Exception as exc:
        logger.error("Lỗi cập nhật trạng thái hệ thống %s: %s", system_code, exc)
        return JSONResponse(
            status_code=500,
            content={"success": False, "message": "Không thể cập nhật trạng thái"},
        )
