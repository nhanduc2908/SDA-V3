from pathlib import Path
import sys

GUI_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GUI_ROOT))

from login.auth_handler import AuthHandler
from login.session_manager import SessionManager


TEST_ACCOUNTS = {
    "superadmin": ("SuperAdmin@123", "super_admin"),
    "sysadmin": ("SysAdmin@123", "system_admin"),
    "secadmin": ("SecAdmin@123", "security_admin"),
    "dba": ("DBA@123", "dba"),
    "opsmanager": ("OpsManager@123", "operations_manager"),
    "teamleader": ("TeamLeader@123", "team_leader"),
    "analyst": ("Analyst@123", "analyst"),
    "operator": ("Operator@123", "operator"),
    "user": ("User@123", "user"),
    "guest": ("Guest@123", "guest"),
}


def main():

    print()
    print("=" * 75)
    print("                 SDA ACCOUNT LOGIN TEST")
    print("=" * 75)

    print(f"[INFO] GUI ROOT : {GUI_ROOT}")

    auth = AuthHandler()

    accounts = auth.get_accounts()

    print(f"[INFO] ACCOUNT FILE  : {auth.accounts_file}")
    print(f"[INFO] ACCOUNT TOTAL : {len(accounts)}")
    print()

    passed = 0
    failed = 0

    for username, (password, expected_role) in TEST_ACCOUNTS.items():

        print("-" * 75)
        print(f"TEST ACCOUNT : {username}")
        print(f"EXPECTED ROLE: {expected_role}")

        account = auth.get_account(username)

        if not account:
            print("[FAIL] ACCOUNT NOT FOUND")
            failed += 1
            continue

        print(f"[OK] ACCOUNT FOUND")
        print(f"[OK] CONFIGURED ROLE : {account.get('role')}")
        print(f"[OK] ACTIVE          : {account.get('active')}")

        user = auth.authenticate(
            username,
            password
        )

        if not user:
            print("[FAIL] LOGIN / AUTHENTICATION")
            failed += 1
            continue

        print("[PASS] LOGIN")

        actual_role = user.get("role")

        if actual_role != expected_role:
            print(
                f"[FAIL] ROLE "
                f"ACTUAL={actual_role} "
                f"EXPECTED={expected_role}"
            )
            failed += 1
            continue

        print(f"[PASS] ROLE = {actual_role}")

        session = SessionManager()

        session_data = session.create_session(user)

        if not session_data:
            print("[FAIL] SESSION CREATE")
            failed += 1
            continue

        print("[PASS] SESSION CREATE")

        if not session.is_authenticated():
            print("[FAIL] SESSION AUTHENTICATION")
            failed += 1
            continue

        print("[PASS] SESSION AUTHENTICATED")

        current_user = session.get_current_user()

        if not current_user:
            print("[FAIL] GET CURRENT USER")
            failed += 1
            continue

        print(
            f"[PASS] CURRENT USER = "
            f"{current_user.get('username')}"
        )

        if not session.has_role(expected_role):
            print("[FAIL] SESSION ROLE")
            failed += 1
            continue

        print(
            f"[PASS] SESSION ROLE = "
            f"{expected_role}"
        )

        session.logout()

        if session.is_authenticated():
            print("[FAIL] LOGOUT")
            failed += 1
            continue

        print("[PASS] LOGOUT")

        passed += 1

        print(
            f"[PASS] {username} "
            f"COMPLETE"
        )

    print()
    print("=" * 75)
    print("                              RESULT")
    print("=" * 75)

    print(f"TOTAL   : {len(TEST_ACCOUNTS)}")
    print(f"SUCCESS : {passed}")
    print(f"FAILED  : {failed}")

    print()

    if failed == 0:
        print("[PASS] 10/10 ACCOUNT LOGIN TEST PASSED")
        return 0

    print(f"[FAIL] {failed} ACCOUNT(S) FAILED")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
