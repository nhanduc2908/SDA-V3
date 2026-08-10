from __future__ import annotations

import sys
import json
import csv
import sqlite3
import importlib
import traceback
from pathlib import Path
from datetime import datetime


# ============================================================
# PATH
# ============================================================

GUI = Path(r"F:\SOCV3\SDA\06_GUI")
SDA = GUI.parent

TEST_REPORT_DIR = GUI / "reports"
TEST_REPORT_DIR.mkdir(
    parents=True,
    exist_ok=True
)

TIMESTAMP = datetime.now().strftime(
    "%Y%m%d_%H%M%S"
)


# ============================================================
# IMPORT PATH
# ============================================================

if str(GUI) not in sys.path:
    sys.path.insert(0, str(GUI))


# ============================================================
# TEST ACCOUNTS
# ============================================================

EXPECTED_ACCOUNTS = [

    {
        "username": "superadmin",
        "password": "SuperAdmin@SDA2026",
        "role": "super_admin",
    },

    {
        "username": "sysadmin",
        "password": "SysAdmin@SDA2026",
        "role": "system_admin",
    },

    {
        "username": "secadmin",
        "password": "SecAdmin@SDA2026",
        "role": "security_admin",
    },

    {
        "username": "dba",
        "password": "DBA@SDA2026",
        "role": "dba",
    },

    {
        "username": "opsmanager",
        "password": "OpsManager@SDA2026",
        "role": "operations_manager",
    },

    {
        "username": "teamleader",
        "password": "TeamLeader@SDA2026",
        "role": "team_leader",
    },

    {
        "username": "analyst",
        "password": "Analyst@SDA2026",
        "role": "analyst",
    },

    {
        "username": "operator",
        "password": "Operator@SDA2026",
        "role": "operator",
    },

    {
        "username": "user",
        "password": "User@SDA2026",
        "role": "user",
    },

    {
        "username": "guest",
        "password": "Guest@SDA2026",
        "role": "guest",
    },
]


EXPECTED_ROLES = {
    item["role"]
    for item in EXPECTED_ACCOUNTS
}


# ============================================================
# TEST RESULT MODEL
# ============================================================

results = []


def add_result(
    category,
    test,
    status,
    detail="",
    username="",
    role=""
):

    results.append(
        {
            "category": category,
            "test": test,
            "status": status,
            "username": username,
            "role": role,
            "detail": detail,
        }
    )


def passed():
    return sum(
        1
        for item in results
        if item["status"] == "PASS"
    )


def failed():
    return sum(
        1
        for item in results
        if item["status"] == "FAIL"
    )


def warning():
    return sum(
        1
        for item in results
        if item["status"] == "WARN"
    )


def section(title):

    print()
    print("=" * 100)
    print(title)
    print("=" * 100)


def test_result(
    status,
    label,
    detail=""
):

    color = {
        "PASS": "\033[92m",
        "FAIL": "\033[91m",
        "WARN": "\033[93m",
    }.get(status, "")

    reset = "\033[0m"

    print(
        f"{color}[{status}]{reset} "
        f"{label:<45} "
        f"{detail}"
    )


# ============================================================
# START
# ============================================================

print()
print("=" * 100)
print("                         SDA AUTO TEST V2")
print("=" * 100)
print()

print(
    "ROOT :",
    SDA
)

print(
    "GUI  :",
    GUI
)

print(
    "TIME :",
    datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )
)


# ============================================================
# 01 - FILE STRUCTURE
# ============================================================

section(
    "01. FILE / MODULE STRUCTURE"
)

required_files = [

    GUI / "login" / "__init__.py",

    GUI / "login" / "auth_handler.py",

    GUI / "login" / "login_window.py",

    GUI / "login" / "session_manager.py",

    GUI / "login" / "role_permissions.py",

    GUI / "services" / "role_router.py",

    GUI / "dashboards" / "__init__.py",
]


