# ============================================================
# test_4554_smoke.py - KIỂM TRA SMOKE 10 HỆ THỐNG 45-54
# ============================================================
import sys
import io
from pathlib import Path

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE))


def test_service(pkg, mod, expected_code):
    """Kiểm tra service hoạt động."""
    try:
        import importlib
        m = importlib.import_module(f"{pkg}.{mod}")
        # Tìm class service chính
        cls = [v for v in vars(m).values()
               if isinstance(v, type) and hasattr(v, 'get_stats') and hasattr(v, 'health_check')]
        if not cls:
            return False, "no service class"
        inst = cls[0]()
        stats = inst.get_stats()
        if stats.get("system") != expected_code:
            return False, f"code mismatch: {stats.get('system')}"
        health = inst.health_check()
        if health.get("status") != "healthy":
            return False, f"health: {health.get('status')}"
        return True, f"{stats.get('status')} | {stats}"
    except Exception as e:
        return False, str(e)


def main():
    print("=" * 80)
    print("KIỂM TRA SMOKE 10 HỆ THỐNG 45-54")
    print("=" * 80)

    tests = [
        ("45_SPO", "spo_service", "SPO"),
        ("46_PMS", "pms_service", "PMS"),
        ("47_AIMS", "aims_service", "AIMS"),
        ("48_SRP", "srp_service", "SRP"),
        ("49_IDCS", "idcs_service", "IDCS"),
        ("50_DCS", "dcs_service", "DCS"),
        ("51_CMS", "cms_service", "CMS"),
        ("52_EMS", "ems_service", "EMS"),
        ("53_DGS", "dgs_service", "DGS"),
        ("54_VGS", "vgs_service", "VGS"),
    ]

    passed = 0
    failed = 0
    for pkg, mod, code in tests:
        ok, msg = test_service(pkg, mod, code)
        status = "✅" if ok else "❌"
        print(f"  {status} {code} ({pkg}): {msg}")
        if ok:
            passed += 1
        else:
            failed += 1

    print("=" * 80)
    print(f"KẾT QUẢ: {passed}/{len(tests)} PASS, {failed} FAIL")
    print("=" * 80)
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
