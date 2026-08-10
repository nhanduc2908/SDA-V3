"""Page routes — Các route trả về trang HTML cho Web Application SDA."""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Any, Dict

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from web.constants import APP_NAME, APP_VERSION, SYSTEMS

logger = logging.getLogger("sda.wui.routes.pages")

router = APIRouter()

# Đường dẫn templates
BASE_DIR = Path(__file__).resolve().parent.parent.parent
TEMPLATES_DIR = BASE_DIR / "templates"
templates = Jinja2Templates(directory=str(TEMPLATES_DIR))


def _base_context(request: Request) -> Dict[str, Any]:
    """Context chung cho tất cả trang."""
    user = request.app.state.api_client.current_user
    return {
        "app_name": APP_NAME,
        "app_version": APP_VERSION,
        "user": user,
        "is_demo": request.app.state.api_client.is_demo_mode,
    }


@router.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    """Trang đăng nhập."""
    context = _base_context(request)
    return templates.TemplateResponse(request, "login.html", context)


@router.get("/dashboard", response_class=HTMLResponse)
async def dashboard_page(request: Request):
    """Trang dashboard."""
    context = _base_context(request)
    return templates.TemplateResponse(request, "dashboard.html", context)


@router.get("/systems", response_class=HTMLResponse)
async def systems_page(request: Request):
    """Trang quản lý 44 hệ thống."""
    context = _base_context(request)
    context["systems"] = SYSTEMS
    return templates.TemplateResponse(request, "systems.html", context)


@router.get("/users", response_class=HTMLResponse)
async def users_page(request: Request):
    """Trang quản lý người dùng."""
    context = _base_context(request)
    return templates.TemplateResponse(request, "users.html", context)


@router.get("/reports", response_class=HTMLResponse)
async def reports_page(request: Request):
    """Trang báo cáo."""
    context = _base_context(request)
    return templates.TemplateResponse(request, "reports.html", context)


@router.get("/logs", response_class=HTMLResponse)
async def logs_page(request: Request):
    """Trang xem log."""
    context = _base_context(request)
    return templates.TemplateResponse(request, "logs.html", context)
