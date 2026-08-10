"""Auth routes — Xác thực người dùng cho Web Application SDA."""

from __future__ import annotations

import logging
import uuid
from typing import Any, Dict

from fastapi import APIRouter, Depends, Request
from fastapi.responses import JSONResponse, RedirectResponse
from pydantic import BaseModel

from web.api_client import ApiClient
from web.exceptions import AuthError

logger = logging.getLogger("sda.wui.routes.auth")

router = APIRouter()

# Session cookie key (khớp với middleware)
SESSION_KEY = "sda_wui_session"


class LoginRequest(BaseModel):
    """Request đăng nhập."""

    username: str
    password: str


def get_api_client(request: Request) -> ApiClient:
    """Lấy ApiClient từ app state."""
    return request.app.state.api_client


@router.post("/login")
async def login(
    request: Request,
    body: LoginRequest,
    client: ApiClient = Depends(get_api_client),
):
    """API đăng nhập — trả về token + user."""
    try:
        result = client.login(body.username, body.password)
        return JSONResponse(
            status_code=200,
            content={
                "success": True,
                "access_token": result.get("access_token"),
                "user": result.get("user"),
                "demo_mode": result.get("demo_mode", False),
            },
        )
    except AuthError as exc:
        return JSONResponse(
            status_code=401,
            content={
                "success": False,
                "error": {
                    "code": "AUTH_ERROR",
                    "message": str(exc),
                },
            },
        )


@router.post("/logout")
async def logout(
    request: Request,
    client: ApiClient = Depends(get_api_client),
):
    """API đăng xuất."""
    client.logout()
    return JSONResponse(status_code=200, content={"success": True})


@router.get("/me")
async def me(
    request: Request,
    client: ApiClient = Depends(get_api_client),
):
    """Lấy thông tin người dùng hiện tại."""
    user = client.current_user
    if not user:
        return JSONResponse(
            status_code=401,
            content={"success": False, "message": "Chưa đăng nhập"},
        )
    return JSONResponse(status_code=200, content={"success": True, "user": user})