for path in required_files:

    if path.exists():

        add_result(
            "STRUCTURE",
            path.name,
            "PASS",
            str(path)
        )

        test_result(
            "PASS",
            path.name
        )

    else:

        add_result(
            "STRUCTURE",
            path.name,
            "FAIL",
            f"Missing: {path}"
        )

        test_result(
            "FAIL",
            path.name,
            "FILE NOT FOUND"
        )


# ============================================================
# 02 - IMPORT AUTH
# ============================================================

section(
    "02. AUTHENTICATION MODULE"
)

auth_module = None

try:

    auth_module = importlib.import_module(
        "login.auth_handler"
    )

    add_result(
        "IMPORT",
        "auth_handler",
        "PASS"
    )

    test_result(
        "PASS",
        "Import auth_handler"
    )

except Exception as exc:

    add_result(
        "IMPORT",
        "auth_handler",
        "FAIL",
        str(exc)
    )

    test_result(
        "FAIL",
        "Import auth_handler",
        str(exc)
    )


# ============================================================
# 03 - REQUIRED AUTH FUNCTIONS
# ============================================================

if auth_module:

    required_functions = [
        "authenticate",
        "normalize_role",
        "get_accounts",
        "check_role",
    ]

    for name in required_functions:

        exists = hasattr(
            auth_module,
            name
        )

        if exists:

            add_result(
                "AUTH API",
                name,
                "PASS"
            )

            test_result(
                "PASS",
                f"Auth function: {name}"
            )

        else:

            add_result(
                "AUTH API",
                name,
                "FAIL",
                "Function missing"
            )

            test_result(
                "FAIL",
                f"Auth function: {name}"
            )


# ============================================================
# 04 - ROLE NORMALIZATION
# ============================================================

section(
    "04. ROLE NORMALIZATION"
)

role_aliases = {

    "SUPER_ADMIN":
        "super_admin",

    "SYS_ADMIN":
        "system_admin",

    "SEC_ADMIN":
        "security_admin",

    "DBA":
        "dba",

    "OPS_MANAGER":
        "operations_manager",

    "TEAM_LEADER":
        "team_leader",

    "ANALYST":
        "analyst",

    "OPERATOR":
        "operator",

    "USER":
        "user",

    "GUEST":
        "guest",
}


if auth_module:

    normalize_role = getattr(
        auth_module,
        "normalize_role",
        None
    )

    if normalize_role:

        for raw, expected in role_aliases.items():

            try:

                actual = normalize_role(
                    raw
                )

                if actual == expected:

                    add_result(
                        "ROLE",
                        f"Normalize {raw}",
                        "PASS",
                        f"{actual}"
                    )

                    test_result(
                        "PASS",
                        f"{raw} -> {actual}"
                    )

                else:

                    add_result(
                        "ROLE",
                        f"Normalize {raw}",
                        "FAIL",
                        f"Expected={expected}, Actual={actual}"
                    )

                    test_result(
                        "FAIL",
                        f"{raw} -> {actual}",
                        f"Expected {expected}"
                    )

            except Exception as exc:

                add_result(
                    "ROLE",
                    f"Normalize {raw}",
                    "FAIL",
                    str(exc)
                )

                test_result(
                    "FAIL",
                    f"Normalize {raw}",
                    str(exc)
                )


# ============================================================
# 05 - ROLE ROUTER
# ============================================================

section(
    "05. ROLE ROUTER"
)

router_module = None

try:

    router_module = importlib.import_module(
        "services.role_router"
    )

    add_result(
        "ROUTER",
        "Import role_router",
        "PASS"
    )

    test_result(
        "PASS",
        "Import role_router"
    )

except Exception as exc:

    add_result(
        "ROUTER",
        "Import role_router",
        "FAIL",
        str(exc)
    )

    test_result(
        "FAIL",
        "Import role_router",
        str(exc)
    )


role_modules = {}

if router_module:

    role_modules = getattr(
        router_module,
        "ROLE_MODULES",
        {}
    )

    if not isinstance(
        role_modules,
        dict
    ):

        role_modules = {}

        add_result(
            "ROUTER",
            "ROLE_MODULES",
            "FAIL",
            "ROLE_MODULES is not dict"
        )

        test_result(
            "FAIL",
            "ROLE_MODULES"
        )

    else:

        add_result(
            "ROUTER",
            "ROLE_MODULES",
            "PASS",
            f"{len(role_modules)} roles"
        )

        test_result(
            "PASS",
            "ROLE_MODULES",
            f"{len(role_modules)} roles"
        )


