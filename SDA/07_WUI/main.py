"""Main — Entry point chạy Web Application SDA (07_WUI).

Sử dụng: python main.py
"""

from __future__ import annotations

import logging
import os
import sys
from pathlib import Path

# Đảm bảo import được package `web` khi chạy trực tiếp
ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from web.logging_setup import setup_logging

logger = logging.getLogger("sda.wui.main")


def main() -> int:
    """Khởi động Web Application SDA."""
    # Cấu hình logging
    setup_logging()

    # Import uvicorn (sau khi logging đã sẵn sàng)
    import uvicorn

    host = os.getenv("SDA_WUI_HOST", "0.0.0.0")
    port = int(os.getenv("SDA_WUI_PORT", "8080"))
    debug = os.getenv("SDA_WUI_DEBUG", "false").lower() in ("1", "true", "yes")

    logger.info("Khởi động SDA Web Application tại http://%s:%s", host, port)
    uvicorn.run(
        "web.app:app",
        host=host,
        port=port,
        reload=debug,
        log_level="info",
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
