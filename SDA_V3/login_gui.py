"""
SDA Login GUI - CustomTkinter
"""

import customtkinter as ctk
from account_config import ROLE_DEFINITIONS, ACCOUNTS
from auth import AuthService
from dashboard import Dashboard

class LoginWindow(ctk.CTk):
    BG = "#081A2F"
    PANEL = "#102742"
    PANEL_2 = "#0E2239"
    BORDER = "#21405F"
    TEXT = "#DCE7F3"
    MUTED = "#7E9AB6"
    ACCENT = "#4DEBD1"
    ACCENT_2 = "#14C8B1"
    ERROR = "#FF6B7A"

    def __init__(self, on_login_success=None):
        super().__init__()
        self.auth = AuthService()
        self.on_login_success = on_login_success
        self.selected_mode = "DEMO"
        self.show_password = False
        self.quick_rows = []

        self.title("SDA System - Smart Data Analysis v3.0")
        self.geometry("760x900")
        self.minsize(700, 780)
        self.configure(fg_color=self.BG)
        self.protocol("WM_DELETE_WINDOW", self.destroy)

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self._build_ui()
        self._refresh_quick_login()

    def _build_ui(self):
        outer = ctk.CTkFrame(self, fg_color=self.BG, border_width=1, border_color=self.BORDER, corner_radius=18)
        outer.pack(fill="both", expand=True, padx=12, pady=12)

        header = ctk.CTkFrame(outer, fg_color=self.PANEL, border_width=1, border_color=self.BORDER, corner_radius=14, height=150)
        header.pack(fill="x", padx=28, pady=(24, 10))
        header.pack_propagate(False)

        ctk.CTkLabel(header, text="🔐", font=ctk.CTkFont(size=48)).pack(pady=(8, 0))
        ctk.CTkLabel(header, text="SDA System", font=ctk.CTkFont(size=29, weight="bold"), text_color=self.ACCENT).pack()
        ctk.CTkLabel(header, text="Smart Data Analysis v3.0 | 10 Roles", font=ctk.CTkFont(size=13), text_color="#7FA3C3").pack(pady=(1, 8))

        ctk.CTkLabel(outer, text="⚡ ĐĂNG NHẬP NHANH", height=38, fg_color="#102F48", corner_radius=9, text_color=self.ACCENT, font=ctk.CTkFont(size=15, weight="bold")).pack(fill="x", padx=28, pady=(4, 8))

        mode_bar = ctk.CTkFrame(outer, fg_color="transparent", height=42)
        mode_bar.pack(fill="x", padx=28, pady=(0, 7))

        self.demo_btn = ctk.CTkButton(mode_bar, text="DEMO", command=lambda: self.set_mode("DEMO"), height=34, corner_radius=8)
        self.demo_btn.pack(side="left", fill="x", expand=True, padx=(0, 5))

        self.official_btn = ctk.CTkButton(mode_bar, text="CHÍNH THỨC", command=lambda: self.set_mode("OFFICIAL"), height=34, corner_radius=8)
        self.official_btn.pack(side="left", fill="x", expand=True, padx=(5, 0))

        self.quick_frame = ctk.CTkScrollableFrame(outer, height=285, fg_color=self.PANEL_2, border_width=1, border_color=self.BORDER, corner_radius=10, label_text="10 tài khoản / vai trò", label_font=ctk.CTkFont(size=12, weight="bold"), label_text_color="#8FB0CA")
        self.quick_frame.pack(fill="x", padx=28, pady=(0, 5))

        divider = ctk.CTkFrame(outer, fg_color="transparent", height=28)
        divider.pack(fill="x", padx=28, pady=1)
        ctk.CTkLabel(divider, text="──────────── hoặc ────────────", text_color="#55708A", font=ctk.CTkFont(size=12)).pack(expand=True)

        form = ctk.CTkFrame(outer, fg_color=self.PANEL, border_width=1, border_color=self.BORDER, corner_radius=12)
        form.pack(fill="x", padx=28, pady=(2, 12))

        ctk.CTkLabel(form, text="👤 Tên đăng nhập", font=ctk.CTkFont(size=13, weight="bold"), text_color=self.TEXT, anchor="w").pack(fill="x", padx=18, pady=(14, 5))
        self.username_entry = ctk.CTkEntry(form, height=42, placeholder_text="Nhập tên đăng nhập...", fg_color="#172F49", border_color=self.BORDER)
        self.username_entry.pack(fill="x", padx=18, pady=(0, 9))

        ctk.CTkLabel(form, text="🔑 Mật khẩu", font=ctk.CTkFont(size=13, weight="bold"), text_color=self.TEXT, anchor="w").pack(fill="x", padx=18, pady=(2, 5))
        self.password_entry = ctk.CTkEntry(form, height=42, show="•", placeholder_text="Nhập mật khẩu...", fg_color="#172F49", border_color=self.BORDER)
        self.password_entry.pack(fill="x", padx=18, pady=(0, 5))

        show_row = ctk.CTkFrame(form, fg_color="transparent", height=30)
        show_row.pack(fill="x", padx=18)
        self.show_var = ctk.BooleanVar(value=False)
        ctk.CTkCheckBox(show_row, text="Hiển thị mật khẩu", variable=self.show_var, command=self.toggle_password, font=ctk.CTkFont(size=11), text_color=self.MUTED).pack(side="left")

        self.status_label = ctk.CTkLabel(form, text="", text_color=self.ERROR, font=ctk.CTkFont(size=12, weight="bold"), wraplength=650)
        self.status_label.pack(fill="x", padx=18, pady=(2, 2))

        self.login_btn = ctk.CTkButton(form, text="🚀 ĐĂNG NHẬP", height=46, corner_radius=9, fg_color=self.ACCENT_2, hover_color="#0EAF9C", text_color="#062026", font=ctk.CTkFont(size=15, weight="bold"), command=self.login)
        self.login_btn.pack(fill="x", padx=18, pady=(3, 15))

        ctk.CTkLabel(outer, text="© 2026 SDA System | Version 3.0 | Role-Based Access Control", text_color="#506B84", font=ctk.CTkFont(size=10)).pack(pady=(0, 12))

        self.bind("<Return>", lambda _event: self.login())

    def set_mode(self, mode):
        self.selected_mode = mode
        self._refresh_quick_login()

    def _refresh_quick_login(self):
        for widget in self.quick_frame.winfo_children():
            widget.destroy()

        headers = ["#", "USER", "ROLE", "LEVEL", "MODE", "ACTION"]
        widths = [34, 155, 150, 55, 70, 95]

        for col, (header, width) in enumerate(zip(headers, widths)):
            ctk.CTkLabel(self.quick_frame, text=header, width=width, height=28, text_color=self.ACCENT, font=ctk.CTkFont(size=10, weight="bold")).grid(row=0, column=col, padx=2, pady=1, sticky="ew")

        accounts = [ACCOUNTS[r["username"]] if self.selected_mode == "DEMO" else ACCOUNTS[r["official_username"]] for r in ROLE_DEFINITIONS]

        for index, account in enumerate(accounts, start=1):
            row = index
            ctk.CTkLabel(self.quick_frame, text=str(index), width=34, text_color=self.MUTED).grid(row=row, column=0, padx=2, pady=2)
            ctk.CTkLabel(self.quick_frame, text=f'{account["icon"]}  {account["username"]}', width=155, anchor="w", text_color=self.TEXT).grid(row=row, column=1, padx=2, pady=2, sticky="ew")
            ctk.CTkLabel(self.quick_frame, text=account["display_role"], width=150, anchor="w", text_color="#B9C9DA").grid(row=row, column=2, padx=2, pady=2, sticky="ew")
            ctk.CTkLabel(self.quick_frame, text=str(account["level"]), width=55, text_color=account["color"], font=ctk.CTkFont(size=11, weight="bold")).grid(row=row, column=3, padx=2, pady=2)
            ctk.CTkLabel(self.quick_frame, text=account["mode"], width=70, text_color="#62E7D1" if account["mode"] == "DEMO" else "#F6C85F", font=ctk.CTkFont(size=9, weight="bold")).grid(row=row, column=4, padx=2, pady=2)
            ctk.CTkButton(self.quick_frame, text="Đăng nhập", width=95, height=27, corner_radius=7, fg_color="#19C9B0", hover_color="#0FAF9B", text_color="#062026", font=ctk.CTkFont(size=9, weight="bold"), command=lambda a=account: self.quick_login(a)).grid(row=row, column=5, padx=2, pady=2)

        self._update_mode_buttons()

    def _update_mode_buttons(self):
        if self.selected_mode == "DEMO":
            self.demo_btn.configure(fg_color=self.ACCENT_2, text_color="#062026")
            self.official_btn.configure(fg_color="#17364F", text_color=self.TEXT)
        else:
            self.demo_btn.configure(fg_color="#17364F", text_color=self.TEXT)
            self.official_btn.configure(fg_color="#D9A72D", text_color="#14202A")

    def quick_login(self, account):
        if account["mode"] == "DEMO":
            password = f'{account["username"].removeprefix("demo_")}@Demo123'
        else:
            password = f'{account["username"]}@Official123'

        self.username_entry.delete(0, "end")
        self.username_entry.insert(0, account["username"])
        self.password_entry.delete(0, "end")
        self.password_entry.insert(0, password)
        self.status_label.configure(text=f'Đã chọn {account["display_role"]} / Level {account["level"]}', text_color=self.ACCENT)
        self.after(80, self.login)

    def toggle_password(self):
        self.password_entry.configure(show="" if self.show_var.get() else "•")

    def login(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get()

        session, message = self.auth.login(username, password)

        if not session:
            self.status_label.configure(text=message, text_color=self.ERROR)
            return

        self.status_label.configure(text=f"✓ {message} | {session.display_role} / Level {session.level}", text_color=self.ACCENT)
        self.withdraw()

        if self.on_login_success:
            self.on_login_success(session)
        else:
            self._open_dashboard(session)

    def _open_dashboard(self, session):
        dashboard = Dashboard(session, on_logout=self._back_to_login)
        self.dashboard = dashboard
        dashboard.mainloop()

    def _back_to_login(self):
        self.deiconify()
        self.status_label.configure(text="Đã đăng xuất. Vui lòng đăng nhập lại.", text_color=self.MUTED)