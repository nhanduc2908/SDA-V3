import sys
from pathlib import Path

GUI = Path(__file__).resolve().parents[1]

if str(GUI) not in sys.path:
    sys.path.insert(0, str(GUI))

from services.role_router import (
    ROLE_MODULES,
    is_valid_role
)


ROLES = [
    "super_admin",
    "system_admin",
    "security_admin",
    "dba",
    "operations_manager",
    "team_leader",
    "analyst",
    "operator",
    "user",
    "guest",
]


print("=" * 70)
print("SDA ROLE ROUTER CHECK")
print("=" * 70)

failed = 0

for role in ROLES:

    if not is_valid_role(role):

        print(f"[FAIL] {role}")
        failed += 1
        continue

    module = ROLE_MODULES[role]

    print(
        f"[OK]   {role:<22} -> {module}"
    )


print()
print("=" * 70)

if failed == 0:

    print(
        "[PASS] ALL 10 ROLE ROUTES ARE VALID"
    )

else:

    print(
        f"[FAIL] {failed} ROLE ROUTE(S)"
    )

    sys.exit(1)
