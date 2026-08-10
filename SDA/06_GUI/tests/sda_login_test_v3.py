"""
SDA LOGIN TEST V3
=================

Kiểm thử hệ thống đăng nhập SDA theo 10 Role.

Luồng:

    Account
       |
       v
    AuthHandler
       |
       v
    authenticate()
       |
       v
    Role
       |
       +----> RolePermissions
       |
       +----> Dashboard
       |
       +----> SessionManager

Kiểm tra:

1. Cấu trúc file
2. Import login modules
3. AuthHandler
4. Authentication API
5. RolePermissions
6. Đủ 10 role
7. Role level
8. Permission
9. Dashboard mapping
10. SessionManager
11. Account discovery
12. Login 10 role
13. Sai password
14. Account không tồn tại
15. Role mismatch
16. Dashboard mapping
17. Python compile
18. Xuất CSV
19. Xuất JSON

Chạy:

    python sda_login_test_v3.py

Hoặc:

    python F:\\SOCV3\\SDA\\06_GUI\\tests\\sda_login_test_v3.py
"""

from __future__ import annotations

import csv
import hashlib
import importlib
import json
import os
import py_compile
import sqlite3
import sys
import traceback

from datetime import datetime
from pathlib import Path
from typing import Any


# ============================================================================
# PATH CONFIGURATION
# ============================================================================

TEST_FILE = Path(__file__).resolve()

GUI_ROOT = TEST_FILE.parents[1]

SDA_ROOT = GUI_ROOT.parent

TEST_ROOT = GUI_ROOT / "tests"

REPORT_ROOT = GUI_ROOT / "reports"

REPORT_ROOT.mkdir(
    parents=True,
    exist_ok=True,
)


# ============================================================================
# PYTHON PATH
# ============================================================================

for path in (
    GUI_ROOT,
    SDA_ROOT,
):

    path_string = str(path)

    if path_string not in sys.path:

        sys.path.insert(
            0,
            path_string,
        )


# ============================================================================
# TEST METADATA
# ============================================================================

TIMESTAMP = datetime.now().strftime(
    "%Y%m%d_%H%M%S"
)

START_TIME = datetime.now()


TEST_NAME = "SDA LOGIN TEST V3"


# ============================================================================
# EXPECTED ROLES
# ============================================================================

