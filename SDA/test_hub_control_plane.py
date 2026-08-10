# ============================================================
# test_hub_control_plane.py - KIỂM TRA HUB CONTROL PLANE
# Xác nhận Discovery / Registry / RBAC / Navigation / Health
# ============================================================

import sys
import os
import io
from pathlib import Path

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE))

from path_manager import initialize_paths
_pm = initialize_paths(mount_cwd=False)

# Import ControlPlane (as part of 10_HUB package via importlib)
import importlib
_control_plane_mod = importlib.import_module('10_HUB.control_plane')
ControlPlane = _control_plane_mod.ControlPlane

# Import systems_config để làm fallback
from gui.systems_config import SYSTEMS, HUB_SYSTEM


def main():
    print("=" * 80)
    print("KIỂM TRA HUB CONTROL PLANE (SDA HMPC Architecture)")
    print("=" * 80)

    # Khởi tạo Control Plane với root = SDA
    cp = ControlPlane(root=BASE)
    print("\n[1] CONTROL PLANE KHỞI TẠO:")
    print(f"    - Initialized: {cp.initialized}")

    # Bootstrap với fallback từ systems_config
    fallback = list(SYSTEMS)
    print("\n[2] BOOTSTRAP (Discovery + Registry + RBAC + Navigation):")
    report = cp.bootstrap(fallback_systems=fallback)
    print(f"    - Discovery: {report['steps'][0]['detail']}")
    print(f"    - Registration: {report['steps'][1]['detail']}")
    print(f"    - Dependency: {report['steps'][2]['detail']}")
    print(f"    - Health: {report['steps'][3]['detail']}")
    print(f"    - RBAC: {report['steps'][4]['detail']}")
    print(f"    - Navigation: {report['steps'][5]['detail']}")
    print(f"    - Total systems registered: {report['total_systems']}")

    # Kiểm tra số hệ thống
    print("\n[3] SỐ LƯỢNG HỆ THỐNG:")
    total = cp.system_registry.count()
    print(f"    - Systems registered: {total}")
    print(f"    - Navigation items: {cp.navigation_registry.count()}")
    print(f"    - Permissions: {cp.permission_registry.count()}")
    print(f"    - Services: {cp.service_registry.count()}")

    # Kiểm tra navigation cho super_admin
    print("\n[4] NAVIGATION (super_admin):")
    menu = cp.get_navigation("super_admin")
    print(f"    - Groups: {len(menu)}")
    for g in menu:
        print(f"      {g['icon']} {g['label']}: {len(g['items'])} items")

    # Kiểm tra sidebar cho guest
    print("\n[5] SIDEBAR (guest - lọc RBAC):")
    sidebar = cp.get_sidebar("guest", include_health=True)
    print(f"    - Overview: {sidebar.get('overview')}")
    print(f"    - Total systems (guest): {sidebar['total_systems']}")
    for g in sidebar["menu"]:
        items = [(i['system_id'], i.get('health', '')) for i in g["items"]]
        print(f"      {g['icon']} {g['label']}: {items}")

    # Kiểm tra RBAC
    print("\n[6] RBAC:")
    auth = cp.authorization
    print(f"    - super_admin truy cập DMS: {auth.can_access_system('super_admin', 'DMS')}")
    print(f"    - guest truy cập DMS: {auth.can_access_system('guest', 'DMS')}")
    print(f"    - guest truy cập GUI: {auth.can_access_system('guest', 'GUI')}")

    # Kiểm tra Lifecycle
    print("\n[7] LIFECYCLE:")
    result = cp.lifecycle_action("start", "DMS")
    print(f"    - Start DMS: {result}")
    result = cp.lifecycle_action("stop", "DMS")
    print(f"    - Stop DMS: {result}")

    # Kiểm tra Event Bus
    print("\n[8] EVENT BUS:")
    received = []
    cp.event_bus.subscribe("DOCUMENT_CREATED", lambda e: received.append(e))
    result = cp.publish_event("DOCUMENT_CREATED", {"id": "doc1"}, source="DMS")
    print(f"    - Published: {result}")
    print(f"    - Received: {len(received)} event(s)")

    # Kiểm tra API
    print("\n[9] API:")
    api_status = cp.api.get_status()
    print(f"    - Components: {api_status['components']}")
    perm = cp.api.list_permissions()
    print(f"    - Permissions via API: {perm['count']}")
    sys_list = cp.api.systems.list_systems("super_admin")
    print(f"    - Systems via API: {sys_list['count']}")

    # Tổng kết
    print("\n[10] KẾT LUẬN:")
    status = cp.status()
    print(f"    - Systems: {status['systems']}")
    print(f"    - Navigation: {status['navigation_items']}")
    print(f"    - Permissions: {status['permissions']}")
    print(f"    - Services: {status['services']}")
    print(f"    - Dependency: {status['dependency']}")
    print(f"    - Health: {status['health']}")

    if status["systems"] >= 43:
        print("    ✅ HUB Control Plane hoạt động với 43+ hệ thống!")
    else:
        print(f"    ⚠️ Chỉ có {status['systems']} hệ thống được đăng ký.")
    print("=" * 80)


if __name__ == "__main__":
    main()
