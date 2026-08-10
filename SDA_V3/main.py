"""
SDA System v3.0 - Application entry point
Kết nối 43 hệ thống
"""

import customtkinter as ctk
from login_gui import LoginWindow
from dashboard import Dashboard
from systems_config import get_system_count

class SDAApplication:
    APP_NAME = "SDA System"
    VERSION = "3.0"

    def __init__(self):
        self.login_window = None
        self.dashboard = None

    def run(self):
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        self.login_window = LoginWindow(on_login_success=self.on_login_success)
        self.login_window.title(f"SDA System - Smart Data Analysis v3.0 ({get_system_count()} Systems)")
        self.login_window.mainloop()

    def on_login_success(self, session):
        self.dashboard = Dashboard(session, on_logout=self.on_logout)
        self.dashboard.mainloop()

    def on_logout(self):
        self.dashboard = None
        if self.login_window is not None:
            self.login_window.deiconify()
            self.login_window.status_label.configure(text="Đã đăng xuất. Có thể đăng nhập tài khoản khác.", text_color="#7E9AB6")

if __name__ == "__main__":
    SDAApplication().run()