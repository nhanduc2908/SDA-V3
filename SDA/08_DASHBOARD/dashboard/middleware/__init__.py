"""Middleware package — Các middleware cho Dashboard System SDA."""

from __future__ import annotations

from dashboard.middleware.auth_middleware import AuthMiddleware

__all__ = ["AuthMiddleware"]
