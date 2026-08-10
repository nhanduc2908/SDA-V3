"""Main — Entry point cho Dashboard System SDA."""

from __future__ import annotations

import logging
import os
import sys
from pathlib import Path

# Đảm bảo import được package `dashboard`
ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import uvicorn

from dashboard.config import DashboardConfig, DashboardConfigManager
from dashboard.constants import APP_NAME, APP_VERSION, DEFAULT_HOST, DEFAULT_PORT

logger = logging.getLogger("sda.dashboard.main")


def main() -> None:
    """Khởi động Dashboard System."""
    # Nạp cấu hình
    config_manager = DashboardConfigManager()
    config = config_manager.load()

    # In thông tin khởi động
    print("=" * 60)
    print(f"  {APP_NAME} v{APP_VERSION}")
    print(f"  Dashboard System — Bảng điều khiển trực quan SDA")
    print(f"  URL: http://{config.host}:{config.port}")
    print(f"  Debug: {config.debug}")
    print("=" * 60)
    print("  Tài khoản demo: admin/admin123, user/user123")
    print("=" * 60)

    # Chạy uvicorn
    uvicorn.run(
        "dashboard.app:app",
        host=config.host,
        port=config.port,
        reload=config.debug,
        log_level="debug" if config.debug else "info",
    )


if __name__ == "__main__":
    main()
