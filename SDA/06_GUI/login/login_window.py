from __future__ import annotations

import tkinter as tk
from tkinter import messagebox

try:
    from .auth_handler import authenticate
except ImportError:
    from auth_handler import authenticate


class LoginWindow:

    def __init__(
        self,
        parent=None,
        on_login_success=None
    ):

        self.parent = parent
        self.on_login_success = on_login_success

        if parent is None:
            self.root = tk.Tk()
        else:
            self.root = tk.Toplevel(parent)

        self.root.title("SDA - Login")
        self.root.geometry("480x360")
        self.root.resizable(False, False)

        self.username_var = tk.StringVar()
        self.password_var = tk.StringVar()

        self._build_ui()

    # ========================================================
    # UI
    # ========================================================

    def _build_ui(self):

        self.root.configure(
            bg="#F4F6F9"
        )

        header = tk.Frame(
            self.root,
            bg="#172033",
            height=90
        )

        header.pack(
            fill="x"
        )

        title = tk.Label(
            header,
            text="SDA",
            bg="#172033",
            fg="white",
            font=("Segoe UI", 26, "bold")
        )

        title.pack(
            pady=(15, 0)
        )

        subtitle = tk.Label(
            header,
            text="Smart Document Analytics",
            bg="#172033",
            fg="#B8C4D9",
            font=("Segoe UI", 9)
        )

        subtitle.pack()

        body = tk.Frame(
            self.root,
            bg="#F4F6F9"
        )

        body.pack(
            fill="both",
            expand=True,
            padx=45,
            pady=25
        )

        tk.Label(
            body,
            text="Username",
            bg="#F4F6F9",
            fg="#172033",
            font=("Segoe UI", 10, "bold")
        ).pack(
            anchor="w"
        )

        self.username_entry = tk.Entry(
            body,
            textvariable=self.username_var,
            font=("Segoe UI", 11)
        )

        self.username_entry.pack(
            fill="x",
            pady=(5, 15)
        )

        tk.Label(
            body,
            text="Password",
            bg="#F4F6F9",
            fg="#172033",
            font=("Segoe UI", 10, "bold")
        ).pack(
            anchor="w"
        )

        self.password_entry = tk.Entry(
            body,
            textvariable=self.password_var,
            show="*",
            font=("Segoe UI", 11)
        )

        self.password_entry.pack(
            fill="x",
            pady=(5, 20)
        )

        self.login_button = tk.Button(
            body,
            text="LOGIN",
            command=self.login,
            bg="#2563EB",
            fg="white",
            activebackground="#1D4ED8",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            font=("Segoe UI", 11, "bold"),
            height=2
        )

        self.login_button.pack(
            fill="x"
        )

        self.root.bind(
            "<Return>",
            lambda event: self.login()
        )

        self.username_entry.focus_set()

    # ========================================================
    # LOGIN
    # ========================================================

    def login(self):

        username = self.username_var.get().strip()
        password = self.password_var.get()

        if not username:

            messagebox.showwarning(
                "SDA Login",
                "Vui lòng nhập username."
            )

            self.username_entry.focus_set()

            return

        if not password:

            messagebox.showwarning(
                "SDA Login",
                "Vui lòng nhập password."
            )

            self.password_entry.focus_set()

            return

        self.login_button.configure(
            state="disabled",
            text="AUTHENTICATING..."
        )

        self.root.update_idletasks()

        try:

            result = authenticate(
                username,
                password
            )

        except Exception as exc:

            result = {
                "success": False,
                "message": str(exc)
            }

        self.login_button.configure(
            state="normal",
            text="LOGIN"
        )

        if not result.get("success"):

            messagebox.showerror(
                "Login Failed",
                result.get(
                    "message",
                    "Đăng nhập thất bại."
                )
            )

            self.password_var.set("")
            self.password_entry.focus_set()

            return

        # ====================================================
        # AUTH SUCCESS
        # ====================================================

        user_data = {
            "id": result.get("id"),
            "username": result.get("username"),
            "email": result.get("email"),
            "role": result.get("role"),
            "is_active": result.get("is_active"),
        }

        if not user_data["role"]:

            messagebox.showerror(
                "Login Error",
                "Account không có Role."
            )

            return

        # ====================================================
        # SESSION
        # ====================================================

        try:

            from .session_manager import SessionManager

        except ImportError:

            try:
                from session_manager import SessionManager
            except ImportError:
                SessionManager = None

        if SessionManager:

            try:

                session = SessionManager()

                if hasattr(
                    session,
                    "create_session"
                ):

                    session.create_session(
                        user_data
                    )

            except Exception as exc:

                print(
                    f"[WARN] Session: {exc}"
                )

        # ====================================================
        # CLOSE LOGIN
        # ====================================================

        self.root.withdraw()

        # ====================================================
        # ROLE ROUTER
        # ====================================================

        try:

            from services.role_router import (
                open_role_page
            )

            role_window = open_role_page(
                self.root,
                user_data
            )

            if role_window:

                role_window.protocol(
                    "WM_DELETE_WINDOW",
                    self.root.destroy
                )

        except Exception as exc:

            self.root.deiconify()

            messagebox.showerror(
                "Role Router Error",
                f"Không thể mở Role Page:\n\n{exc}"
            )

            print(
                f"[ERROR] Role Router: {exc}"
            )

            return

        # ====================================================
        # CALLBACK
        # ====================================================

        if callable(
            self.on_login_success
        ):

            self.on_login_success(
                user_data
            )


def open_login(
    parent=None,
    on_login_success=None
):

    login = LoginWindow(
        parent=parent,
        on_login_success=on_login_success
    )

    return login


if __name__ == "__main__":

    app = LoginWindow()

    app.root.mainloop()
