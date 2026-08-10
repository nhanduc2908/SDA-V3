"""__main__ — Chạy Dashboard System từ command line."""

from __future__ import annotations

import sys
from pathlib import Path

# Đảm bảo import được package `dashboard`
ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from dashboard.app import app

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8081, reload=True)
