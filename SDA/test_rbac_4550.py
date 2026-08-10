# ============================================================
# test_rbac_4550.py - KIỂM TRA RBAC CHO HỆ THỐNG 45-54
# Xác nhận: prefix PLT/SRO/DCI/CTRL + SRP privileged
# Dùng importlib.import_module để nạp package '10_HUB'
# ============================================================
import sys
import io
import os
import importlib

if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

BASE = os.path.dirname(os.path.abspath(__file__))
if BASE not in sys.path:
    sys.path.insert(0, BASE)


def main():
    print("=" * 70)
    print("KIỂM TRA RBAC CHO HỆ THỐNG 45-54")
    print("=" * 70)

    # Nạp authorization qua importlib.import_module để xử lý tên '10_HUB'
    auth_mod = importlib.import_module("10_HUB.rbac.authorization")
    Authorization = auth_mod.Authorization
    auth = Authorization()

    print("\n[1] PREFIX PERMISSION (PLT / SRO / DCI / CTRL):")
    expected = {
        "SPO": "PLT.VIEW", "PMS": "PLT.VIEW", "AIMS": "PLT.VIEW",
        "SRP": "SRO.VIEW", "IDCS": "DCI.VIEW", "DCS": "DCI.VIEW",
        "CMS": "CTRL.VIEW", "EMS": "CTRL.VIEW", "DGS": "CTRL.VIEW", "VGS": "CTRL.VIEW",
    }
    ok = True
    for sid, exp in expected.items():
        got = auth.build_permission_for(sid)
        status = "OK" if got == exp else "FAIL"
        if got != exp:
            ok = False
        print(f"    {sid:6} -> {got:12} (expected {exp:12}) {status}")

    print("\n[2] SRP PRIVILEGED (chỉ admin roles):")
    checks = [
        ("super_admin", True),
        ("system_admin", True),
        ("security_admin", True),
        ("user", False),
        ("guest", False),
        ("analyst", False),
    ]
    ok2 = True
    for role, exp in checks:
        got = auth.can_access_system(role, "SRP")
        status = "OK" if got == exp else "FAIL"
        if got != exp:
            ok2 = False
        print(f"    {role:15} access SRP = {str(got):5} (expected {str(exp):5}) {status}")

    print("\n[3] HỆ THỐNG KHÔNG PRIVILEGED (SPO):")
    got = auth.can_access_system("super_admin", "SPO")
    print(f"    super_admin access SPO = {got}")
    print(f"    Configured privileged systems = {sorted(Authorization.PRIVILEGED_SYSTEMS)}")
    print(f"    Privileged roles = {sorted(Authorization.PRIVILEGED_ROLES)}")

    print("\n[4] KẾT LUẬN:")
    if ok and ok2:
        print("    KET QUA: RBAC cho 45-54 chính xác - PLT/SRO/DCI/CTRL prefix + SRP privileged hoạt động đúng")
    else:
        print("    KET QUA: Có lỗi cần sửa")
    print("=" * 70)


if __name__ == "__main__":
    main()