# ============================================================
# 06 - TEST EVERY ROLE MODULE
# ============================================================

section(
    "06. 10 ROLE MODULE / PAGE TEST"
)

for expected_role in sorted(
    EXPECTED_ROLES
):

    module_name = role_modules.get(
        expected_role
    )

    if not module_name:

        add_result(
            "PAGE",
            expected_role,
            "FAIL",
            "No module mapping",
            role=expected_role
        )

        test_result(
            "FAIL",
            expected_role,
            "No ROLE_MODULES mapping"
        )

        continue

    try:

        module = importlib.import_module(
            module_name
        )

        add_result(
            "PAGE",
            expected_role,
            "PASS",
            module_name,
            role=expected_role
        )

        test_result(
            "PASS",
            expected_role,
            module_name
        )

        if hasattr(
            module,
            "open_page"
        ):

            add_result(
                "PAGE",
                f"{expected_role}.open_page",
                "PASS",
                role=expected_role
            )

            test_result(
                "PASS",
                f"{expected_role}.open_page"
            )

        else:

            add_result(
                "PAGE",
                f"{expected_role}.open_page",
                "FAIL",
                "open_page missing",
                role=expected_role
            )

            test_result(
                "FAIL",
                f"{expected_role}.open_page"
            )

    except Exception as exc:

        add_result(
            "PAGE",
            expected_role,
            "FAIL",
            str(exc),
            role=expected_role
        )

        test_result(
            "FAIL",
            expected_role,
            str(exc)
        )


# ============================================================
# 07 - DATABASE / ACCOUNT TEST
# ============================================================

section(
    "07. ACCOUNT / DATABASE TEST"
)

db_candidates = [

    SDA / "02_DATABASE" / "AUTH" / "sda_auth.db",

    SDA / "02_DATABASE" / "auth.db",

    SDA / "database" / "sda_auth.db",

    GUI / "database" / "sda_auth.db",

    GUI / "database" / "auth.db",
]


db_path = None

for candidate in db_candidates:

    if candidate.exists():

        db_path = candidate
        break


if db_path:

    add_result(
        "DATABASE",
        "SQLite database",
        "PASS",
        str(db_path)
    )

    test_result(
        "PASS",
        "SQLite database",
        str(db_path)
    )

else:

    add_result(
        "DATABASE",
        "SQLite database",
        "WARN",
        "Database not found through known paths"
    )

    test_result(
        "WARN",
        "SQLite database",
        "Not found in known paths"
    )


# ============================================================
# 08 - GET ACCOUNTS
# ============================================================

accounts = []

if auth_module and hasattr(
    auth_module,
    "get_accounts"
):

    try:

        accounts = auth_module.get_accounts()

        if isinstance(
            accounts,
            list
        ):

            add_result(
                "ACCOUNT",
                "get_accounts()",
                "PASS",
                f"{len(accounts)} accounts"
            )

            test_result(
                "PASS",
                "get_accounts()",
                f"{len(accounts)} accounts"
            )

        else:

            add_result(
                "ACCOUNT",
                "get_accounts()",
                "FAIL",
                "Return type is not list"
            )

            test_result(
                "FAIL",
                "get_accounts()"
            )

    except Exception as exc:

        add_result(
            "ACCOUNT",
            "get_accounts()",
            "FAIL",
            str(exc)
        )

        test_result(
            "FAIL",
            "get_accounts()",
            str(exc)
        )


# ============================================================
# 09 - ACCOUNT DUPLICATE TEST
# ============================================================

usernames = [
    str(
        account.get("username", "")
    ).lower()
    for account in accounts
]

duplicates = {
    username
    for username in usernames
    if username and usernames.count(username) > 1
}


