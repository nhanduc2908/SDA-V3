"""Worker — Điểm vào cho worker nền của SDA.

Dành cho các tác vụ nền (queue, scheduler, notification). Hiện tại trả về
thông báo rằng worker sẽ được triển khai khi queue/scheduler sẵn sàng.

Cách dùng:
    python worker.py
"""

from __future__ import annotations

import sys
from typing import Optional, Sequence


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Khởi động worker nền SDA."""
    _ = argv
    print("SDA Worker: chưa có task nền được đăng ký.")
    print("Sẽ kết nối 32_QUEUE / 31_SCHEDULER khi triển khai.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
