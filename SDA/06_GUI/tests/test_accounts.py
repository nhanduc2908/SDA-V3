import sys
from pathlib import Path

LOGIN = Path(r"F:\SOCV3\SDA\06_GUI\login")

if str(LOGIN) not in sys.path:
    sys.path.insert(0, str(LOGIN))

from auth_handler import authenticate


TEST_ACCOUNTS = [
    ("superadmin", "SuperAdmin@SDA2026", "super_admin"),
    ("sysadmin", "SysAdmin@SDA2026", "system_admin"),
    ("secadmin", "SecAdmin@SDA2026", "security_admin"),
    ("dba", "DBA@SDA2026", "dba"),
    ("opsmanager", "OpsManager@SDA2026", "operations_manager"),
    ("teamleader", "TeamLeader@SDA2026", "team_leader"),
    ("analyst", "Analyst@SDA2026", "analyst"),
    ("operator", "Operator@SDA2026", "operator"),
    ("user", "User@SDA2026", "user"),
    ("guest", "Guest@SDA2026", "guest"),
]


print()
print("=" * 75)
print("                 SDA ACCOUNT LOGIN TEST")
print("=" * 75)
print()

failed = 0
success = 0


for username, password, expected_role in TEST_ACCOUNTS:

    result = authenticate(
        username,
        password
    )

    if not result.get("success"):

        print(
            f"[FAIL] {username:<15} "
            f"LOGIN ERROR: "
            f"{result.get('message', 'Unknown error')}"
        )

        failed += 1
        continue


    actual_role = result.get("role")


    if actual_role != expected_role:

        print(
            f"[FAIL] {username:<15} "
            f"ROLE={actual_role:<20} "
            f"EXPECTED={expected_role}"
        )

        failed += 1
        continue


    print(
        f"[OK]   {username:<15} "
        f"ROLE={actual_role}"
    )

    success += 1


print()
print("=" * 75)
print("RESULT")
print("=" * 75)

print(
    f"TOTAL   : {len(TEST_ACCOUNTS)}"
)

print(
    f"SUCCESS : {success}"
)

print(
    f"FAILED  : {failed}"
)

print()


if failed == 0:

    print(
        "[PASS] 10/10 ACCOUNT LOGIN SUCCESS"
    )

    sys.exit(0)

else:

    print(
        f"[FAIL] {failed} ACCOUNT(S) FAILED"
    )

    sys.exit(1)
