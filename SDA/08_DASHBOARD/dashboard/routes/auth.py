"""Auth routes — API xác thực cho Dashboard System SDA."""

from __future__ import annotations

import logging
from typing import Any, Dict

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse

from dashboard.data_provider import DataProvider
from dashboard.exceptions import AuthError

logger = logging.getLogger("sda.dashboard.routes.auth")

router = APIRouter()


def get_data_provider(request: Request) -> DataProvider:
    """Lấy DataProvider từ app state."""
    return request.app.state.data_provider


@router.post("/login")
async def login(
    request: Request,
    provider: DataProvider = Depends(get_data_provider),
):
    """Đăng nhập — trả về token + thông tin người dùng."""
    try:
        body = await request.json()
        username = body.get("username", "")
        password = body.get("password", "")

        if not username or not password:
            return JSONResponse(
                status_code=400,
                content={
                    "success": False,
                    "message": "Tên đăng nhập và mật khẩu không được để trống",
                },
            )

        result = provider.login(username, password)

        # Tạo session cookie
        response = JSONResponse(status_code=200, content=result)
        response.set_cookie(
            key="sda_dashboard_session",
            value=f"sda-session-{result.get('access_token', '')}",
            httponly=True,
            max_age=3600,
        )
        return response

    except AuthError as exc:
        return JSONResponse(
            status_code=401,
            content={"success": False, "message": str(exc)},
        )
    except Exception as exc:
        logger.error("Lỗi đăng nhập: %s", exc)
        return JSONResponse(
            status_code=500,
            content={"success": False, "message": "Lỗi máy chủ nội bộ"},
        )


@router.post("/logout")
async def logout(
    request: Request,
    provider: DataProvider = Depends(get_data_provider),
):
    """Đăng xuất — xóa session."""
    provider.logout()
    response = JSONResponse(
        status_code=200,
        content={"success": True, "message": "Đăng xuất thành công"},
    )
    response.delete_cookie("sda_dashboard_session")
    return response
