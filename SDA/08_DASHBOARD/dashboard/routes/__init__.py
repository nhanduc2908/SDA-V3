"""Routes package — Các API routes cho Dashboard System SDA."""

from __future__ import annotations

from dashboard.routes import (
    activity,
    alerts,
    auth,
    charts,
    overview,
    page_routes,
    systems,
)

__all__ = ["activity", "alerts", "auth", "charts", "overview", "page_routes", "systems"]
