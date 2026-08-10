from __future__ import annotations

from datetime import datetime, timedelta
import uuid


class SessionManager:

    def __init__(self, session_timeout=3600):
        self.current_session = None
        self.session_timeout = session_timeout

    def create_session(self, user_data):

        now = datetime.now()

        self.current_session = {
            "session_id": str(uuid.uuid4()),
            "username": user_data.get("username"),
            "full_name": user_data.get("full_name"),
            "role": user_data.get("role"),
            "active": True,
            "created_at": now.isoformat(),
            "expires_at": (
                now + timedelta(
                    seconds=self.session_timeout
                )
            ).isoformat()
        }

        return dict(self.current_session)

    def get_session(self):

        if self.current_session is None:
            return None

        if self._is_expired():
            self.clear_session()
            return None

        return dict(self.current_session)

    def is_authenticated(self):
        """
        Kiểm tra session hiện tại có hợp lệ hay không.
        """

        session = self.get_session()

        return (
            session is not None
            and session.get("active", False) is True
        )

    def get_current_user(self):

        session = self.get_session()

        if session is None:
            return None

        return {
            "username": session.get("username"),
            "full_name": session.get("full_name"),
            "role": session.get("role"),
            "active": session.get("active", False)
        }

    def has_role(self, role):

        user = self.get_current_user()

        if user is None:
            return False

        return (
            str(user.get("role", "")).lower()
            == str(role).lower()
        )

    def refresh(self):

        if not self.is_authenticated():
            return False

        self.current_session["expires_at"] = (
            datetime.now()
            + timedelta(
                seconds=self.session_timeout
            )
        ).isoformat()

        return True

    def logout(self):

        self.clear_session()

    def clear_session(self):

        self.current_session = None

    def _is_expired(self):

        if self.current_session is None:
            return True

        expires_at = self.current_session.get(
            "expires_at"
        )

        if not expires_at:
            return True

        try:
            expires = datetime.fromisoformat(
                expires_at
            )

            return datetime.now() >= expires

        except (TypeError, ValueError):
            return True
