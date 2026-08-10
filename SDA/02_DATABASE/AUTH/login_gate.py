from __future__ import annotations

import hashlib
import sqlite3
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path


# ============================================================
# PATH
# ============================================================

CURRENT_FILE = Path(__file__).resolve()

SDA_ROOT = CURRENT_FILE.parents[2]

AUTH_DB = (
    SDA_ROOT
    / "02_DATABASE"
    / "AUTH"
    / "sda_auth.db"
)


# ============================================================
# RESULT
# ============================================================

@dataclass
class LoginResult:

    success: bool

    username: str = ""

    role: str = ""

    email: str = ""

    message: str = ""

    user_id: int | None = None


# ============================================================
# PASSWORD
# ============================================================

def hash_password(password: str) -> str:

    return hashlib.sha256(
        password.encode("utf-8")
    ).hexdigest()


# ============================================================
# DATABASE
# ============================================================

def get_connection():

    if not AUTH_DB.exists():

        raise FileNotFoundError(
            f"Không tìm thấy AUTH DB:\n{AUTH_DB}"
        )

    return sqlite3.connect(
        AUTH_DB
    )


# ============================================================
# LOGIN
# ============================================================

def login(
    username: str,
    password: str,
) -> LoginResult:

    username = username.strip()

    if not username:

        return LoginResult(
            success=False,
            message="Chưa nhập username.",
        )

    if not password:

        return LoginResult(
            success=False,
            message="Chưa nhập password.",
        )

    try:

        conn = get_connection()

        conn.row_factory = sqlite3.Row

        cursor = conn.cursor()

        user = cursor.execute(
            """
            SELECT
                id,
                username,
                password_hash,
                email,
                role,
                is_active,
                failed_login_count
            FROM users
            WHERE username = ?
            LIMIT 1
            """,
            (username,),
        ).fetchone()

        # ----------------------------------------------------
        # ACCOUNT NOT FOUND
        # ----------------------------------------------------

        if user is None:

            cursor.execute(
                """
                INSERT INTO login_audit
                (
                    username,
                    role_code,
                    success,
                    event
                )
                VALUES (?, ?, ?, ?)
                """,
                (
                    username,
                    "",
                    0,
                    "ACCOUNT_NOT_FOUND",
                ),
            )

            conn.commit()
            conn.close()

            return LoginResult(
                success=False,
                message="Tài khoản không tồn tại.",
            )

        # ----------------------------------------------------
        # ACCOUNT DISABLED
        # ----------------------------------------------------

        if not user["is_active"]:

            cursor.execute(
                """
                INSERT INTO login_audit
                (
                    username,
                    role_code,
                    success,
                    event
                )
                VALUES (?, ?, ?, ?)
                """,
                (
                    username,
                    user["role"],
                    0,
                    "ACCOUNT_DISABLED",
                ),
            )

            conn.commit()
            conn.close()

            return LoginResult(
                success=False,
                username=username,
                role=user["role"],
                message="Tài khoản đã bị khóa.",
            )

        # ----------------------------------------------------
        # PASSWORD
        # ----------------------------------------------------

        password_hash = hash_password(
            password
        )

        if password_hash != user["password_hash"]:

            failed_count = (
                user["failed_login_count"] or 0
            ) + 1

            cursor.execute(
                """
                UPDATE users
                SET failed_login_count = ?
                WHERE id = ?
                """,
                (
                    failed_count,
                    user["id"],
                ),
            )

            cursor.execute(
                """
                INSERT INTO login_audit
                (
                    username,
                    role_code,
                    success,
                    event
                )
                VALUES (?, ?, ?, ?)
                """,
                (
                    username,
                    user["role"],
                    0,
                    "INVALID_PASSWORD",
                ),
            )

            conn.commit()
            conn.close()

            return LoginResult(
                success=False,
                username=username,
                role=user["role"],
                message="Mật khẩu không chính xác.",
            )

        # ----------------------------------------------------
        # SUCCESS
        # ----------------------------------------------------

        now = datetime.now().isoformat(
            timespec="seconds"
        )

        cursor.execute(
            """
            UPDATE users
            SET
                failed_login_count = 0,
                last_login = ?
            WHERE id = ?
            """,
            (
                now,
                user["id"],
            ),
        )

        cursor.execute(
            """
            INSERT INTO login_audit
            (
                username,
                role_code,
                success,
                event
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                username,
                user["role"],
                1,
                "LOGIN_SUCCESS",
            ),
        )

        conn.commit()
        conn.close()

        return LoginResult(
            success=True,
            username=user["username"],
            role=user["role"],
            email=user["email"] or "",
            user_id=user["id"],
            message="Đăng nhập thành công.",
        )

    except Exception as exc:

        return LoginResult(
            success=False,
            username=username,
            message=f"Lỗi AUTH: {exc}",
        )


# ============================================================
# ROLE CHECK
# ============================================================

def check_role(
    username: str,
    role: str,
) -> bool:

    try:

        with get_connection() as conn:

            row = conn.execute(
                """
                SELECT 1
                FROM users
                WHERE username = ?
                  AND role = ?
                  AND is_active = 1
                LIMIT 1
                """,
                (
                    username,
                    role,
                ),
            ).fetchone()

            return row is not None

    except Exception:

        return False


# ============================================================
# ACCOUNT LIST
# ============================================================

def get_accounts() -> list[dict]:

    try:

        with get_connection() as conn:

            conn.row_factory = sqlite3.Row

            rows = conn.execute(
                """
                SELECT
                    id,
                    username,
                    email,
                    role,
                    is_active,
                    created_at,
                    last_login
                FROM users
                ORDER BY id
                """
            ).fetchall()

            return [
                dict(row)
                for row in rows
            ]

    except Exception:

        return []


# ============================================================
# TEST
# ============================================================

if __name__ == "__main__":

    print()
    print("=" * 70)
    print("SDA LOGIN GATE TEST")
    print("=" * 70)

    print(
        f"AUTH DB: {AUTH_DB}"
    )

    print()

    accounts = get_accounts()

    print(
        f"Accounts found: {len(accounts)}"
    )

    for account in accounts:

        print(
            f"  {account['username']:<15}"
            f" ROLE={account['role']:<15}"
            f" ACTIVE={account['is_active']}"
        )

    print()
    print("=" * 70)

    # Test login account đầu tiên
    if accounts:

        username = accounts[0]["username"]

        print(
            f"TEST USER: {username}"
        )

        result = login(
            username,
            "INVALID_TEST_PASSWORD",
        )

        print(
            f"SUCCESS : {result.success}"
        )

        print(
            f"MESSAGE : {result.message}"
        )