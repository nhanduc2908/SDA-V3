"""Boot helpers — Kết nối root SDA với các subsystem (GUI, server, CLI).

Thiết lập ``sys.path`` để có thể import package ``gui`` (06_GUI) và các
subsystem khác từ thư mục gốc SDA, rồi ủy quyền khởi động cho module đích.
"""

from __future__ import annotations

import os
import sys
from typing import Optional, Sequence

# Thư mục gốc SDA (nơi chứa setup.py / main.py).
_ROOT = os.path.dirname(os.path.abspath(__file__))
_GUI_DIR = os.path.join(_ROOT, "06_GUI")


def _ensure_on_path(path: str) -> None:
    """Thêm ``path`` vào sys.path nếu chưa có."""
    norm = os.path.normcase(os.path.abspath(path))
    if norm not in {os.path.normcase(p) for p in sys.path}:
        sys.path.insert(0, path)


def _ensure_gui_path() -> None:
    """Bảo đảm có thể import ``gui`` package từ 06_GUI."""
    _ensure_on_path(_GUI_DIR)


def boot_gui(argv: Optional[Sequence[str]] = None) -> int:
    """Khởi động Desktop GUI (06_GUI — Tkinter).

    Chạy trực tiếp script ``06_GUI/main.py`` (Tkinter). Import deferred để
    tránh phụ thuộc Tkinter khi chỉ dùng CLI/server.
    """
    _ = argv  # GUI Tkinter không nhận đối số qua boot.
    _ensure_gui_path()
    try:
        import runpy

        runpy.run_path(os.path.join(_GUI_DIR, "main.py"), run_name="__main__")
        return 0
    except Exception as exc:  # pragma: no cover
        print(f"Không thể khởi động GUI: {exc}")
        return 1


def boot_gui_shell(argv: Optional[Sequence[str]] = None) -> int:
    """Khởi động Desktop GUI qua MainWindowShell (kiến trúc hợp nhất)."""
    _ensure_gui_path()
    # Import deferred để tránh vòng lặp với gui.app.
    from PySide6.QtWidgets import QApplication

    from gui.config import GuiConfigManager
    from gui.logging_setup import setup_logging
    from gui.shell.main_window import MainWindowShell
    from gui.theme import build_stylesheet

    setup_logging()
    app = QApplication(list(argv) if argv is not None else sys.argv)
    app.setApplicationName("SDA Desktop")

    config_manager = GuiConfigManager()
    config = config_manager.load()
    app.setStyleSheet(build_stylesheet(config.theme))

    window = MainWindowShell(config)
    window.show()
    return app.exec()


def boot_server(argv: Optional[Sequence[str]] = None) -> int:
    """Khởi động API Gateway (03_API) — nếu có backend.

    Dùng demo runner của 03_API (xem ``03_API/api/__main__.py``). Khi backend
    thật sẵn sàng, thay bằng bootstrap service thực.
    """
    _ = argv  # giữ chỗ; runner demo không nhận arg
    _ensure_on_path(os.path.join(_ROOT, "03_API"))
    try:
        import asyncio

        from examples.example_usage import run_demo

        asyncio.run(run_demo())
        return 0
    except ImportError as exc:  # pragma: no cover
        print(f"Không thể khởi động server: {exc}")
        print("Cài đặt backend: pip install -r requirements-prod.txt")
        return 1


def boot_cli(argv: Optional[Sequence[str]] = None) -> int:
    """Chạy CLI của SDA.

    ``cli.py`` nhận các đối số sau cờ chế độ (bỏ ``--cli`` nếu có). Khi không
có đối số nào, CLI hiển thị thông tin mặc định.
    """
    _ensure_on_path(_ROOT)
    _ensure_gui_path()
    args = list(argv) if argv is not None else []
    # Bỏ cờ chế độ ``--cli`` nếu nó nằm đầu danh sách.
    if args and args[0] in ("--cli",):
        args = args[1:]
    try:
        from cli import main as cli_main

        return cli_main(args)
    except ImportError as exc:  # pragma: no cover
        print(f"Không thể khởi động CLI: {exc}")
        return 1


def boot_worker(argv: Optional[Sequence[str]] = None) -> int:
    """Chạy worker (nền) của SDA.

    Hiện tại worker chưa có triển khai riêng; trả về thông báo hướng dẫn.
    Khi worker thật sẵn sàng, thay bằng bootstrap worker service.
    """
    _ = argv
    print("Worker SDA chưa được triển khai trong phiên bản này.")
    print("Dùng: python launcher.py gui | server | cli")
    return 0


__all__ = [
    "boot_cli",
    "boot_gui",
    "boot_gui_shell",
    "boot_server",
    "boot_worker",
]
