"""Logging setup — Thiết lập logging cho Dashboard System SDA."""

from __future__ import annotations

import logging
import logging.config
import os
from typing import Optional

# Cấu hình logging mặc định
DEFAULT_LOGGING_CONFIG = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "standard": {
            "format": "%(asctime)s [%(levelname)s] %(name)s: %(message)s",
            "datefmt": "%Y-%m-%d %H:%M:%S",
        },
        "detailed": {
            "format": "%(asctime)s [%(levelname)s] %(name)s :: %(module)s:%(lineno)d :: %(message)s",
            "datefmt": "%Y-%m-%d %H:%M:%S",
        },
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "level": "DEBUG",
            "formatter": "standard",
            "stream": "ext://sys.stdout",
        },
        "file": {
            "class": "logging.handlers.RotatingFileHandler",
            "level": "INFO",
            "formatter": "detailed",
            "filename": "logs/sda_dashboard.log",
            "maxBytes": 10 * 1024 * 1024,  # 10MB
            "backupCount": 5,
            "encoding": "utf-8",
        },
    },
    "root": {
        "level": "INFO",
        "handlers": ["console", "file"],
    },
    "loggers": {
        "sda": {
            "level": "DEBUG",
            "handlers": ["console", "file"],
            "propagate": False,
        },
        "uvicorn": {
            "level": "INFO",
            "propagate": False,
        },
    },
}


def setup_logging(debug: bool = False) -> None:
    """Thiết lập logging dựa trên cấu hình."""
    level = "DEBUG" if debug else "INFO"

    logging_config = dict(DEFAULT_LOGGING_CONFIG)
    logging_config["root"]["level"] = level
    logging_config["loggers"]["sda"]["level"] = level

    # Tạo thư mục logs nếu cần
    os.makedirs("logs", exist_ok=True)

    logging.config.dictConfig(logging_config)
    logging.getLogger("sda").info("Logging configured: level=%s", level)
