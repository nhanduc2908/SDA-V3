"""Example usage — Ví dụ sử dụng package `web` của Web Application SDA.

Chạy: python -m web.examples.example_usage
"""

from __future__ import annotations

import logging
import sys
from pathlib import Path

# Đảm bảo import được package `web`
ROOT = Path(__file__).resolve().parent.parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from web.api_client import ApiClient
from web.config import WebConfig, WebConfigManager
from web.constants import APP_NAME, APP_VERSION, SYSTEMS, SystemStatus
from web.logging_setup import setup_logging

logger = logging.getLogger("sda.wui.example")


def main() -> None:
    """Chạy ví dụ sử dụng Web Application SDA."""
    setup_logging(debug=True)

    print("=" * 60)
    print(f"  {APP_NAME} v{APP_VERSION} — Ví dụ sử dụng")
    print("=" * 60)

    # 1. Cấu hình
    print("\n[1] Nạp cấu hình...")
    config = WebConfigManager().load()
    print(f"    Host: {config.host}:{config.port}")
    print(f"    API URL: {config.api_url}")

    # 2. API Client
    print("\n[2] Khởi tạo ApiClient...")
    client = ApiClient(config.api_url)

    # 3. Đăng nhập demo
    print("\n[3] Đăng nhập demo (admin/admin123)...")
    try:
        result = client.login("admin", "admin123")
        print(f"    Đăng nhập thành công: {result['user']['full_name']}")
        print(f"    Demo mode: {result.get('demo_mode', False)}")
    except Exception as exc:
        print(f"    Lỗi đăng nhập: {exc}")
        return

    # 4. Lấy danh sách hệ thống
    print("\n[4] Lấy danh sách 44 hệ thống...")
    systems = client.get_systems()
    print(f"    Tổng số hệ thống: {len(systems)}")
    running = sum(1 for s in systems if s["status"] == SystemStatus.RUNNING.value)
    print(f"    Đang chạy: {running}")

    # 5. Dashboard
    print("\n[5] Lấy dữ liệu dashboard...")
    dashboard = client.get_dashboard_data()
    print(f"    Uptime trung bình: {dashboard['uptime_avg']}%")
    print(f"    CPU trung bình: {dashboard['cpu_avg']}%")

    # 6. Người dùng
    print("\n[6] Lấy danh sách người dùng...")
    users = client.get_users()
    print(f"    Tổng số người dùng: {len(users)}")

    # 7. Logs
    print("\n[7] Lấy log hệ thống...")
    logs = client.get_logs(limit=5)
    print(f"    Số log lấy được: {len(logs)}")

    # 8. Báo cáo
    print("\n[8] Tạo báo cáo...")
    report = client.generate_report("summary")
    print(f"    Báo cáo #{report['id']}: {report['title']}")

    # 9. Đăng xuất
    print("\n[9] Đăng xuất...")
    client.logout()
    print("    Đã đăng xuất")

    print("\n" + "=" * 60)
    print("  Ví dụ hoàn tất thành công!")
    print("=" * 60)


if __name__ == "__main__":
    main()
