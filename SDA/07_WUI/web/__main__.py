"""__main__ — Chạy Web Application SDA bằng `python -m web`."""

from __future__ import annotations

import os
import sys
from pathlib import Path

# Đảm bảo import được package `web` khi chạy trực tiếp
ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from web.logging_setup import setup_logging

setup_logging()

import uvicorn

host = os.getenv("SDA_WUI_HOST", "0.0.0.0")
port = int(os.getenv("SDA_WUI_PORT", "8080"))

uvicorn.run("web.app:app", host=host, port=port, log_level="info")
