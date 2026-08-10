# ============================================================
# test_43_systems_check.py - KIỂM TRA 43 HỆ THỐNG TRONG SDA
# Xác nhận hệ thống có đủ chức năng của 43 hệ thống
# ============================================================

import sys
import os
import io
from pathlib import Path

# Đảm bảo in UTF-8 trên Windows console
if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

# Đảm bảo chạy từ bất kỳ thư mục nào
BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE))

from path_manager import initialize_paths
initialize_paths(mount_cwd=False)

from gui.system_registry import get_registry
from gui.systems_config import SYSTEMS, HUB_SYSTEM


def check_dir_functions(system):
    """Đếm file chức năng (py) trong thư mục hệ thống."""
    path = BASE / system.get("path", "")
    if not path.exists():
        return 0, []
    if not path.is_dir():
        return 0, []
    py_files = [f.name for f in path.rglob("*.py")]
    return len(py_files), py_files[:5]


def main():
    print("=" * 80)
    print("KIỂM TRA ĐỒNG BỘ 43 HỆ THỐNG VÀO SDA")
    print("=" * 80)

    reg = get_registry()
    stats = reg.refresh()

    print("\n[1] THỐNG KÊ TỔNG QUAN:")
    print(f"    Tổng hệ thống trong registry: {stats['total']}")
    print(f"    Sẵn sàng (có thư mục + file): {stats['present']}")
    print(f"    Thư mục trống: {stats['empty']}")
    print(f"    Thiếu thư mục: {stats['missing']}")
    print(f"    Online (port mở): {stats['online']}")

    print("\n[2] CHI TIẾT 43 HỆ THỐNG VÀ CHỨC NĂNG:")
    print("-" * 80)
    print(f"{'CODE':15} {'STATUS':10} {'FILES':6} NAME")
    print("-" * 80)

    configured = list(SYSTEMS)
    detected_present = 0
    missing_folders = []

    for s in reg.get_all():
        nfiles, _ = check_dir_functions(s)
        if s["status"] == "present":
            detected_present += 1
        if s["status"] == "missing":
            missing_folders.append(s["code"])
        print(f"{s['code']:15} {s['status']:10} {nfiles:6} {s['name']}")

    hub = HUB_SYSTEM
    hub_path = BASE / hub.get("path", "")
    hub_files = len([f for f in hub_path.rglob("*.py")]) if hub_path.exists() else 0
    print(f"{hub['code']:15} {'hub':10} {hub_files:6} {hub['name']} (10_HUB)")

    print("\n[3] KẾT QUẢ ĐỒNG BỘ:")
    print(f"    - Số hệ thống cấu hình trong systems_config.py: {len(configured)}")
    print(f"    - HUB (Service Hub): 1")
    print(f"    - Tổng hệ thống registry: {len(reg.get_all())}")
    print(f"    - Hệ thống có thư mục + file (sẵn sàng): {detected_present}")
    print(f"    - Hệ thống thiếu thư mục: {len(missing_folders)}")
    if missing_folders:
        print(f"      Danh sách thiếu: {', '.join(missing_folders)}")

    # Xác nhận HUB quản lý 43 hệ thống
    print("\n[4] KẾT NỐI HUB - 43 HỆ THỐNG:")
    try:
        from gui.system_integration import get_integration
        integration = get_integration()
        health = integration.health_check()
        print(f"    - Integration initialized: {health['is_initialized']}")
        print(f"    - Hub health: {health.get('hub_health')}")
        print(f"    - Registered systems in hub: {health.get('registered_systems')}")
        if integration.is_initialized:
            result = integration.register_all_systems()
            print(f"    - Register 43 systems: {result}")
    except Exception as e:
        print(f"    - Không thể khởi tạo integration: {e}")

    print("\n[5] KẾT LUẬN:")
    if len(reg.get_all()) == 43 and detected_present == 43:
        print("    ✅ Hệ thống đã đồng bộ đủ 43 hệ thống và có đầy đủ chức năng!")
    else:
        print(f"    ⚠️ Hệ thống có {len(reg.get_all())} hệ thống, sẵn sàng {detected_present}/43.")
        if missing_folders:
            print(f"       Cần tạo thư mục/chức năng cho: {', '.join(missing_folders)}")
    print("=" * 80)


if __name__ == "__main__":
    main()
