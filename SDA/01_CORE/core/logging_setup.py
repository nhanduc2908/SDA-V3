"""Logging setup - Thiết lập logging cho toàn hệ thống SDA."""

from __future__ import annotations

import logging
import logging.config
from typing import Optional

from core.config import AppConfig
from core.constants import Environment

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
            "filename": "logs/sda.log",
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


def setup_logging(config: AppConfig) -> None:
    """Thiết lập logging dựa trên cấu hình."""

    # Điều chỉnh level theo environment
    level = "DEBUG" if config.debug else "INFO"
    if config.environment == Environment.PRODUCTION:
        level = "WARNING"

    logging_config = dict(DEFAULT_LOGGING_CONFIG)
    logging_config["root"]["level"] = level
    logging_config["loggers"]["sda"]["level"] = level

    # Tạo thư mục logs nếu cần
    import os

    os.makedirs("logs", exist_ok=True)

    logging.config.dictConfig(logging_config)
    logging.getLogger("sda").info(
        "Logging configured: level=%s environment=%s", level, config.environment.value
    )