EXPECTED_ROLES = [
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


EXPECTED_LEVELS = {
    "super_admin": 10,
    "system_admin": 9,
    "security_admin": 8,
    "dba": 7,
    "operations_manager": 6,
    "team_leader": 5,
    "analyst": 4,
    "operator": 3,
    "user": 2,
    "guest": 1,
}


# ============================================================================
# POSSIBLE ROLE ALIASES
# ============================================================================

ROLE_ALIASES = {

    "SUPER_ADMIN":
        "super_admin",

    "SUPERADMIN":
        "super_admin",

    "SYS_ADMIN":
        "system_admin",

    "SYSTEM_ADMIN":
        "system_admin",

    "SEC_ADMIN":
        "security_admin",

    "SECURITY_ADMIN":
        "security_admin",

    "DBA":
        "dba",

    "OPS_MANAGER":
        "operations_manager",

    "OPERATIONS_MANAGER":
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


# ============================================================================
# TEST RESULT
# ============================================================================

results: list[dict[str, Any]] = []


def add_result(
    category: str,
    test: str,
    status: str,
    detail: str = "",
    username: str = "",
    expected: str = "",
    actual: str = "",
    role: str = "",
) -> None:

    results.append(
        {
            "category": category,
            "test": test,
            "status": status,
            "username": username,
            "role": role,
            "expected": expected,
            "actual": actual,
            "detail": detail,
        }
    )


# ============================================================================
# COUNTERS
# ============================================================================

def count_status(status: str) -> int:

    return sum(
        1
        for item in results
        if item["status"] == status
    )


def pass_count() -> int:
    return count_status("PASS")


def fail_count() -> int:
    return count_status("FAIL")


def warn_count() -> int:
    return count_status("WARN")


# ============================================================================
# CONSOLE
# ============================================================================

def print_header(title: str) -> None:

    print()
    print("=" * 90)
    print(title)
    print("=" * 90)


def print_result(
    status: str,
    label: str,
    detail: str = "",
) -> None:

    status_text = f"[{status}]"

    print(
        f"{status_text:<8}"
        f"{label:<50}"
        f"{detail}"
    )


# ============================================================================
# ROLE NORMALIZATION
# ============================================================================

def normalize_role_local(role: Any) -> str:

    if role is None:

        return ""

    value = str(role).strip()

    if not value:

        return ""

    if value in EXPECTED_ROLES:

        return value

    upper = value.upper()

    if upper in ROLE_ALIASES:

        return ROLE_ALIASES[upper]

    return value.lower()


# ============================================================================
# SAFE IMPORT
# ============================================================================

def safe_import(
    module_name: str,
):
    """
    Import module và trả về module hoặc None.
    """

    try:

        module = importlib.import_module(
            module_name
        )

        return module

    except Exception as exc:

        print_result(
            "FAIL",
            f"Import {module_name}",
            str(exc),
        )

        add_result(
            "IMPORT",
            module_name,
            "FAIL",
            str(exc),
        )

        return None


# ============================================================================
# MODULE IMPORT
# ============================================================================

print_header(
    "SDA LOGIN TEST V3"
)

print(
    f"TEST FILE : {TEST_FILE}"
)

print(
    f"GUI ROOT  : {GUI_ROOT}"
)

print(
    f"SDA ROOT  : {SDA_ROOT}"
)

print(
    f"START     : {START_TIME:%Y-%m-%d %H:%M:%S}"
)


# ============================================================================
# 01 - STRUCTURE
# ============================================================================

print_header(
    "01. LOGIN STRUCTURE"
)


REQUIRED_FILES = [

    GUI_ROOT / "login" / "__init__.py",

    GUI_ROOT / "login" / "auth_handler.py",

    GUI_ROOT / "login" / "login_window.py",

    GUI_ROOT / "login" / "role_permissions.py",

    GUI_ROOT / "login" / "session_manager.py",
]


for file_path in REQUIRED_FILES:

    if file_path.exists():

        add_result(
            "STRUCTURE",
            file_path.name,
            "PASS",
            str(file_path),
        )

        print_result(
            "PASS",
            file_path.name,
        )

    else:

        add_result(
            "STRUCTURE",
            file_path.name,
            "FAIL",
            f"Missing: {file_path}",
        )

        print_result(
            "FAIL",
            file_path.name,
            "FILE NOT FOUND",
        )


# ============================================================================
# 02 - IMPORT LOGIN MODULES
# ============================================================================

print_header(
    "02. LOGIN MODULE IMPORT"
)


auth_module = safe_import(
    "login.auth_handler"
)

login_window_module = safe_import(
    "login.login_window"
)

role_permissions_module = safe_import(
    "login.role_permissions"
)

session_module = safe_import(
    "login.session_manager"
)


# ============================================================================
# 03 - AUTH HANDLER
# ============================================================================

print_header(
    "03. AUTH HANDLER"
)


AuthHandler = None
auth = None


if auth_module:

    AuthHandler = getattr(
        auth_module,
        "AuthHandler",
        None,
    )

    if AuthHandler:

        add_result(
            "AUTH",
            "AuthHandler class",
            "PASS",
        )

        print_result(
            "PASS",
            "AuthHandler class",
        )

        try:

            auth = AuthHandler()

            add_result(
                "AUTH",
                "AuthHandler instance",
                "PASS",
            )

            print_result(
                "PASS",
                "AuthHandler instance",
            )

        except Exception as exc:

            add_result(
                "AUTH",
                "AuthHandler instance",
                "FAIL",
                str(exc),
            )

            print_result(
                "FAIL",
                "AuthHandler instance",
                str(exc),
            )

    else:

        add_result(
            "AUTH",
            "AuthHandler class",
            "FAIL",
            "Class not found",
        )

        print_result(
            "FAIL",
            "AuthHandler class",
        )


# ============================================================================
# 04 - AUTHENTICATION API
# ============================================================================

print_header(
    "04. AUTHENTICATION API"
)


AUTH_METHODS = [

    "authenticate",

    "get_accounts",

    "check_role",

    "normalize_role",
]


if auth:

    for method_name in AUTH_METHODS:

        method = getattr(
            auth,
            method_name,
            None,
        )

        if callable(method):

            add_result(
                "AUTH API",
                method_name,
                "PASS",
            )

            print_result(
                "PASS",
                method_name,
            )

        else:

            add_result(
                "AUTH API",
                method_name,
                "WARN",
                "Method not available",
            )

            print_result(
                "WARN",
                method_name,
                "NOT AVAILABLE",
            )


# ============================================================================
# 05 - ROLE PERMISSIONS
# ============================================================================

print_header(
    "05. ROLE PERMISSIONS"
)


RolePermissions = None


if role_permissions_module:

    RolePermissions = getattr(
        role_permissions_module,
        "RolePermissions",
        None,
    )


if RolePermissions:

    add_result(
        "ROLE",
        "RolePermissions class",
        "PASS",
    )

    print_result(
        "PASS",
        "RolePermissions class",
    )

else:

    add_result(
        "ROLE",
        "RolePermissions class",
        "FAIL",
        "Class not found",
    )

    print_result(
        "FAIL",
        "RolePermissions class",
    )


# ============================================================================
# 06 - ROLE COUNT
# ============================================================================

print_header(
    "06. ROLE COVERAGE"
)


role_map: dict[str, Any] = {}


if RolePermissions:

    role_map = getattr(
        RolePermissions,
        "ROLES",
        {},
    )


actual_roles = set(
    role_map.keys()
)


expected_roles = set(
    EXPECTED_ROLES
)


missing_roles = (
    expected_roles
    - actual_roles
)


extra_roles = (
    actual_roles
    - expected_roles
)


if not missing_roles:

    add_result(
        "ROLE",
        "10 expected roles",
        "PASS",
        f"Found {len(actual_roles)}",
    )

    print_result(
        "PASS",
        "10 expected roles",
        f"Found {len(actual_roles)}",
    )

else:

    add_result(
        "ROLE",
        "10 expected roles",
        "FAIL",
        f"Missing: {sorted(missing_roles)}",
    )

    print_result(
        "FAIL",
        "10 expected roles",
        f"Missing: {sorted(missing_roles)}",
    )


if extra_roles:

    add_result(
        "ROLE",
        "Unexpected roles",
        "WARN",
        f"Extra: {sorted(extra_roles)}",
    )

    print_result(
        "WARN",
        "Unexpected roles",
        f"{sorted(extra_roles)}",
    )


# ============================================================================
# 07 - ROLE DETAIL
# ============================================================================

print_header(
    "07. ROLE DETAIL"
)


for role in EXPECTED_ROLES:

    config = role_map.get(
        role
    )

    if not isinstance(
        config,
        dict
    ):

        add_result(
            "ROLE",
            role,
            "FAIL",
            "Role configuration missing",
            role=role,
        )

        print_result(
            "FAIL",
            role,
            "Configuration missing",
        )

        continue


    expected_level = EXPECTED_LEVELS[
        role
    ]

    actual_level = config.get(
        "level"
    )


    if actual_level == expected_level:

        add_result(
            "ROLE",
            f"{role} level",
            "PASS",
            f"Level={actual_level}",
            role=role,
            expected=str(expected_level),
            actual=str(actual_level),
        )

        print_result(
            "PASS",
            f"{role:<25} level",
            str(actual_level),
        )

    else:

        add_result(
            "ROLE",
            f"{role} level",
            "FAIL",
            (
                f"Expected={expected_level}, "
                f"Actual={actual_level}"
            ),
            role=role,
            expected=str(expected_level),
            actual=str(actual_level),
        )

        print_result(
            "FAIL",
            f"{role:<25} level",
            (
                f"Expected={expected_level}, "
                f"Actual={actual_level}"
            ),
        )


    permissions = config.get(
        "permissions"
    )


    if isinstance(
        permissions,
        list
    ) and permissions:

        add_result(
            "PERMISSION",
            f"{role} permissions",
            "PASS",
            f"{len(permissions)} permissions",
            role=role,
        )

        print_result(
            "PASS",
            f"{role:<25} permissions",
            str(len(permissions)),
        )

    else:

        add_result(
            "PERMISSION",
            f"{role} permissions",
            "FAIL",
            "No permissions",
            role=role,
        )

        print_result(
            "FAIL",
            f"{role:<25} permissions",
        )


    dashboard = config.get(
        "dashboard"
    )


    if dashboard:

        add_result(
            "DASHBOARD",
            f"{role} dashboard",
            "PASS",
            dashboard,
            role=role,
        )

        print_result(
            "PASS",
            f"{role:<25} dashboard",
            dashboard,
        )

    else:

        add_result(
            "DASHBOARD",
            f"{role} dashboard",
            "FAIL",
            "Dashboard missing",
            role=role,
        )

        print_result(
            "FAIL",
            f"{role:<25} dashboard",
        )


# ============================================================================
# 08 - ROLE PERMISSION METHODS
# ============================================================================

print_header(
    "08. ROLE PERMISSION API"
)


if RolePermissions:

    permission_methods = [

        "get_permissions",

        "has_permission",

        "get_level",

        "get_color",

        "get_dashboard",

        "get_all_roles",
    ]

    for method_name in permission_methods:

        method = getattr(
            RolePermissions,
            method_name,
            None,
        )

        if callable(method):

            add_result(
                "PERMISSION API",
                method_name,
                "PASS",
            )

            print_result(
                "PASS",
                method_name,
            )

        else:

            add_result(
                "PERMISSION API",
                method_name,
                "FAIL",
                "Missing",
            )

            print_result(
                "FAIL",
                method_name,
            )


# ============================================================================
# 09 - PERMISSION FUNCTION TEST
# ============================================================================

print_header(
    "09. PERMISSION FUNCTION TEST"
)


if RolePermissions:

    for role in EXPECTED_ROLES:

        try:

            permissions = (
                RolePermissions.get_permissions(
                    role
                )
            )

            if not isinstance(
                permissions,
                list
            ):

                raise TypeError(
                    "permissions must be list"
                )


            for permission in permissions:

                result = (
                    RolePermissions.has_permission(
                        role,
                        permission,
                    )
                )

                if not result:

                    raise AssertionError(
                        f"Permission rejected: "
                        f"{permission}"
                    )


            add_result(
                "PERMISSION",
                f"{role} permission validation",
                "PASS",
                f"{len(permissions)} permissions",
                role=role,
            )

            print_result(
                "PASS",
                role,
                f"{len(permissions)} permissions",
            )

        except Exception as exc:

            add_result(
                "PERMISSION",
                f"{role} permission validation",
                "FAIL",
                str(exc),
                role=role,
            )

            print_result(
                "FAIL",
                role,
                str(exc),
            )


# ============================================================================
# 10 - SESSION MANAGER
# ============================================================================

print_header(
    "10. SESSION MANAGER"
)


SessionManager = None
session_manager = None


if session_module:

    SessionManager = getattr(
        session_module,
        "SessionManager",
        None,
    )


if SessionManager:

    add_result(
        "SESSION",
        "SessionManager class",
        "PASS",
    )

    print_result(
        "PASS",
        "SessionManager class",
    )

    try:

        session_manager = SessionManager()

        add_result(
            "SESSION",
            "SessionManager instance",
            "PASS",
        )

        print_result(
            "PASS",
            "SessionManager instance",
        )

    except Exception as exc:

        add_result(
            "SESSION",
            "SessionManager instance",
            "FAIL",
            str(exc),
        )

        print_result(
            "FAIL",
            "SessionManager instance",
            str(exc),
        )

else:

    add_result(
        "SESSION",
        "SessionManager class",
        "FAIL",
        "Class not found",
    )

    print_result(
        "FAIL",
        "SessionManager class",
    )


# ============================================================================
# 11 - SESSION API
# ============================================================================

print_header(
    "11. SESSION API"
)


if session_manager:

    session_methods = [

        "create_session",

        "get_session",

        "clear_session",

        "logout",

        "is_authenticated",

        "get_current_user",
    ]

    for method_name in session_methods:

        method = getattr(
            session_manager,
            method_name,
            None,
        )

        if callable(method):

            add_result(
                "SESSION API",
                method_name,
                "PASS",
            )

            print_result(
                "PASS",
                method_name,
            )

        else:

            add_result(
                "SESSION API",
                method_name,
                "WARN",
                "Method not available",
            )

            print_result(
                "WARN",
                method_name,
                "NOT AVAILABLE",
            )


# ============================================================================
# 12 - ACCOUNT DISCOVERY
# ============================================================================

print_header(
    "12. ACCOUNT DISCOVERY"
)


accounts: list[dict[str, Any]] = []


if auth:

    get_accounts = getattr(
        auth,
        "get_accounts",
        None,
    )

    if callable(get_accounts):

        try:

            discovered = get_accounts()

            if isinstance(
                discovered,
                list
            ):

                accounts = discovered

            elif isinstance(
                discovered,
                dict
            ):

                accounts = list(
                    discovered.values()
                )

            else:

                accounts = []

            add_result(
                "ACCOUNT",
                "Account discovery",
                "PASS",
                f"{len(accounts)} accounts",
            )

            print_result(
                "PASS",
                "Account discovery",
                f"{len(accounts)} accounts",
            )

        except Exception as exc:

            add_result(
                "ACCOUNT",
                "Account discovery",
                "WARN",
                str(exc),
            )

            print_result(
                "WARN",
                "Account discovery",
                str(exc),
            )

    else:

        add_result(
            "ACCOUNT",
            "Account discovery",
            "WARN",
            "get_accounts unavailable",
        )

        print_result(
            "WARN",
            "Account discovery",
            "get_accounts unavailable",
        )


# ============================================================================
# 13 - ACCOUNT ROLE TABLE
# ============================================================================

print_header(
    "13. ACCOUNT ROLE TABLE"
)


account_table = []


for account in accounts:

    if not isinstance(
        account,
        dict
    ):

        continue

    username = str(
        account.get(
            "username",
            account.get(
                "user",
                ""
            ),
        )
    )

    raw_role = account.get(
        "role",
        ""
    )

    role = normalize_role_local(
        raw_role
    )

    full_name = str(
        account.get(
            "full_name",
            account.get(
                "name",
                "",
            ),
        )
    )

    active = account.get(
        "active",
        account.get(
            "is_active",
            True,
        ),
    )

    account_table.append(
        {
            "username": username,
            "full_name": full_name,
            "role": role,
            "active": bool(active),
        }
    )


if account_table:

    print()

    print(
        f"{'USERNAME':<20}"
        f"{'ROLE':<25}"
        f"{'ACTIVE':<10}"
        f"{'FULL NAME'}"
    )

    print(
        "-" * 80
    )

    for item in account_table:

        print(
            f"{item['username']:<20}"
            f"{item['role']:<25}"
            f"{str(item['active']):<10}"
            f"{item['full_name']}"
        )

else:

    print(
        "No accounts returned by AuthHandler."
    )


# ============================================================================
# 14 - ROLE ACCOUNT COVERAGE
# ============================================================================

print_header(
    "14. ACCOUNT / ROLE COVERAGE"
)


for role in EXPECTED_ROLES:

    matching = [

        account
        for account
        in account_table

        if account["role"] == role
    ]


    if matching:

        usernames = ", ".join(
            account["username"]
            for account in matching
        )

        add_result(
            "ACCOUNT",
            f"Account for {role}",
            "PASS",
            usernames,
            role=role,
        )

        print_result(
            "PASS",
            f"{role:<25}",
            usernames,
        )

    else:

        add_result(
            "ACCOUNT",
            f"Account for {role}",
            "WARN",
            "No account found",
            role=role,
        )

        print_result(
            "WARN",
            f"{role:<25}",
            "No account found",
        )


# ============================================================================
# 15 - LOGIN TEST
# ============================================================================

print_header(
    "15. LOGIN TEST"
)


login_results = []


def extract_login_result(
    value: Any,
) -> tuple[bool, dict[str, Any]]:

    """
    Chuẩn hóa nhiều kiểu return phổ biến của authenticate():

        dict
        bool
        None
        object
    """

    if isinstance(
        value,
        dict
    ):

        success = value.get(
            "success"
        )

        if success is None:

            success = True

        return bool(
            success
        ), value


    if value is True:

        return True, {
            "success": True
        }


    if not value:

        return False, {
            "success": False
        }


    data = {}

    for field in (
        "username",
        "full_name",
        "role",
        "active",
        "is_active",
    ):

        if hasattr(
            value,
            field,
        ):

            data[field] = getattr(
                value,
                field,
            )


    data["success"] = True

    return True, data


if auth:

    authenticate = getattr(
        auth,
        "authenticate",
        None,
    )

else:

    authenticate = None


for account in account_table:

    username = account["username"]

    expected_role = account["role"]

    if not username:

        continue


    # --------------------------------------------------------
    # Password discovery
    # --------------------------------------------------------

    password_candidates = [

        account.get("password")
        for account in accounts
        if isinstance(account, dict)
        and str(
            account.get(
                "username",
                ""
            )
        ) == username
    ]


    password = ""

    if password_candidates:

        password = password_candidates[0] or ""


    # Nếu account không chứa password,
    # không đoán password.
    if not password:

        add_result(
            "LOGIN",
            username,
            "WARN",
            (
                "Password not exposed by account "
                "record; login not executed."
            ),
            username=username,
            role=expected_role,
            expected=expected_role,
        )

        print_result(
            "WARN",
            username,
            "Password unavailable",
        )

        continue


    if not callable(authenticate):

        add_result(
            "LOGIN",
            username,
            "FAIL",
            "authenticate() unavailable",
            username=username,
            role=expected_role,
        )

        print_result(
            "FAIL",
            username,
            "authenticate() unavailable",
        )

        continue


    try:

        raw_result = authenticate(
            username,
            password,
        )

        success, user_data = (
            extract_login_result(
                raw_result
            )
        )


        actual_role = normalize_role_local(
            user_data.get(
                "role",
                "",
            )
        )


        if not success:

            add_result(
                "LOGIN",
                username,
                "FAIL",
                "Authentication rejected",
                username=username,
                role=expected_role,
                expected=expected_role,
                actual=actual_role,
            )

            print_result(
                "FAIL",
                username,
                "Authentication rejected",
            )

            login_results.append(
                {
                    "username": username,
                    "expected": expected_role,
                    "actual": actual_role,
                    "status": "FAIL",
                }
            )

            continue


        if actual_role != expected_role:

            add_result(
                "LOGIN",
                username,
                "FAIL",
                (
                    f"Role mismatch: "
                    f"expected={expected_role}, "
                    f"actual={actual_role}"
                ),
                username=username,
                role=expected_role,
                expected=expected_role,
                actual=actual_role,
            )

            print_result(
                "FAIL",
                username,
                (
                    f"ROLE expected={expected_role} "
                    f"actual={actual_role}"
                ),
            )

            login_results.append(
                {
                    "username": username,
                    "expected": expected_role,
                    "actual": actual_role,
                    "status": "FAIL",
                }
            )

            continue


        add_result(
            "LOGIN",
            username,
            "PASS",
            f"Role={actual_role}",
            username=username,
            role=actual_role,
            expected=expected_role,
            actual=actual_role,
        )

        print_result(
            "PASS",
            username,
            f"ROLE={actual_role}",
        )

        login_results.append(
            {
                "username": username,
                "expected": expected_role,
                "actual": actual_role,
                "status": "PASS",
            }
        )


    except Exception as exc:

        add_result(
            "LOGIN",
            username,
            "FAIL",
            str(exc),
            username=username,
            role=expected_role,
        )

        print_result(
            "FAIL",
            username,
            str(exc),
        )

        login_results.append(
            {
                "username": username,
                "expected": expected_role,
                "actual": "",
                "status": "FAIL",
            }
        )


# ============================================================================
# 16 - NEGATIVE LOGIN
# ============================================================================

print_header(
    "16. NEGATIVE LOGIN TEST"
)


NEGATIVE_CASES = [

    (
        "non_existing_user",
        "WrongPassword123!",
    ),

    (
        "",
        "",
    ),

    (
        "superadmin",
        "WRONG_PASSWORD",
    ),
]


if callable(authenticate):

    for username, password in NEGATIVE_CASES:

        try:

            raw_result = authenticate(
                username,
                password,
            )

            success, _ = (
                extract_login_result(
                    raw_result
                )
            )


            if success:

                add_result(
                    "SECURITY",
                    f"Reject {username or 'EMPTY'}",
                    "FAIL",
                    "Invalid credentials accepted",
                    username=username,
                )

                print_result(
                    "FAIL",
                    f"Reject {username or 'EMPTY'}",
                    "INVALID LOGIN ACCEPTED",
                )

            else:

                add_result(
                    "SECURITY",
                    f"Reject {username or 'EMPTY'}",
                    "PASS",
                    "Correctly rejected",
                    username=username,
                )

                print_result(
                    "PASS",
                    f"Reject {username or 'EMPTY'}",
                )

        except Exception as exc:

            add_result(
                "SECURITY",
                f"Reject {username or 'EMPTY'}",
                "FAIL",
                str(exc),
                username=username,
            )

            print_result(
                "FAIL",
                f"Reject {username or 'EMPTY'}",
                str(exc),
            )


# ============================================================================
# 17 - DASHBOARD DIRECTORY
# ============================================================================

print_header(
    "17. DASHBOARD DIRECTORY"
)


DASHBOARD_ROOT = GUI_ROOT / "dashboards"


for role in EXPECTED_ROLES:

    possible_paths = [

        DASHBOARD_ROOT / role,

        DASHBOARD_ROOT / f"{role}_dashboard",

        DASHBOARD_ROOT / role / "page.py",

        DASHBOARD_ROOT / role / "main.py",
    ]


    found = None


    for candidate in possible_paths:

        if candidate.exists():

            found = candidate

            break


    if found:

        add_result(
            "DASHBOARD",
            role,
            "PASS",
            str(found),
            role=role,
        )

        print_result(
            "PASS",
            role,
            str(found),
        )

    else:

        add_result(
            "DASHBOARD",
            role,
            "WARN",
            "Dedicated dashboard path not detected",
            role=role,
        )

        print_result(
            "WARN",
            role,
            "Dashboard directory not detected",
        )


# ============================================================================
# 18 - LOGIN WINDOW CALLBACK
# ============================================================================

print_header(
    "18. LOGIN WINDOW"
)


if login_window_module:

    LoginWindow = getattr(
        login_window_module,
        "LoginWindow",
        None,
    )

    if LoginWindow:

        required_methods = [

            "__init__",

            "setup_ui",

            "login",

            "clear_fields",

            "destroy",
        ]

        for method_name in required_methods:

            method = getattr(
                LoginWindow,
                method_name,
                None,
            )

            if callable(method):

                add_result(
                    "LOGIN WINDOW",
                    method_name,
                    "PASS",
                )

                print_result(
                    "PASS",
                    method_name,
                )

            else:

                add_result(
                    "LOGIN WINDOW",
                    method_name,
                    "FAIL",
                    "Missing",
                )

                print_result(
                    "FAIL",
                    method_name,
                )

    else:

        add_result(
            "LOGIN WINDOW",
            "LoginWindow",
            "FAIL",
            "Class not found",
        )

        print_result(
            "FAIL",
            "LoginWindow",
        )


# ============================================================================
# 19 - SQLITE DATABASE DISCOVERY
# ============================================================================

print_header(
    "19. DATABASE DISCOVERY"
)


DATABASE_CANDIDATES = [

    SDA_ROOT / "database.db",

    SDA_ROOT / "sda.db",

    SDA_ROOT / "auth.db",

    SDA_ROOT / "data.db",

    SDA_ROOT / "02_DATABASE" / "database.db",

    SDA_ROOT / "02_DATABASE" / "sda.db",

    SDA_ROOT / "02_DATABASE" / "auth.db",

    SDA_ROOT / "03_DATABASE" / "database.db",

    GUI_ROOT / "database" / "database.db",

    GUI_ROOT / "database" / "sda.db",

    GUI_ROOT / "database" / "auth.db",

]


database_path = None


for candidate in DATABASE_CANDIDATES:

    if candidate.exists():

        database_path = candidate

        break


if database_path:

    add_result(
        "DATABASE",
        "SQLite database",
        "PASS",
        str(database_path),
    )

    print_result(
        "PASS",
        "SQLite database",
        str(database_path),
    )


    try:

        with sqlite3.connect(
            database_path
        ) as connection:

            tables = [
                row[0]
                for row
                in connection.execute(
                    """
                    SELECT name
                    FROM sqlite_master
                    WHERE type = 'table'
                    ORDER BY name
                    """
                )
            ]


        print(
            "Tables:",
            ", ".join(tables)
        )


        if "users" in tables:

            add_result(
                "DATABASE",
                "users table",
                "PASS",
            )

            print_result(
                "PASS",
                "users table",
            )

        else:

            add_result(
                "DATABASE",
                "users table",
                "WARN",
                "users table not found",
            )

            print_result(
                "WARN",
                "users table",
            )


    except Exception as exc:

        add_result(
            "DATABASE",
            "SQLite inspection",
            "FAIL",
            str(exc),
        )

        print_result(
            "FAIL",
            "SQLite inspection",
            str(exc),
        )

else:

    add_result(
        "DATABASE",
        "SQLite database",
        "WARN",
        "Known database paths not found",
    )

    print_result(
        "WARN",
        "SQLite database",
        "Not found",
    )


# ============================================================================
# 20 - PYTHON COMPILE
# ============================================================================

print_header(
    "20. PYTHON COMPILE TEST"
)


COMPILE_FILES = [

    GUI_ROOT / "login" / "auth_handler.py",

    GUI_ROOT / "login" / "login_window.py",

    GUI_ROOT / "login" / "role_permissions.py",

    GUI_ROOT / "login" / "session_manager.py",
]


for file_path in COMPILE_FILES:

    if not file_path.exists():

        continue


    try:

        py_compile.compile(
            str(file_path),
            doraise=True,
        )

        add_result(
            "COMPILE",
            file_path.name,
            "PASS",
        )

        print_result(
            "PASS",
            file_path.name,
        )

    except Exception as exc:

        add_result(
            "COMPILE",
            file_path.name,
            "FAIL",
            str(exc),
        )

        print_result(
            "FAIL",
            file_path.name,
            str(exc),
        )


# ============================================================================
# 21 - ROLE SUMMARY
# ============================================================================

print_header(
    "21. ROLE SUMMARY"
)


print()

print(
    f"{'ROLE':<25}"
    f"{'LEVEL':<10}"
    f"{'PERMISSIONS':<15}"
    f"{'DASHBOARD':<25}"
)

print(
    "-" * 75
)


for role in EXPECTED_ROLES:

    config = role_map.get(
        role,
        {},
    )

    level = config.get(
        "level",
        0,
    )

    permissions = config.get(
        "permissions",
        [],
    )

    dashboard = config.get(
        "dashboard",
        "",
    )

    print(
        f"{role:<25}"
        f"{str(level):<10}"
        f"{str(len(permissions)):<15}"
        f"{dashboard:<25}"
    )


# ============================================================================
# 22 - LOGIN SUMMARY
# ============================================================================

print_header(
    "22. LOGIN SUMMARY"
)


login_pass = sum(
    1
    for item in login_results
    if item["status"] == "PASS"
)


login_fail = sum(
    1
    for item in login_results
    if item["status"] == "FAIL"
)


print(
    f"LOGIN TESTED : {len(login_results)}"
)

print(
    f"LOGIN PASS   : {login_pass}"
)

print(
    f"LOGIN FAIL   : {login_fail}"
)

print(
    f"ROLE TOTAL   : {len(EXPECTED_ROLES)}"
)


# ============================================================================
# 23 - EXPORT CSV
# ============================================================================

csv_file = (
    REPORT_ROOT
    / f"sda_login_test_v3_{TIMESTAMP}.csv"
)


with csv_file.open(
    "w",
    newline="",
    encoding="utf-8-sig",
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=[
            "category",
            "test",
            "status",
            "username",
            "role",
            "expected",
            "actual",
            "detail",
        ],
    )

    writer.writeheader()

    writer.writerows(
        results
    )


# ============================================================================
# 24 - EXPORT JSON
# ============================================================================

json_file = (
    REPORT_ROOT
    / f"sda_login_test_v3_{TIMESTAMP}.json"
)


report = {

    "test": TEST_NAME,

    "version": "3.0",

    "timestamp":
        datetime.now().isoformat(),

    "paths": {

        "test_file":
            str(TEST_FILE),

        "gui_root":
            str(GUI_ROOT),

        "sda_root":
            str(SDA_ROOT),

    },

    "roles":
        EXPECTED_ROLES,

    "summary": {

        "total":
            len(results),

        "pass":
            pass_count(),

        "fail":
            fail_count(),

        "warning":
            warn_count(),

        "login_tested":
            len(login_results),

        "login_pass":
            login_pass,

        "login_fail":
            login_fail,

    },

    "role_summary": {

        role: {

            "level":
                role_map.get(
                    role,
                    {},
                ).get(
                    "level",
                    0,
                ),

            "permissions":
                role_map.get(
                    role,
                    {},
                ).get(
                    "permissions",
                    [],
                ),

            "dashboard":
                role_map.get(
                    role,
                    {},
                ).get(
                    "dashboard",
                    "",
                ),

        }

        for role
        in EXPECTED_ROLES
    },

    "account_summary":
        account_table,

    "login_summary":
        login_results,

    "results":
        results,
}


json_file.write_text(
    json.dumps(
        report,
        indent=2,
        ensure_ascii=False,
    ),
    encoding="utf-8",
)


# ============================================================================
# 25 - FINAL
# ============================================================================

end_time = datetime.now()

duration = (
    end_time
    - START_TIME
).total_seconds()


print_header(
    "FINAL RESULT"
)


print(
    f"TOTAL TESTS : {len(results)}"
)

print(
    f"PASS        : {pass_count()}"
)

print(
    f"FAIL        : {fail_count()}"
)

print(
    f"WARN        : {warn_count()}"
)

print(
    f"LOGIN TEST  : {login_pass}/{len(login_results)}"
)

print(
    f"DURATION    : {duration:.2f}s"
)

print()

print(
    f"CSV         : {csv_file}"
)

print(
    f"JSON        : {json_file}"
)

print()


if fail_count() == 0:

    print(
        "=" * 90
    )

    print(
        "[PASS] SDA LOGIN TEST V3"
    )

    print(
        "=" * 90
    )

    sys.exit(0)


print(
    "=" * 90
)

print(
    f"[FAIL] SDA LOGIN TEST V3 - "
    f"{fail_count()} FAILURE(S)"
)

print(
    "=" * 90
)

sys.exit(1)