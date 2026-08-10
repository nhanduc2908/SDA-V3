# ============================================================
# test_services_smoke.py - SMOKE TEST 9 DỊCH VỤ MỚI
# ============================================================

import sys
import io
import os
import importlib.util

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8")

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)


def load_service(directory, module):
    path = os.path.join(BASE, directory, module + ".py")
    spec = importlib.util.spec_from_file_location(f"{directory}.{module}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    print("SMOKE TEST 9 DỊCH VỤ MỚI")
    print("=" * 50)

    # MOBILE
    m = load_service("09_MOBILE", "mobile_service").MobileService()
    m.register_device("D1", {"model": "iPhone"})
    print(f"MOBILE: {m.get_stats()}")

    # MON
    mon = load_service("33_MON", "monitor_service").MonitorService()
    mon.check_health("GUI")
    print(f"MON: {mon.get_stats()}")

    # NOC
    n = load_service("34_NOC", "noc_service").NOCService()
    n.register_device("R1", "Router1", "router", "10.0.0.1")
    print(f"NOC: {n.get_network_status()}")

    # ROC
    r = load_service("35_ROC", "roc_service").ROCService()
    r.register_node("N1", "Node1")
    r.update_usage("N1", 90, 70, 50)
    print(f"ROC: {r.optimize_node('N1')}")

    # CACHE
    c = load_service("13_CACHE", "cache_service").CacheService()
    c.set("key", "value", 100)
    print(f"CACHE: get={c.get('key')} stats={c.get_stats()}")

    # NTS
    nt = load_service("36_NTS", "notification_service").NotificationService()
    nt.send("a@sda.com", "email", "Hi", "Body")
    print(f"NTS: {nt.get_delivery_stats()}")

    # BRS
    b = load_service("37_BRS", "backup_service").BackupService()
    b.create_backup("/source", "/target")
    print(f"BRS: {b.get_stats()}")

    # ADMIN
    a = load_service("38_ADMIN", "admin_service").AdminService()
    a.log_action("login", "admin", "system")
    print(f"ADMIN: {a.get_stats()}")

    # DOCS
    d = load_service("43_DOCS", "docs_service").DocService()
    d.create_document("API Guide", "How to use API", "api")
    print(f"DOCS: {d.get_stats()}")

    # KIỂM TRA HUB INTEGRATION
    from gui.system_integration import get_integration
    i = get_integration()
    print(f"HUB: initialized={i.is_initialized} registered={i.health_check()['registered_systems']}")

    print("=" * 50)
    print("✅ TẤT CẢ 9 DỊCH VỤ MỚI HOẠT ĐỘNG")


if __name__ == "__main__":
    main()
