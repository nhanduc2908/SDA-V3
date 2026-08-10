"""Ví dụ API Gateway - 5 VERSION API, VERSION 5 (v5) dùng SECRET KEY.

Đảm bảo hệ thống ĐỦ API để TẢI các chức năng của mọi hệ thống SDA.
"""

from __future__ import annotations

import sys
from pathlib import Path

# Đảm bảo có thể import package `api` khi chạy trực tiếp
ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from api.auth import ApiCredential, AuthManager
from api.constants import (
    API_VERSIONS,
    HEADER_API_KEY,
    HEADER_SECRET_KEY,
    SECRET_KEY_VERSION,
)
from api.exceptions import ApiGatewayException
from api.gateway import APIGateway, GatewayConfig
from api.routes import register_all_api


async def run_demo() -> None:
    """Chạy demo API Gateway."""
    print("=" * 60)
    print("SDA API GATEWAY - 5 VERSION API + FULL API REGISTRY")
    print("=" * 60)

    # =================================================================
    # 1. Tạo AuthManager với API keys (v1-v4) và secret keys (v5)
    # =================================================================
    auth = AuthManager()

    api_key = AuthManager.generate_api_key()
    auth.register_credential(
        ApiCredential(
            client_id="client-a",
            name="Client A",
            api_key=api_key,
            allowed_versions=API_VERSIONS,
        )
    )
    secret_key_v5 = AuthManager.generate_secret_key()
    auth.register_secret_key("client-x", secret_key_v5)

    print(f"\n[1] Credentials:")
    print(f"    - API Key (v1-v4): {api_key[:8]}...")
    print(f"    - SECRET KEY (v5): {secret_key_v5[:8]}... (BÍ MẬT)")

    # =================================================================
    # 2. Tạo Gateway + Đăng ký TOÀN BỘ API cho mọi hệ thống
    # =================================================================
    config = GatewayConfig(versions=API_VERSIONS, secret_key_version=SECRET_KEY_VERSION)
    gw = APIGateway(auth_manager=auth, config=config)

    total_routes = register_all_api(gw, versions=API_VERSIONS)
    print(f"\n[2] Registered ALL API routes: {total_routes} routes")
    print(f"    → 5 versions × (CRUD resources) của mọi hệ thống SDA")

    # =================================================================
    # 3. Kiểm tra ĐỦ API tải các chức năng hệ thống khác
    # =================================================================
    print("\n[3] ĐẢM BẢO ĐỦ API TẢI CÁC CHỨC NĂNG HỆ THỐNG KHÁC:")
    test_cases = [
        ("v1", "users", "Quản lý người dùng (UMS)"),
        ("v2", "documents", "Quản lý tài liệu (DMS)"),
        ("v3", "workflows", "Quy trình làm việc (WFS)"),
        ("v4", "metrics", "Giám sát hệ thống (MON)"),
        ("v5", "settings", "Quản trị hệ thống (ADMIN)"),
        ("v1", "tasks", "Quản lý công việc (TASK)"),
        ("v2", "files", "Quản lý file (FMS)"),
        ("v3", "reports", "Báo cáo (ANALYTICS)"),
        ("v4", "backups", "Sao lưu (BRS)"),
        ("v5", "models", "Mô hình AI (SDAIS)"),
    ]

    check_results = []
    for version, path, desc in test_cases:
        try:
            header = (
                {HEADER_SECRET_KEY: secret_key_v5}
                if version == SECRET_KEY_VERSION
                else {HEADER_API_KEY: api_key}
            )
            result = await gw.dispatch(version, path, "GET", headers=header)
            check_results.append((desc, version, "OK", result["data"]["service"]))
        except ApiGatewayException as exc:
            check_results.append((desc, version, "FAIL", exc.error_code))

    for desc, version, status, detail in check_results:
        print(f"    {version} {desc:35s} → {status} ({detail})")

    # =================================================================
    # 4. Danh sách resource theo hệ thống
    # =================================================================
    print("\n[4] Tổng hợp resource API theo hệ thống:")
    from api.routes import RouteRegistry

    registry = RouteRegistry(gw)
    by_system = registry.resources_by_system()
    for system, resources in by_system.items():
        print(f"    {system}: {', '.join(resources)}")

    # =================================================================
    # 5. Dispatch v5 với SECRET KEY (bí mật)
    # =================================================================
    print(f"\n[5] Testing {SECRET_KEY_VERSION} với SECRET KEY:")
    try:
        result = await gw.dispatch(
            SECRET_KEY_VERSION,
            "users",
            "GET",
            headers={HEADER_SECRET_KEY: secret_key_v5},
        )
        print(f"    {SECRET_KEY_VERSION}: OK -> {result['data']['service']}")
    except ApiGatewayException as exc:
        print(f"    {SECRET_KEY_VERSION}: FAIL - {exc.message}")

    # =================================================================
    # 6. Health check
    # =================================================================
    print("\n[6] Gateway health:")
    health = gw.health_check()
    print(f"    Versions: {health['versions']}")
    print(f"    Secret key version: {health['secret_key_version']}")
    print(f"    Tổng route: {health['routes_count']}")

    print("\n" + "=" * 60)
    print("API GATEWAY DEMO COMPLETED SUCCESSFULLY")
    print(f"→ 5 VERSION API: {API_VERSIONS}")
    print(f"→ Version 5 (v5) dùng SECRET KEY bí mật")
    print(f"→ ĐỦ API tải các chức năng của mọi hệ thống SDA")
    print("=" * 60)


if __name__ == "__main__":
    import asyncio

    asyncio.run(run_demo())
