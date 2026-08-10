"""Entry point để chạy Database System trực tiếp: python -m database."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from examples.example_usage import run_demo  # type: ignore[import-not-found]


if __name__ == "__main__":
    run_demo()
