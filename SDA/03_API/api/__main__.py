"""Entry point để chạy API Gateway trực tiếp: python -m api."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from examples.example_usage import run_demo  # type: ignore[import-not-found]


if __name__ == "__main__":
    import asyncio

    asyncio.run(run_demo())
