"""App — FastAPI application factory cho Web Application SDA."""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Any, Dict, Optional

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from web.api_client import ApiClient
from web.config import WebConfig, WebConfigManager
from web.constants import APP_NAME, APP_VERSION
from web.logging_setup import setup_logging

logger = logging.getLogger("sda.wui.app")

# Đường dẫn gốc
BASE_DIR = Path(__file__).resolve().parent.parent
TEMPLATES_DIR = BASE_DIR / "templates"
STATIC_DIR = BASE_DIR / "static"


def create_app(config: Optional[WebConfig] = None) -> FastAPI:
    """Tạo FastAPI application."""
    # Cấu hình
    if config is None:
        config = WebConfigManager().load()

    # Logging
    setup_logging(config.debug)

    # App
    app = FastAPI(
        title=APP_NAME,
        version=APP_VERSION,
        description="Web Application — Giao diện web (FastAPI) cho hệ thống SDA",
    )

    # Lưu config vào app.state
    app.state.config = config
    app.state.api_client = ApiClient(config.api_url)

    # Templates
    templates = Jinja2Templates(directory=str(TEMPLATES_DIR))

    # Static files
    app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

    # Middleware
    from web.middleware.auth_middleware import AuthMiddleware

    app.add_middleware(AuthMiddleware)

    # Routes
    from web.routes import auth, dashboard, logs, page_routes, reports, systems, users

    app.include_router(auth.router, prefix="/api/v1/auth", tags=["auth"])
    app.include_router(dashboard.router, prefix="/api/v1/dashboard", tags=["dashboard"])
    app.include_router(systems.router, prefix="/api/v1/systems", tags=["systems"])
    app.include_router(users.router, prefix="/api/v1/users", tags=["users"])
    app.include_router(reports.router, prefix="/api/v1/reports", tags=["reports"])
    app.include_router(logs.router, prefix="/api/v1/logs", tags=["logs"])
    app.include_router(page_routes.router, tags=["pages"])

    # Root
    @app.get("/", response_class=HTMLResponse)
    async def root(request: Request):
        return RedirectResponse(url="/login")

    # Health check
    @app.get("/health")
    async def health():
        return {"status": "ok", "app": APP_NAME, "version": APP_VERSION}

    logger.info("Web Application SDA đã khởi tạo: %s v%s", APP_NAME, APP_VERSION)
    return app


# Singleton app instance
app = create_app()
