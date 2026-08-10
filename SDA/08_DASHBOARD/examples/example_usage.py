"""Example usage — Ví dụ sử dụng Dashboard System SDA."""

from __future__ import annotations

import logging
import sys
from pathlib import Path

# Thêm thư mục gốc vào sys.path
ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR))

from dashboard.config import DashboardConfig, DashboardConfigManager
from dashboard.data_provider import DataProvider
from dashboard.logging_setup import setup_logging

logger = logging.getLogger("sda.dashboard.example")


def demo_data_provider() -> None:
    """Ví dụ sử dụng DataProvider."""
    print("=" * 60)
    print("VÍ DỤ SỬ DỤNG DATA PROVIDER")
    print("=" * 60)

    # Khởi tạo DataProvider
    provider = DataProvider(api_url="http://localhost:8000")

    # Đăng nhập demo
    print("\n[1] Đăng nhập demo...")
    result = provider.login("admin", "admin123")
    print(f"    → Đăng nhập thành công: {result['user']['full_name']}")
    print(f"    → Demo mode: {provider.is_demo_mode}")

    # Lấy danh sách hệ thống
    print("\n[2] Lấy danh sách hệ thống...")
    systems = provider.get_systems()
    print(f"    → Tổng số hệ thống: {len(systems)}")
    if systems:
        first = systems[0]
        print(f"    → Hệ thống đầu tiên: {first['code']} - {first['system']} ({first['status']})")

    # Lấy dữ liệu tổng quan
    print("\n[3] Lấy dữ liệu tổng quan...")
    overview = provider.get_overview()
    print(f"    → Tổng hệ thống: {overview['total_systems']}")
    print(f"    → Đang chạy: {overview['running_count']}")
    print(f"    → Suy giảm: {overview['degraded_count']}")
    print(f"    → Dừng: {overview['stopped_count']}")
    print(f"    → Uptime TB: {overview['uptime_avg']}%")

    # Lấy cảnh báo
    print("\n[4] Lấy danh sách cảnh báo...")
    alerts = provider.get_alerts(limit=5)
    print(f"    → Số cảnh báo: {len(alerts)}")
    if alerts:
        print(f"    → Cảnh báo đầu tiên: [{alerts[0]['severity']}] {alerts[0]['message']}")

    # Lấy hoạt động
    print("\n[5] Lấy nhật ký hoạt động...")
    activities = provider.get_activity(limit=5)
    print(f"    → Số hoạt động: {len(activities)}")
    if activities:
        print(f"    → Hoạt động đầu tiên: {activities[0]['user']} - {activities[0]['message']}")

    # Đăng xuất
    print("\n[6] Đăng xuất...")
    provider.logout()
    print("    → Đã đăng xuất")

    print("\n✅ Demo hoàn tất!")


def demo_config() -> None:
    """Ví dụ sử dụng DashboardConfig."""
    print("=" * 60)
    print("VÍ DỤ SỬ DỤNG CONFIG")
    print("=" * 60)

    # Nạp cấu hình
    manager = DashboardConfigManager()
    config = manager.load()

    print(f"\n→ Host: {config.host}")
    print(f"→ Port: {config.port}")
    print(f"→ API URL: {config.api_url}")
    print(f"→ Refresh interval: {config.refresh_interval_ms}ms")
    print(f"→ Theme: {config.theme.value}")
    print(f"→ Language: {config.language.value}")
    print(f"→ Debug: {config.debug}")

    # Cập nhật cấu hình
    print("\n→ Cập nhật cấu hình...")
    manager.update(port=9090, debug=True)
    print(f"→ Port mới: {manager.config.port}")
    print(f"→ Debug mới: {manager.config.debug}")


def main() -> None:
    """Hàm chính."""
    setup_logging(debug=True)
    logger.info("Bắt đầu ví dụ Dashboard System SDA")

    demo_config()
    print()
    demo_data_provider()


if __name__ == "__main__":
    main()
