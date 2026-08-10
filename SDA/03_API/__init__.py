"""API Gateway - Hệ thống điều phối, xác thực, bảo vệ API của SDA.

Tập trung routing, authentication.
Hỗ trợ 5 VERSION API (v1..v5). VERSION 5 sử dụng SECRET KEY.
"""

__version__ = "1.0.0"
__author__ = "SDA Team"

from api.gateway import APIGateway, GatewayConfig
from api.auth import (
    AuthManager,
    ApiKeyAuthenticator,
    SecretKeyAuthenticator,
    TokenAuthenticator,
)
from api.router import APIRouter
from api.routes import (
    RouteRegistry,
    register_all_api,
    RESOURCE_SCHEMAS,
)

__all__ = [
    "APIGateway",
    "GatewayConfig",
    "AuthManager",
    "ApiKeyAuthenticator",
    "SecretKeyAuthenticator",
    "TokenAuthenticator",
    "APIRouter",
    "RouteRegistry",
    "register_all_api",
    "RESOURCE_SCHEMAS",
]
