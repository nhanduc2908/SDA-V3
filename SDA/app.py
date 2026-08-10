"""App — Điểm vào ứng dụng chính của SDA.

Tương đương ``main.py`` nhưng dùng tên quy ước ``app``. Khởi động Desktop GUI
(06_GUI) — shell hợp nhất 43 hệ thống / 10 vai trò.

Cách dùng:
    python app.py
"""

from __future__ import annotations

import sys

from _boot import boot_gui


def main(argv: list[str] | None = None) -> int:
    """Khởi động Desktop GUI SDA."""
    return boot_gui(list(argv) if argv is not None else sys.argv)


if __name__ == "__main__":
    raise SystemExit(main())
