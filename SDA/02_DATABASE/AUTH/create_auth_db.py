from pathlib import Path
import sqlite3
import hashlib


ROOT = Path(__file__).resolve().parent
DB = ROOT / "sda_auth.db"


ROLES = [
    ("SUPER_ADMIN", "Quản trị tối cao"),
    ("SYS_ADMIN", "Quản trị hệ thống"),
    ("SEC_ADMIN", "Quản trị bảo mật"),
    ("DBA", "Quản trị cơ sở dữ liệu"),
    ("OPS_MANAGER", "Quản lý vận hành"),
    ("TEAM_LEADER", "Trưởng nhóm"),
    ("ANALYST", "Phân tích dữ liệu"),
    ("OPERATOR", "Nhân viên vận hành"),
    ("USER", "Người dùng"),
    ("GUEST", "Khách"),
]


def hash_password(password: str) -> str:
    return hashlib.sha256(
        password.encode("utf-8")
    ).hexdigest()


def create_database():

    DB.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with sqlite3.connect(DB) as conn:

        cursor = conn.cursor()

        # ====================================================
        # USERS
        # ====================================================

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,

                username TEXT NOT NULL UNIQUE,

                password_hash TEXT NOT NULL,

                email TEXT,

                role TEXT NOT NULL,

                is_active INTEGER NOT NULL DEFAULT 1,

                created_at TEXT
                    DEFAULT CURRENT_TIMESTAMP,

                last_login TEXT,

                failed_login_count INTEGER
                    DEFAULT 0
            )
            """
        )

        # ====================================================
        # ROLES
        # ====================================================

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS roles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,

                role_code TEXT NOT NULL UNIQUE,

                role_name TEXT NOT NULL,

                description TEXT,

                is_active INTEGER
                    DEFAULT 1
            )
            """
        )

        # ====================================================
        # PERMISSIONS
        # ====================================================

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS permissions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,

                permission_code TEXT
                    NOT NULL UNIQUE,

                permission_name TEXT NOT NULL,

                description TEXT
            )
            """
        )

        # ====================================================
        # ROLE PERMISSIONS
        # ====================================================

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS role_permissions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,

                role_code TEXT NOT NULL,

                permission_code TEXT NOT NULL,

                UNIQUE (
                    role_code,
                    permission_code
                )
            )
            """
        )

        # ====================================================
        # LOGIN AUDIT
        # ====================================================

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS login_audit (
                id INTEGER PRIMARY KEY AUTOINCREMENT,

                username TEXT,

                role_code TEXT,

                success INTEGER NOT NULL,

                event TEXT,

                created_at TEXT
                    DEFAULT CURRENT_TIMESTAMP
            )
            """
        )

        # ====================================================
        # INSERT ROLES
        # ====================================================

        for role_code, role_name in ROLES:

            cursor.execute(
                """
                INSERT OR IGNORE INTO roles
                (
                    role_code,
                    role_name,
                    description
                )
                VALUES (?, ?, ?)
                """,
                (
                    role_code,
                    role_name,
                    f"SDA Role: {role_name}",
                ),
            )

        # ====================================================
        # DEFAULT PERMISSIONS
        # ====================================================

        permissions = [
            ("SYSTEM_VIEW", "Xem hệ thống"),
            ("SYSTEM_MANAGE", "Quản lý hệ thống"),

            ("USER_VIEW", "Xem tài khoản"),
            ("USER_CREATE", "Tạo tài khoản"),
            ("USER_UPDATE", "Sửa tài khoản"),
            ("USER_DELETE", "Xóa tài khoản"),

            ("ROLE_VIEW", "Xem Role"),
            ("ROLE_MANAGE", "Quản lý Role"),

            ("DATA_VIEW", "Xem dữ liệu"),
            ("DATA_ANALYZE", "Phân tích dữ liệu"),

            ("DOCUMENT_VIEW", "Xem tài liệu"),
            ("DOCUMENT_MANAGE", "Quản lý tài liệu"),

            ("REPORT_VIEW", "Xem báo cáo"),
            ("REPORT_EXPORT", "Xuất báo cáo"),

            ("SECURITY_VIEW", "Xem bảo mật"),
            ("SECURITY_MANAGE", "Quản lý bảo mật"),

            ("AUDIT_VIEW", "Xem Audit"),

            ("LOG_VIEW", "Xem Log"),

            ("BACKUP_MANAGE", "Quản lý Backup"),

            ("PLUGIN_MANAGE", "Quản lý Plugin"),
        ]

        for code, name in permissions:

            cursor.execute(
                """
                INSERT OR IGNORE INTO permissions
                (
                    permission_code,
                    permission_name
                )
                VALUES (?, ?)
                """,
                (code, name),
            )

        # ====================================================
        # ROLE PERMISSION POLICY
        # ====================================================

        permission_codes = [
            row[0]
            for row in cursor.execute(
                """
                SELECT permission_code
                FROM permissions
                """
            ).fetchall()
        ]

        for role_code, _ in ROLES:

            # SUPER_ADMIN có toàn quyền
            if role_code == "SUPER_ADMIN":

                selected = permission_codes

            elif role_code == "SYS_ADMIN":

                selected = [
                    "SYSTEM_VIEW",
                    "SYSTEM_MANAGE",
                    "USER_VIEW",
                    "USER_CREATE",
                    "USER_UPDATE",
                    "ROLE_VIEW",
                    "DATA_VIEW",
                    "DOCUMENT_VIEW",
                    "DOCUMENT_MANAGE",
                    "REPORT_VIEW",
                    "REPORT_EXPORT",
                    "LOG_VIEW",
                    "BACKUP_MANAGE",
                ]

            elif role_code == "SEC_ADMIN":

                selected = [
                    "SYSTEM_VIEW",
                    "USER_VIEW",
                    "ROLE_VIEW",
                    "SECURITY_VIEW",
                    "SECURITY_MANAGE",
                    "AUDIT_VIEW",
                    "LOG_VIEW",
                ]

            elif role_code == "DBA":

                selected = [
                    "SYSTEM_VIEW",
                    "DATA_VIEW",
                    "DATA_ANALYZE",
                    "BACKUP_MANAGE",
                    "LOG_VIEW",
                ]

            elif role_code == "OPS_MANAGER":

                selected = [
                    "SYSTEM_VIEW",
                    "USER_VIEW",
                    "DATA_VIEW",
                    "DATA_ANALYZE",
                    "DOCUMENT_VIEW",
                    "DOCUMENT_MANAGE",
                    "REPORT_VIEW",
                    "REPORT_EXPORT",
                    "LOG_VIEW",
                ]

            elif role_code == "TEAM_LEADER":

                selected = [
                    "USER_VIEW",
                    "DATA_VIEW",
                    "DATA_ANALYZE",
                    "DOCUMENT_VIEW",
                    "DOCUMENT_MANAGE",
                    "REPORT_VIEW",
                    "REPORT_EXPORT",
                ]

            elif role_code == "ANALYST":

                selected = [
                    "DATA_VIEW",
                    "DATA_ANALYZE",
                    "DOCUMENT_VIEW",
                    "REPORT_VIEW",
                    "REPORT_EXPORT",
                ]

            elif role_code == "OPERATOR":

                selected = [
                    "SYSTEM_VIEW",
                    "DATA_VIEW",
                    "DOCUMENT_VIEW",
                    "REPORT_VIEW",
                ]

            elif role_code == "USER":

                selected = [
                    "DATA_VIEW",
                    "DOCUMENT_VIEW",
                    "REPORT_VIEW",
                ]

            else:

                selected = [
                    "DATA_VIEW",
                    "DOCUMENT_VIEW",
                ]

            for permission in selected:

                cursor.execute(
                    """
                    INSERT OR IGNORE INTO
                    role_permissions
                    (
                        role_code,
                        permission_code
                    )
                    VALUES (?, ?)
                    """,
                    (
                        role_code,
                        permission,
                    ),
                )

        # ====================================================
        # DEFAULT ACCOUNTS
        # ====================================================

        accounts = [
            (
                "superadmin",
                "SuperAdmin@SDA2026",
                "superadmin@sda.local",
                "SUPER_ADMIN",
            ),
            (
                "sysadmin",
                "SysAdmin@SDA2026",
                "sysadmin@sda.local",
                "SYS_ADMIN",
            ),
            (
                "secadmin",
                "SecAdmin@SDA2026",
                "secadmin@sda.local",
                "SEC_ADMIN",
            ),
            (
                "dba",
                "DBA@SDA2026",
                "dba@sda.local",
                "DBA",
            ),
            (
                "opsmanager",
                "OpsManager@SDA2026",
                "ops@sda.local",
                "OPS_MANAGER",
            ),
            (
                "teamleader",
                "TeamLeader@SDA2026",
                "leader@sda.local",
                "TEAM_LEADER",
            ),
            (
                "analyst",
                "Analyst@SDA2026",
                "analyst@sda.local",
                "ANALYST",
            ),
            (
                "operator",
                "Operator@SDA2026",
                "operator@sda.local",
                "OPERATOR",
            ),
            (
                "user",
                "User@SDA2026",
                "user@sda.local",
                "USER",
            ),
            (
                "guest",
                "Guest@SDA2026",
                "guest@sda.local",
                "GUEST",
            ),
        ]

        for (
            username,
            password,
            email,
            role,
        ) in accounts:

            cursor.execute(
                """
                INSERT OR IGNORE INTO users
                (
                    username,
                    password_hash,
                    email,
                    role
                )
                VALUES (?, ?, ?, ?)
                """,
                (
                    username,
                    hash_password(password),
                    email,
                    role,
                ),
            )

        conn.commit()

    print()
    print("=" * 70)
    print("SDA AUTH DATABASE CREATED")
    print("=" * 70)

    print(f"Database: {DB}")
    print("Roles   :", len(ROLES))
    print("Accounts: 10")
    print("Status  : READY")
    print("=" * 70)


if __name__ == "__main__":
    create_database()