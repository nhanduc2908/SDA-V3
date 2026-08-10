"""
SDA authentication service
"""

import hashlib
import time
from dataclasses import dataclass
from typing import Optional
from account_config import ACCOUNTS

@dataclass
class AuthSession:
    username: str
    display_role: str
    level: int
    mode: str
    permissions: set
    login_time: float

    def has_permission(self, permission: str) -> bool:
        return permission in self.permissions

    def can_access_level(self, required_level: int) -> bool:
        return self.level >= required_level

class AuthService:
    MAX_ATTEMPTS = 5
    LOCK_SECONDS = 30

    def __init__(self):
        self.failed_attempts = 0
        self.locked_until = 0.0

    @staticmethod
    def _hash(password: str) -> str:
        return hashlib.sha256(password.encode("utf-8")).hexdigest()

    def login(self, username: str, password: str):
        now = time.time()
        if now < self.locked_until:
            remaining = int(self.locked_until - now) + 1
            return None, f"Tạm khóa. Thử lại sau {remaining}s."

        username = username.strip()
        if not username or len(username) < 3:
            return None, "Tên đăng nhập không hợp lệ."
        if not password or len(password) < 6:
            return None, "Mật khẩu phải có ít nhất 6 ký tự."

        account = ACCOUNTS.get(username)
        if not account:
            self._failed()
            return None, "Sai tên đăng nhập hoặc mật khẩu."

        if self._hash(password) != account["password_hash"]:
            self._failed()
            return None, "Sai tên đăng nhập hoặc mật khẩu."

        self.failed_attempts = 0
        session = AuthSession(
            username=username,
            display_role=account["display_role"],
            level=account["level"],
            mode=account["mode"],
            permissions=set(account["permissions"]),
            login_time=now,
        )
        return session, "Đăng nhập thành công."

    def _failed(self):
        self.failed_attempts += 1
        if self.failed_attempts >= self.MAX_ATTEMPTS:
            self.locked_until = time.time() + self.LOCK_SECONDS
            self.failed_attempts = 0