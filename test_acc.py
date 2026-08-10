"""
SDA - ACCOUNT & LOGIN GATE CHECKER
==================================

Kiểm tra hệ thống tài khoản / đăng nhập SDA.

Vị trí đề xuất:
    F:\\SOCV3\\test_acc.py

Cấu trúc:
    F:\\SOCV3\\
    ├── test_acc.py
    └── SDA\\
        ├── 01_CORE\\
        ├── 02_DATABASE\\
        ├── 03_API\\
        ├── 04_SHARED\\
        ├── 06_GUI\\
        │   └── dashboards\\
        └── ...

Chức năng:
    1. Tự tìm SDA_ROOT
    2. Kiểm tra database
    3. Kiểm tra bảng users
    4. Kiểm tra bảng role_permissions
    5. Kiểm tra toàn bộ tài khoản
    6. Kiểm tra trạng thái account
    7. Kiểm tra role
    8. Kiểm tra permission
    9. Kiểm tra dashboard tương ứng Role
    10. Kiểm tra Login Gate
    11. Xuất bảng console
    12. Xuất CSV
    13. Xuất JSON
    14. Trả exit code phù hợp

Lưu ý:
    File này KHÔNG in password/password_hash ra màn hình.
"""

from __future__ import annotations

import csv
import json
import sqlite3
import sys
from dataclasses import dataclass, asdict
from datetime import datetime
from pathlib import Path
from typing import Optional


# ============================================================
# WINDOWS CONSOLE
# ============================================================

try:
    sys.stdout.reconfigure(encoding="utf-8")
except (AttributeError, ValueError):
    pass


# ============================================================
# CONFIGURATION
# ============================================================

TEST_FILE = Path(__file__).resolve()

EXPECTED_SDA_NAME = "SDA"

# Các Role chuẩn của SDA
VALID_ROLES = {
    "SUPER_ADMIN",
    "SYS_ADMIN",
    "SEC_ADMIN",
    "DBA",
    "OPS_MANAGER",
    "TEAM_LEADER",
    "ANALYST",
    "OPERATOR",
    "USER",
    "GUEST",
}


# Role -> Dashboard
ROLE_DASHBOARDS = {
    "SUPER_ADMIN": "super_admin.py",
    "SYS_ADMIN": "system_admin.py",
    "SEC_ADMIN": "security_admin.py",
    "DBA": "dba.py",
    "OPS_MANAGER": "operations_manager.py",
    "TEAM_LEADER": "team_leader.py",
    "ANALYST": "analyst.py",
    "OPERATOR": "operator.py",
    "USER": "user.py",
    "GUEST": "guest.py",
}


# ============================================================
# DATA MODEL
# ============================================================

@dataclass
class AccountResult:
    user_id: str
    username: str
    role: str

    account_ok: bool
    active_ok: bool
    role_ok: bool
    permission_ok: bool
    dashboard_ok: bool
    login_ready: bool

    permission_count: int
    dashboard: str

    status: str
    message: str


# ============================================================
# PATH DETECTION
# ============================================================

def find_sda_root() -> Path:
    """
    Tự động tìm thư mục SDA.

    Hỗ trợ:

        F:\\SOCV3\\test_acc.py
        F:\\SOCV3\\SDA\\

    hoặc:

        F:\\SOCV3\\SDA\\test_acc.py
    """

    current = TEST_FILE.parent

    # --------------------------------------------------------
    # Trường hợp test_acc.py nằm trực tiếp trong SDA
    # --------------------------------------------------------

    if current.name.upper() == EXPECTED_SDA_NAME:
        return current

    # --------------------------------------------------------
    # Trường hợp test_acc.py nằm ngoài SDA
    # --------------------------------------------------------

    candidate = current / EXPECTED_SDA_NAME

    if candidate.is_dir():
        return candidate

    # --------------------------------------------------------
    # Tìm ngược lên
    # --------------------------------------------------------

    for parent in current.parents:

        if parent.name.upper() == EXPECTED_SDA_NAME:
            return parent

        candidate = parent / EXPECTED_SDA_NAME

        if candidate.is_dir():
            return candidate

    raise FileNotFoundError(
        "Không tìm thấy thư mục SDA."
    )


# ============================================================
# DATABASE DETECTION
# ============================================================

