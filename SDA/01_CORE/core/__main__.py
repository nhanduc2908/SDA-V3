"""Entry point để chạy Core System trực tiếp: python -m core."""

from __future__ import annotations

import asyncio
import sys
from pathlib import Path

# Đảm bảo có thể import core khi chạy từ thư mục 01_CORE
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core.examples_runner import run_examples  # type: ignore[import-not-found]


if __name__ == "__main__":
    asyncio.run(run_examples())