if not duplicates:

    add_result(
        "ACCOUNT",
        "Duplicate usernames",
        "PASS"
    )

    test_result(
        "PASS",
        "Duplicate usernames"
    )

else:

    add_result(
        "ACCOUNT",
        "Duplicate usernames",
        "FAIL",
        ", ".join(duplicates)
    )

    test_result(
        "FAIL",
        "Duplicate usernames",
        ", ".join(duplicates)
    )


# ============================================================
# 10 - ACCOUNT ROLE COVERAGE
# ============================================================

account_role_map = {}

for account in accounts:

    username = account.get(
        "username",
        ""
    )

    raw_role = account.get(
        "role",
        ""
    )

    normalized = (
        normalize_role(raw_role)
        if auth_module and hasattr(
            auth_module,
            "normalize_role"
        )
        else str(raw_role).lower()
    )

    account_role_map[
        username
    ] = normalized


for expected in sorted(
    EXPECTED_ROLES
):

    matching = [
        username
        for username, role
        in account_role_map.items()
        if role == expected
    ]

    if matching:

        add_result(
            "ACCOUNT",
            f"Role coverage {expected}",
            "PASS",
            ", ".join(matching),
            role=expected
        )

        test_result(
            "PASS",
            f"Role {expected}",
            ", ".join(matching)
        )

    else:

        add_result(
            "ACCOUNT",
            f"Role coverage {expected}",
            "FAIL",
            "No account",
            role=expected
        )

        test_result(
            "FAIL",
            f"Role {expected}",
            "No account"
        )


# ============================================================
# 11 - LOGIN TEST 10 ACCOUNT
# ============================================================

section(
    "11. AUTOMATIC LOGIN TEST - 10 ACCOUNTS"
)

login_success = 0

for account in EXPECTED_ACCOUNTS:

    username = account["username"]
    password = account["password"]
    expected_role = account["role"]

    try:

        result = auth_module.authenticate(
            username,
            password
        )

        if not result.get(
            "success"
        ):

            add_result(
                "LOGIN",
                username,
                "FAIL",
                result.get(
                    "message",
                    "Login failed"
                ),
                username=username,
                role=expected_role
            )

            test_result(
                "FAIL",
                username,
                result.get(
                    "message",
                    "Login failed"
                )
            )

            continue


        login_success += 1

        actual_role = normalize_role(
            result.get("role")
        )


        if actual_role != expected_role:

            add_result(
                "LOGIN",
                username,
                "FAIL",
                (
                    f"Expected={expected_role}, "
                    f"Actual={actual_role}"
                ),
                username=username,
                role=expected_role
            )

            test_result(
                "FAIL",
                username,
                f"Role {actual_role}"
            )

            continue


        add_result(
            "LOGIN",
            username,
            "PASS",
            f"Role={actual_role}",
            username=username,
            role=actual_role
        )

        test_result(
            "PASS",
            username,
            f"Role={actual_role}"
        )

    except Exception as exc:

        add_result(
            "LOGIN",
            username,
            "FAIL",
            str(exc),
            username=username,
            role=expected_role
        )

        test_result(
            "FAIL",
            username,
            str(exc)
        )


# ============================================================
# 12 - WRONG PASSWORD TEST
# ============================================================

section(
    "12. NEGATIVE AUTHENTICATION TEST"
)

negative_tests = [
    (
        "superadmin",
        "WRONG_PASSWORD_123"
    ),

    (
        "not_existing_account",
        "WrongPassword"
    ),

    (
        "",
        ""
    ),
]


for username, password in negative_tests:

    try:

        result = auth_module.authenticate(
            username,
            password
        )

        if not result.get(
            "success"
        ):

            add_result(
                "SECURITY",
                f"Reject {username or 'EMPTY'}",
                "PASS",
                "Correctly rejected"
            )

            test_result(
                "PASS",
                f"Reject {username or 'EMPTY'}"
            )

        else:

            add_result(
                "SECURITY",
                f"Reject {username or 'EMPTY'}",
                "FAIL",
                "Invalid login accepted"
            )

            test_result(
                "FAIL",
                f"Reject {username or 'EMPTY'}",
                "SECURITY ISSUE"
            )

    except Exception as exc:

        add_result(
            "SECURITY",
            f"Reject {username or 'EMPTY'}",
            "FAIL",
            str(exc)
        )

        test_result(
            "FAIL",
            f"Reject {username or 'EMPTY'}",
            str(exc)
        )