def find_database(sda_root: Path) -> Optional[Path]:
    """
    Tìm database SDA.

    Ưu tiên:
        1. 02_DATABASE/sda.db
        2. 02_DATABASE/database.db
        3. SDA/sda.db
        4. SDA/database.db
    """

    candidates = [
        sda_root / "02_DATABASE" / "sda.db",
        sda_root / "02_DATABASE" / "database.db",
        sda_root / "sda.db",
        sda_root / "database.db",
    ]

    for path in candidates:
        if path.is_file():
            return path

    # --------------------------------------------------------
    # Tìm .db trong 02_DATABASE
    # --------------------------------------------------------

    database_dir = sda_root / "02_DATABASE"

    if database_dir.is_dir():

        databases = list(database_dir.glob("*.db"))

        if databases:
            return databases[0]

    return None


# ============================================================
# DATABASE HELPERS
# ============================================================

def table_exists(
    cursor: sqlite3.Cursor,
    table_name: str,
) -> bool:
    """
    Kiểm tra bảng SQLite tồn tại.
    """

    cursor.execute(
        """
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
          AND name = ?
        """,
        (table_name,),
    )

    return cursor.fetchone() is not None


def get_table_columns(
    cursor: sqlite3.Cursor,
    table_name: str,
) -> list[str]:
    """
    Lấy danh sách column của table.
    """

    cursor.execute(
        f"PRAGMA table_info({table_name})"
    )

    return [
        row[1]
        for row in cursor.fetchall()
    ]


# ============================================================
# USER TABLE DETECTION
# ============================================================

def find_user_table(
    cursor: sqlite3.Cursor,
) -> Optional[str]:
    """
    Tìm bảng tài khoản.

    Ưu tiên:
        users
        user
        accounts
        accounts
    """

    candidates = [
        "users",
        "user",
        "accounts",
        "account",
    ]

    for table in candidates:

        if table_exists(cursor, table):

            columns = get_table_columns(
                cursor,
                table,
            )

            normalized = {
                column.lower()
                for column in columns
            }

            if "username" in normalized:
                return table

    return None


# ============================================================
# ROLE PERMISSION TABLE
# ============================================================

def find_permission_table(
    cursor: sqlite3.Cursor,
) -> Optional[str]:
    """
    Tìm bảng permission.
    """

    candidates = [
        "role_permissions",
        "permissions",
        "role_permission",
    ]

    for table in candidates:

        if table_exists(cursor, table):

            columns = {
                column.lower()
                for column in get_table_columns(
                    cursor,
                    table,
                )
            }

            if "role" in columns:
                return table

    return None


# ============================================================
# SAFE COLUMN GETTER
# ============================================================

def row_value(
    row: sqlite3.Row,
    possible_names: list[str],
    default=None,
):
    """
    Lấy giá trị theo nhiều tên column có thể có.
    """

    keys = {
        key.lower(): key
        for key in row.keys()
    }

    for name in possible_names:

        if name.lower() in keys:

            return row[keys[name.lower()]]

    return default


# ============================================================
# ACCOUNT SCANNER
# ============================================================

