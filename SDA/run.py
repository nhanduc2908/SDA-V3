"""Run — Runner tổng hợp cho SDA.

Ủy quyền sang :mod:`main` để có một lối vào thống nhất.

Cách dùng:
    python run.py            # chạy Desktop GUI
    python run.py --server   # chạy API Gateway
    python run.py --cli      # chạy CLI
"""

from __future__ import annotations

import sys

from main import main


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