# ============================================================
# 13 - ROLE ROUTER VALIDATION
# ============================================================

section(
    "13. ROLE ROUTER VALIDATION"
)

if router_module:

    router_check = getattr(
        router_module,
        "is_valid_role",
        None
    )

    if router_check:

        for role in sorted(
            EXPECTED_ROLES
        ):

            try:

                valid = router_check(
                    role
                )

                if valid:

                    add_result(
                        "ROUTER",
                        f"is_valid_role({role})",
                        "PASS",
                        role=role
                    )

                    test_result(
                        "PASS",
                        f"Router {role}"
                    )

                else:

                    add_result(
                        "ROUTER",
                        f"is_valid_role({role})",
                        "FAIL",
                        role=role
                    )

                    test_result(
                        "FAIL",
                        f"Router {role}"
                    )

            except Exception as exc:

                add_result(
                    "ROUTER",
                    f"is_valid_role({role})",
                    "FAIL",
                    str(exc),
                    role=role
                )

                test_result(
                    "FAIL",
                    f"Router {role}",
                    str(exc)
                )


# ============================================================
# 14 - PERMISSION MODULE
# ============================================================

section(
    "14. ROLE PERMISSION MODULE"
)

permission_module = None

try:

    permission_module = importlib.import_module(
        "login.role_permissions"
    )

    add_result(
        "PERMISSION",
        "Import role_permissions",
        "PASS"
    )

    test_result(
        "PASS",
        "Import role_permissions"
    )

except Exception as exc:

    add_result(
        "PERMISSION",
        "Import role_permissions",
        "WARN",
        str(exc)
    )

    test_result(
        "WARN",
        "Import role_permissions",
        str(exc)
    )


