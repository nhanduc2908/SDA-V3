from __future__ import annotations

import json
from pathlib import Path


class AuthHandler:

    def __init__(self, accounts_file=None):

        self.base_dir = Path(__file__).resolve().parent

        self.accounts_file = (
            Path(accounts_file)
            if accounts_file
            else self.base_dir / "accounts.json"
        )

        self.accounts = []

        self._load_accounts()

    def _load_accounts(self):

        if not self.accounts_file.exists():
            raise FileNotFoundError(
                f"Không tìm thấy file account: {self.accounts_file}"
            )

        with self.accounts_file.open(
            "r",
            encoding="utf-8-sig"
        ) as file:

            data = json.load(file)

        if isinstance(data, dict):
            self.accounts = data.get("accounts", [])
        elif isinstance(data, list):
            self.accounts = data
        else:
            self.accounts = []

    def reload(self):

        self._load_accounts()

    def get_accounts(self):

        return [dict(account) for account in self.accounts]

    def get_account(self, username):

        username = str(username).strip()

        for account in self.accounts:

            stored_username = str(
                account.get("username", "")
            ).strip()

            if stored_username == username:
                return dict(account)

        return None

    @staticmethod
    def normalize_role(role):

        aliases = {
            "SUPER_ADMIN": "super_admin",
            "SYS_ADMIN": "system_admin",
            "SYSTEM_ADMIN": "system_admin",
            "SEC_ADMIN": "security_admin",
            "SECURITY_ADMIN": "security_admin",
            "DBA": "dba",
            "OPS_MANAGER": "operations_manager",
            "TEAM_LEADER": "team_leader",
            "ANALYST": "analyst",
            "OPERATOR": "operator",
            "USER": "user",
            "GUEST": "guest",
        }

        value = str(role or "").strip()

        if value.upper() in aliases:
            return aliases[value.upper()]

        return value.lower()

    def authenticate(self, username, password):

        account = self.get_account(username)

        if account is None:
            return None

        if not bool(account.get("active", True)):
            return None

        stored_password = str(
            account.get("password", "")
        )

        supplied_password = str(password)

        if stored_password != supplied_password:
            return None

        role = self.normalize_role(
            account.get("role")
        )

        return {
            "username": account.get("username"),
            "full_name": account.get(
                "full_name",
                account.get("username")
            ),
            "role": role,
            "active": True,
        }

    def validate_accounts(self):

        errors = []
        usernames = set()

        for index, account in enumerate(self.accounts, start=1):

            username = str(
                account.get("username", "")
            ).strip()

            password = str(
                account.get("password", "")
            )

            role = self.normalize_role(
                account.get("role")
            )

            if not username:
                errors.append(
                    f"ACCOUNT #{index}: missing username"
                )

            if username in usernames:
                errors.append(
                    f"DUPLICATE USERNAME: {username}"
                )

            usernames.add(username)

            if not password:
                errors.append(
                    f"{username}: missing password"
                )

            if not role:
                errors.append(
                    f"{username}: missing role"
                )

        return errors

    def account_count(self):

        return len(self.accounts)

    def role_accounts(self, role):

        expected = self.normalize_role(role)

        return [
            dict(account)
            for account in self.accounts
            if self.normalize_role(
                account.get("role")
            ) == expected
        ]
