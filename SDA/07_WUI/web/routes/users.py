"""Users routes — API quản lý người dùng cho Web Application SDA."""

from __future__ import annotations

import logging
from typing import Any, Dict, Optional

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from web.api_client import ApiClient
from web.constants import UserRole

logger = logging.getLogger("sda.wui.routes.users")

router = APIRouter()


def get_api_client(request: Request) -> ApiClient:
    """Lấy ApiClient từ app state."""
    return request.app.state.api_client


class UserCreateRequest(BaseModel):
    """Request tạo người dùng mới."""

    username: str
    password: str
    full_name: str
    email: str
    role: str = UserRole.USER.value
    is_active: bool = True


class UserUpdateRequest(BaseModel):
    """Request cập nhật người dùng."""

    full_name: Optional[str] = None
    email: Optional[str] = None
    role: Optional[str] = None
    is_active: Optional[bool] = None


@router.get("")
async def get_users(
    request: Request,
    client: ApiClient = Depends(get_api_client),
):
    """Lấy danh sách người dùng."""
    try:
        users = client.get_users()
        return JSONResponse(status_code=200, content={"success": True, "data": users})
    except Exception as exc:
        logger.error("Lỗi lấy danh sách người dùng: %s", exc)
        return JSONResponse(
            status_code=500,
            content={"success": False, "message": "Không thể lấy danh sách người dùng"},
        )


@router.post("")
async def create_user(
    body: UserCreateRequest,
    request: Request,
    client: ApiClient = Depends(get_api_client),
):
    """Tạo người dùng mới."""
    valid_roles = [r.value for r in UserRole]
    if body.role not in valid_roles:
        return JSONResponse(
            status_code=400,
            content={
                "success": False,
                "message": f"Vai trò không hợp lệ. Hợp lệ: {', '.join(valid_roles)}",
            },
        )

    try:
        data = body.model_dump()
        result = client.create_user(data)
        return JSONResponse(status_code=201, content={"success": True, "data": result})
    except Exception as exc:
        logger.error("Lỗi tạo người dùng: %s", exc)
        return JSONResponse(
            status_code=500,
            content={"success": False, "message": "Không thể tạo người dùng"},
        )


@router.put("/{user_id}")
async def update_user(
    user_id: int,
    body: UserUpdateRequest,
    request: Request,
    client: ApiClient = Depends(get_api_client),
):
    """Cập nhật người dùng."""
    try:
        data = body.model_dump(exclude_none=True)
        result = client.update_user(user_id, data)
        return JSONResponse(status_code=200, content={"success": True, "data": result})
    except Exception as exc:
        logger.error("Lỗi cập nhật người dùng %s: %s", user_id, exc)
        return JSONResponse(
            status_code=500,
            content={"success": False, "message": "Không thể cập nhật người dùng"},
        )


@router.delete("/{user_id}")
async def delete_user(
    user_id: int,
    request: Request,
    client: ApiClient = Depends(get_api_client),
):
    """Xóa người dùng."""
    try:
        success = client.delete_user(user_id)
        if success:
            return JSONResponse(status_code=200, content={"success": True})
        return JSONResponse(
            status_code=404,
            content={"success": False, "message": "Không tìm thấy người dùng"},
        )
    except Exception as exc:
        logger.error("Lỗi xóa người dùng %s: %s", user_id, exc)
        return JSONResponse(
            status_code=500,
            content={"success": False, "message": "Không thể xóa người dùng"},
        )
