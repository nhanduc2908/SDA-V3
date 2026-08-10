"""Launcher — Universal entry point cho toàn SDA.

Khởi chạy một subsystem SDA từ một lối vào duy nhất: GUI (06_GUI), API server
(03_API), CLI, hoặc worker. Ủy quyền các chế độ sang :mod:`_boot`.

Cách dùng:
    python launcher.py                 # mặc định: Desktop GUI
    python launcher.py gui             # Desktop GUI
    python launcher.py server          # API Gateway demo
    python launcher.py cli [cmd]       # CLI (roles/users/info)
    python launcher.py worker          # worker (chưa triển khai)
    python launcher.py --help          # trợ giúp
"""

from __future__ import annotations

import sys
from typing import Optional, Sequence

# Bảo đảm in được tiếng Việt trên Windows console (cp1252).
try:
    sys.stdout.reconfigure(encoding="utf-8")
except (AttributeError, ValueError):  # pragma: no cover
    pass

from _boot import boot_cli, boot_gui, boot_server, boot_worker


MODES = ("gui", "server", "cli", "worker")


def _print_usage() -> None:
    """In hướng dẫn sử dụng."""
    print(__doc__)
    print("Các chế độ: " + " | ".join(MODES))


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Phân tích đối số và ủy quyền sang subsystem tương ứng."""
    args = list(argv) if argv is not None else sys.argv[1:]

    if not args:
        return boot_gui(sys.argv)

    mode = args[0]
    if mode in ("-h", "--help"):
        _print_usage()
        return 0

    if mode in ("gui",):
        return boot_gui(sys.argv)
    if mode in ("server",):
        return boot_server(sys.argv)
    if mode in ("worker",):
        return boot_worker(sys.argv)
    if mode in ("cli",):
        return boot_cli(args[1:])
    if mode in ("--info", "info"):
        # Thông tin nền tảng: ủy quyền cho lệnh `info` của CLI.
        return boot_cli(["info"])

    print(f"Chế độ không xác định: {mode}")
    _print_usage()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