def scan_accounts(
    conn: sqlite3.Connection,
    sda_root: Path,
) -> list[AccountResult]:
    """
    Quét toàn bộ account trong hệ thống.
    """

    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    user_table = find_user_table(cursor)

    if not user_table:

        raise RuntimeError(
            "Không tìm thấy bảng users/accounts."
        )

    permission_table = find_permission_table(
        cursor
    )

    # --------------------------------------------------------
    # Lấy users
    # --------------------------------------------------------

    cursor.execute(
        f"""
        SELECT *
        FROM {user_table}
        ORDER BY username
        """
    )

    users = cursor.fetchall()

    results: list[AccountResult] = []

    # --------------------------------------------------------
    # Scan từng account
    # --------------------------------------------------------

    for user in users:

        user_id = row_value(
            user,
            ["id", "user_id"],
            "",
        )

        username = row_value(
            user,
            ["username", "user_name", "login"],
            "",
        )

        role = row_value(
            user,
            ["role", "role_name"],
            "",
        )

        active = row_value(
            user,
            [
                "is_active",
                "active",
                "enabled",
                "status",
            ],
            1,
        )

        username = str(username or "")
        role = str(role or "").upper()

        # ----------------------------------------------------
        # Account
        # ----------------------------------------------------

        account_ok = bool(username)

        # ----------------------------------------------------
        # Active
        # ----------------------------------------------------

        active_ok = (
            active in (1, True, "1", "active", "ACTIVE")
        )

        # ----------------------------------------------------
        # Role
        # ----------------------------------------------------

        role_ok = role in VALID_ROLES

        # ----------------------------------------------------
        # Permission
        # ----------------------------------------------------

        permission_count = 0

        if permission_table and role_ok:

            columns = {
                column.lower()
                for column in get_table_columns(
                    cursor,
                    permission_table,
                )
            }

            if (
                "role" in columns
                and "permission" in columns
            ):

                cursor.execute(
                    f"""
                    SELECT COUNT(*)
                    FROM {permission_table}
                    WHERE UPPER(role) = ?
                    """,
                    (role,),
                )

                permission_count = (
                    cursor.fetchone()[0]
                )

        permission_ok = permission_count > 0

        # ----------------------------------------------------
        # Dashboard
        # ----------------------------------------------------

        dashboard_file = ROLE_DASHBOARDS.get(role)

        dashboard_path = None

        if dashboard_file:

            dashboard_path = (
                sda_root
                / "06_GUI"
                / "dashboards"
                / dashboard_file
            )

        dashboard_ok = (
            dashboard_path is not None
            and dashboard_path.is_file()
        )

        dashboard_display = (
            str(dashboard_path.relative_to(sda_root))
            if dashboard_path
            and dashboard_path.exists()
            else dashboard_file or "N/A"
        )

        # ----------------------------------------------------
        # Login Ready
        # ----------------------------------------------------

        login_ready = all(
            [
                account_ok,
                active_ok,
                role_ok,
                permission_ok,
                dashboard_ok,
            ]
        )

        # ----------------------------------------------------
        # Status
        # ----------------------------------------------------

        if login_ready:
            status = "READY"
            message = "Account sẵn sàng đăng nhập."

        else:

            problems = []

            if not account_ok:
                problems.append("ACCOUNT")

            if not active_ok:
                problems.append("INACTIVE")

            if not role_ok:
                problems.append("ROLE")

            if not permission_ok:
                problems.append("PERMISSION")

            if not dashboard_ok:
                problems.append("DASHBOARD")

            status = "BLOCKED"
            message = ", ".join(problems)

        results.append(
            AccountResult(
                user_id=str(user_id),
                username=username,
                role=role,
                account_ok=account_ok,
                active_ok=active_ok,
                role_ok=role_ok,
                permission_ok=permission_ok,
                dashboard_ok=dashboard_ok,
                login_ready=login_ready,
                permission_count=permission_count,
                dashboard=dashboard_display,
                status=status,
                message=message,
            )
        )

    return results


# ============================================================
# SYSTEM CHECK
# ============================================================

def check_system() -> dict:
    """
    Kiểm tra tổng thể Login Gate.
    """

    result = {
        "sda_root": None,
        "database": None,
        "user_table": None,
        "permission_table": None,
        "account_count": 0,
        "ready_count": 0,
        "blocked_count": 0,
        "accounts": [],
        "errors": [],
    }

    # --------------------------------------------------------
    # SDA ROOT
    # --------------------------------------------------------

    try:
        sda_root = find_sda_root()

        result["sda_root"] = str(sda_root)

    except Exception as exc:

        result["errors"].append(
            f"SDA ROOT: {exc}"
        )

        return result

    # --------------------------------------------------------
    # DATABASE
    # --------------------------------------------------------

    database = find_database(sda_root)

    if database is None:

        result["errors"].append(
            "Không tìm thấy SQLite database."
        )

        return result

    result["database"] = str(database)

    # --------------------------------------------------------
    # CONNECT
    # --------------------------------------------------------

    try:

        conn = sqlite3.connect(
            database
        )

        conn.row_factory = sqlite3.Row

    except sqlite3.Error as exc:

        result["errors"].append(
            f"Database connection: {exc}"
        )

        return result

    try:

        cursor = conn.cursor()

        # ----------------------------------------------------
        # USER TABLE
        # ----------------------------------------------------

        user_table = find_user_table(
            cursor
        )

        result["user_table"] = user_table

        if not user_table:

            result["errors"].append(
                "Không tìm thấy bảng users."
            )

            return result

        # ----------------------------------------------------
        # PERMISSION TABLE
        # ----------------------------------------------------

        permission_table = find_permission_table(
            cursor
        )

        result["permission_table"] = (
            permission_table
        )

        # ----------------------------------------------------
        # SCAN ACCOUNTS
        # ----------------------------------------------------

        accounts = scan_accounts(
            conn,
            sda_root,
        )

        result["accounts"] = [
            asdict(account)
            for account in accounts
        ]

        result["account_count"] = len(
            accounts
        )

        result["ready_count"] = sum(
            account.login_ready
            for account in accounts
        )

        result["blocked_count"] = (
            len(accounts)
            - result["ready_count"]
        )

    except Exception as exc:

        result["errors"].append(
            str(exc)
        )

    finally:

        conn.close()

    return result


