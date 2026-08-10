"""Page routes — Các trang HTML cho Dashboard System SDA."""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Any, Dict

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from dashboard.constants import APP_NAME, APP_VERSION

logger = logging.getLogger("sda.dashboard.routes.pages")

router = APIRouter()

# Đường dẫn templates
BASE_DIR = Path(__file__).resolve().parent.parent.parent
TEMPLATES_DIR = BASE_DIR / "templates"
templates = Jinja2Templates(directory=str(TEMPLATES_DIR))


def _base_context(request: Request) -> Dict[str, Any]:
    """Tạo context cơ bản cho template."""
    return {
        "request": request,
        "app_name": APP_NAME,
        "app_version": APP_VERSION,
        "current_user": request.cookies.get("sda_dashboard_session", ""),
    }


@router.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    """Trang đăng nhập."""
    context = _base_context(request)
    return templates.TemplateResponse(request, "login.html", context)


@router.get("/dashboard", response_class=HTMLResponse)
async def dashboard_page(request: Request):
    """Trang tổng quan."""
    context = _base_context(request)
    return templates.TemplateResponse(request, "dashboard.html", context)


@router.get("/systems", response_class=HTMLResponse)
async def systems_page(request: Request):
    """Trang danh sách hệ thống."""
    context = _base_context(request)
    return templates.TemplateResponse(request, "systems.html", context)


@router.get("/alerts", response_class=HTMLResponse)
async def alerts_page(request: Request):
    """Trang cảnh báo."""
    context = _base_context(request)
    return templates.TemplateResponse(request, "alerts.html", context)


@router.get("/activity", response_class=HTMLResponse)
async def activity_page(request: Request):
    """Trang nhật ký hoạt động."""
    context = _base_context(request)
    return templates.TemplateResponse(request, "activity.html", context)

