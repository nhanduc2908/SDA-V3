"""Server — Khởi động API Gateway (03_API) cho SDA.

Cách dùng:
    python server.py
"""

from __future__ import annotations

import sys

from _boot import boot_server


def main(argv: list[str] | None = None) -> int:
    """Khởi động API Gateway SDA."""
    return boot_server(list(argv) if argv is not None else sys.argv)


if __name__ == "__main__":
    raise SystemExit(main())