# ============================================================
# TERMINAL TABLE
# ============================================================

def print_table(
    accounts: list[dict],
) -> None:
    """
    In bảng account ra console.
    """

    if not accounts:

        print("\nKhông có account.\n")
        return

    headers = [
        "ID",
        "USERNAME",
        "ROLE",
        "ACTIVE",
        "PERM",
        "DASHBOARD",
        "LOGIN",
        "STATUS",
    ]

    rows = []

    for account in accounts:

        rows.append(
            [
                account["user_id"],
                account["username"],
                account["role"],
                "YES"
                if account["active_ok"]
                else "NO",
                str(account["permission_count"]),
                "OK"
                if account["dashboard_ok"]
                else "FAIL",
                "YES"
                if account["login_ready"]
                else "NO",
                account["status"],
            ]
        )

    widths = []

    for index, header in enumerate(headers):

        width = len(header)

        for row in rows:

            width = max(
                width,
                len(str(row[index])),
            )

        widths.append(width)

    separator = (
        "+"
        + "+".join(
            "-" * (width + 2)
            for width in widths
        )
        + "+"
    )

    print()
    print(separator)

    print(
        "| "
        + " | ".join(
            header.ljust(widths[i])
            for i, header in enumerate(headers)
        )
        + " |"
    )

    print(separator)

    for row in rows:

        print(
            "| "
            + " | ".join(
                str(row[i]).ljust(widths[i])
                for i in range(len(headers))
            )
            + " |"
        )

    print(separator)


# ============================================================
# ROLE SUMMARY
# ============================================================

def print_role_summary(
    accounts: list[dict],
) -> None:
    """
    Thống kê account theo Role.
    """

    summary = {}

    for account in accounts:

        role = account["role"] or "UNKNOWN"

        if role not in summary:
            summary[role] = {
                "total": 0,
                "ready": 0,
                "blocked": 0,
            }

        summary[role]["total"] += 1

        if account["login_ready"]:
            summary[role]["ready"] += 1
        else:
            summary[role]["blocked"] += 1

    print()
    print("=" * 70)
    print("ROLE SUMMARY")
    print("=" * 70)

    headers = [
        "ROLE",
        "TOTAL",
        "READY",
        "BLOCKED",
    ]

    rows = []

    for role in sorted(summary):

        data = summary[role]

        rows.append(
            [
                role,
                data["total"],
                data["ready"],
                data["blocked"],
            ]
        )

    widths = [
        max(
            len(headers[i]),
            max(
                (
                    len(str(row[i]))
                    for row in rows
                ),
                default=0,
            ),
        )
        for i in range(len(headers))
    ]

    separator = (
        "+"
        + "+".join(
            "-" * (width + 2)
            for width in widths
        )
        + "+"
    )

    print(separator)

    print(
        "| "
        + " | ".join(
            headers[i].ljust(widths[i])
            for i in range(len(headers))
        )
        + " |"
    )

    print(separator)

    for row in rows:

        print(
            "| "
            + " | ".join(
                str(row[i]).ljust(widths[i])
                for i in range(len(headers))
            )
            + " |"
        )

    print(separator)


# ============================================================
# DETAIL REPORT
# ============================================================

def print_details(
    result: dict,
) -> None:

    print()
    print("=" * 70)
    print("SDA LOGIN GATE")
    print("=" * 70)

    print(
        f"SDA ROOT       : "
        f"{result['sda_root'] or 'NOT FOUND'}"
    )

    print(
        f"DATABASE       : "
        f"{result['database'] or 'NOT FOUND'}"
    )

    print(
        f"USERS TABLE    : "
        f"{result['user_table'] or 'NOT FOUND'}"
    )

    print(
        f"PERMISSION     : "
        f"{result['permission_table'] or 'NOT FOUND'}"
    )

    print(
        f"ACCOUNT TOTAL  : "
        f"{result['account_count']}"
    )

    print(
        f"LOGIN READY    : "
        f"{result['ready_count']}"
    )

    print(
        f"LOGIN BLOCKED  : "
        f"{result['blocked_count']}"
    )

    if result["errors"]:

        print()
        print("ERRORS:")

        for error in result["errors"]:
            print(f"  [ERROR] {error}")