if permission_module:

    permission_symbols = [

        "ROLE_PERMISSIONS",

        "PERMISSIONS",

        "ROLE_PERMISSION",

        "ROLE_ACCESS",
    ]

    found_permission = False

    for symbol in permission_symbols:

        if hasattr(
            permission_module,
            symbol
        ):

            found_permission = True

            value = getattr(
                permission_module,
                symbol
            )

            add_result(
                "PERMISSION",
                symbol,
                "PASS",
                f"type={type(value).__name__}"
            )

            test_result(
                "PASS",
                f"Permission map: {symbol}"
            )

            break

    if not found_permission:

        add_result(
            "PERMISSION",
            "Permission map",
            "WARN",
            "No recognized permission map"
        )

        test_result(
            "WARN",
            "Permission map",
            "Not detected"


# ============================================================
# 15 - DASHBOARD DIRECTORY
# ============================================================

section(
    "15. DASHBOARD DIRECTORY TEST"
)

dashboard_root = GUI / "dashboards"

for role in sorted(
    EXPECTED_ROLES
):

    folder = (
        dashboard_root
        / role
    )

    page = (
        folder
        / "page.py"
    )

    if folder.exists() and page.exists():

        add_result(
            "DASHBOARD",
            role,
            "PASS",
            str(page),
            role=role
        )

        test_result(
            "PASS",
            role,
            "page.py"
        )

    else:

        add_result(
            "DASHBOARD",
            role,
            "FAIL",
            f"Missing {page}",
            role=role
        )

        test_result(
            "FAIL",
            role,
            f"Missing {page}"
        )


# ============================================================
# 16 - PYTHON COMPILE TEST
# ============================================================

section(
    "16. PYTHON COMPILE TEST"
)

compile_files = [

    GUI / "login" / "auth_handler.py",

    GUI / "login" / "login_window.py",

    GUI / "login" / "session_manager.py",

    GUI / "login" / "role_permissions.py",

    GUI / "services" / "role_router.py",
]


for role in EXPECTED_ROLES:

    compile_files.append(
        dashboard_root
        / role
        / "page.py"
    )


import py_compile


for file in compile_files:

    if not file.exists():

        add_result(
            "COMPILE",
            file.name,
            "FAIL",
            "File missing"
        )

        test_result(
            "FAIL",
            file.name,
            "Missing"
        )

        continue

    try:

        py_compile.compile(
            str(file),
            doraise=True
        )

        add_result(
            "COMPILE",
            file.name,
            "PASS"
        )

        test_result(
            "PASS",
            file.name
        )

    except Exception as exc:

        add_result(
            "COMPILE",
            file.name,
            "FAIL",
            str(exc)
        )

        test_result(
            "FAIL",
            file.name,
            str(exc)
        )


# ============================================================
# 17 - DATABASE TABLE INSPECTION
# ============================================================

section(
    "17. DATABASE TABLE INSPECTION"
)

if db_path:

    try:

        with sqlite3.connect(
            db_path
        ) as conn:

            tables = [
                row[0]
                for row in conn.execute(
                    """
                    SELECT name
                    FROM sqlite_master
                    WHERE type='table'
                    ORDER BY name
                    """
                ).fetchall()
            ]

        print(
            "TABLES:",
            ", ".join(tables)
        )

        if "users" in tables:

            add_result(
                "DATABASE",
                "users table",
                "PASS"
            )

            test_result(
                "PASS",
                "users table"
            )

        else:

            add_result(
                "DATABASE",
                "users table",
                "WARN",
                "users table not found"
            )

            test_result(
                "WARN",
                "users table"
            )

    except Exception as exc:

        add_result(
            "DATABASE",
            "SQLite inspection",
            "FAIL",
            str(exc)
        )

        test_result(
            "FAIL",
            "SQLite inspection",
            str(exc)
        )


# ============================================================
# 18 - FINAL SUMMARY
# ============================================================

section(
    "18. FINAL TEST SUMMARY"
)

total_tests = len(
    results
)

pass_count = passed()
fail_count = failed()
warn_count = warning()


print(
    f"TOTAL TESTS : {total_tests}"
)

print(
    f"PASS        : {pass_count}"
)

print(
    f"FAIL        : {fail_count}"
)

print(
    f"WARN        : {warn_count}"
)

print()

print(
    f"LOGIN       : {login_success}/10"
)

print(
    f"ROLES       : {len(EXPECTED_ROLES)}"
)


# ============================================================
# EXPORT CSV
# ============================================================

csv_file = (
    TEST_REPORT_DIR
    / f"sda_auto_test_{TIMESTAMP}.csv"
)

with csv_file.open(
    "w",
    newline="",
    encoding="utf-8-sig"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=[
            "category",
            "test",
            "status",
            "username",
            "role",
            "detail",
        ]
    )

    writer.writeheader()

    writer.writerows(
        results
    )


# ============================================================
# EXPORT JSON
# ============================================================

json_file = (
    TEST_REPORT_DIR
    / f"sda_auto_test_{TIMESTAMP}.json"
)

report = {

    "system": "SDA",

    "test_version": "V2",

    "timestamp":
        datetime.now().isoformat(),

    "summary": {

        "total":
            total_tests,

        "pass":
            pass_count,

        "fail":
            fail_count,

        "warning":
            warn_count,

        "login_success":
            login_success,

        "login_total":
            10,

    },

    "roles":
        sorted(
            EXPECTED_ROLES
        ),

    "results":
        results,
}


json_file.write_text(
    json.dumps(
        report,
        indent=2,
        ensure_ascii=False
    ),
    encoding="utf-8"
)


# ============================================================
# FINAL STATUS
# ============================================================

print()
print(
    "CSV    :",
    csv_file
)

print(
    "JSON   :",
    json_file
)

print()

if fail_count == 0:

    print("=" * 100)
    print(
        "                    [PASS] SDA AUTO TEST V2"
    )
    print("=" * 100)

    sys.exit(0)

else:

    print("=" * 100)
    print(
        f"                    [FAIL] {fail_count} TEST(S)"
    )
    print("=" * 100)

    sys.exit(1)

