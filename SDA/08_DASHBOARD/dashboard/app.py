"""App — FastAPI application factory cho Dashboard System SDA."""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Any, Dict, Optional

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from dashboard.config import DashboardConfig, DashboardConfigManager
from dashboard.constants import APP_NAME, APP_VERSION
from dashboard.data_provider import DataProvider
from dashboard.logging_setup import setup_logging

logger = logging.getLogger("sda.dashboard.app")

# Đường dẫn gốc
BASE_DIR = Path(__file__).resolve().parent.parent
TEMPLATES_DIR = BASE_DIR / "templates"
STATIC_DIR = BASE_DIR / "static"


def create_app(config: Optional[DashboardConfig] = None) -> FastAPI:
    """Tạo FastAPI application."""
    # Cấu hình
    if config is None:
        config = DashboardConfigManager().load()

    # Logging
    setup_logging(config.debug)

    # App
    app = FastAPI(
        title=APP_NAME,
        version=APP_VERSION,
        description="Dashboard System — Bảng điều khiển trực quan cho hệ thống SDA",
    )

    # Lưu config vào app.state
    app.state.config = config
    app.state.data_provider = DataProvider(config.api_url)

    # Templates
    templates = Jinja2Templates(directory=str(TEMPLATES_DIR))

    # Static files
    app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

    # Middleware
    from dashboard.middleware.auth_middleware import AuthMiddleware

    app.add_middleware(AuthMiddleware)

    # Routes
    from dashboard.routes import (
        activity,
        alerts,
        auth,
        charts,
        overview,
        page_routes,
        systems,
    )

    app.include_router(auth.router, prefix="/api/v1/auth", tags=["auth"])
    app.include_router(overview.router, prefix="/api/v1/overview", tags=["overview"])
    app.include_router(systems.router, prefix="/api/v1/systems", tags=["systems"])
    app.include_router(charts.router, prefix="/api/v1/charts", tags=["charts"])
    app.include_router(alerts.router, prefix="/api/v1/alerts", tags=["alerts"])
    app.include_router(activity.router, prefix="/api/v1/activity", tags=["activity"])
    app.include_router(page_routes.router, tags=["pages"])

    # Root
    @app.get("/", response_class=HTMLResponse)
    async def root(request: Request):
        return RedirectResponse(url="/login")

    # Health check
    @app.get("/health")
    async def health():
        return {"status": "ok", "app": APP_NAME, "version": APP_VERSION}

    logger.info("Dashboard System SDA đã khởi tạo: %s v%s", APP_NAME, APP_VERSION)
    return app


# Singleton app instance
app = create_app()