# ============================================================
# EXPORT CSV
# ============================================================

def export_csv(
    accounts: list[dict],
    output: Path,
) -> None:
    """
    Xuất kết quả account ra CSV.
    """

    if not accounts:
        return

    fields = [
        "user_id",
        "username",
        "role",
        "account_ok",
        "active_ok",
        "role_ok",
        "permission_ok",
        "dashboard_ok",
        "login_ready",
        "permission_count",
        "dashboard",
        "status",
        "message",
    ]

    with output.open(
        "w",
        newline="",
        encoding="utf-8-sig",
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fields,
        )

        writer.writeheader()

        for account in accounts:

            writer.writerow(
                {
                    field: account.get(field)
                    for field in fields
                }
            )


# ============================================================
# EXPORT JSON
# ============================================================

def export_json(
    result: dict,
    output: Path,
) -> None:
    """
    Xuất report JSON.
    """

    report = {
        "generated_at": datetime.now().isoformat(),
        "sda_root": result["sda_root"],
        "database": result["database"],
        "user_table": result["user_table"],
        "permission_table": result[
            "permission_table"
        ],
        "account_count": result[
            "account_count"
        ],
        "ready_count": result[
            "ready_count"
        ],
        "blocked_count": result[
            "blocked_count"
        ],
        "errors": result["errors"],
        "accounts": result["accounts"],
    }

    with output.open(
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            report,
            file,
            ensure_ascii=False,
            indent=4,
        )


# ============================================================
# MAIN
# ============================================================

def main() -> int:

    print()
    print("=" * 70)
    print("             SDA ACCOUNT / LOGIN CHECKER")
    print("=" * 70)

    print(
        f"[INFO] Test file : {TEST_FILE}"
    )

    # --------------------------------------------------------
    # SYSTEM CHECK
    # --------------------------------------------------------

    result = check_system()

    # --------------------------------------------------------
    # DETAIL
    # --------------------------------------------------------

    print_details(result)

    # --------------------------------------------------------
    # ACCOUNT TABLE
    # --------------------------------------------------------

    print()
    print("=" * 70)
    print("ACCOUNT TABLE")
    print("=" * 70)

    print_table(
        result["accounts"]
    )

    # --------------------------------------------------------
    # ROLE TABLE
    # --------------------------------------------------------

    print_role_summary(
        result["accounts"]
    )

    # --------------------------------------------------------
    # EXPORT
    # --------------------------------------------------------

    report_dir = (
        Path(result["sda_root"])
        / "reports"
        if result["sda_root"]
        else TEST_FILE.parent / "reports"
    )

    report_dir.mkdir(
        parents=True,
        exist_ok=True,
    )

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    csv_file = (
        report_dir
        / f"account_check_{timestamp}.csv"
    )

    json_file = (
        report_dir
        / f"account_check_{timestamp}.json"
    )

    export_csv(
        result["accounts"],
        csv_file,
    )

    export_json(
        result,
        json_file,
    )

    # --------------------------------------------------------
    # FINAL
    # --------------------------------------------------------

    print()
    print("=" * 70)
    print("EXPORT")
    print("=" * 70)

    print(f"[OK] CSV  : {csv_file}")
    print(f"[OK] JSON : {json_file}")

    print()
    print("=" * 70)

    if result["errors"]:

        print(
            "[FAIL] LOGIN SYSTEM CHECK FAILED"
        )

        print(
            f"[INFO] Errors : "
            f"{len(result['errors'])}"
        )

        return 1

    if result["blocked_count"] > 0:

        print(
            "[WARN] LOGIN SYSTEM HAS BLOCKED ACCOUNTS"
        )

        print(
            f"[INFO] READY   : "
            f"{result['ready_count']}"
        )

        print(
            f"[INFO] BLOCKED : "
            f"{result['blocked_count']}"
        )

        return 2

    print(
        "[PASS] ALL ACCOUNTS ARE LOGIN READY"
    )

    print("=" * 70)

    return 0


# ============================================================
# ENTRY POINT
# ============================================================

if __name__ == "__main__":
    raise SystemExit(main())