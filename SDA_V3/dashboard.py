"""
SDA Dashboard - Kết nối 43 hệ thống
"""

import customtkinter as ctk
from systems_config import SYSTEMS_43, CATEGORY_NAMES, get_systems_by_category, get_system_count

class Dashboard(ctk.CTk):
    def __init__(self, session, on_logout=None):
        super().__init__()
        self.session = session
        self.on_logout = on_logout
        self.title("SDA System - Dashboard (43 Systems)")
        self.geometry("1280x780")
        self.minsize(1100, 700)
        self.configure(fg_color="#081A2F")
        self.protocol("WM_DELETE_WINDOW", self.logout)
        self._build()

    def _build(self):
        # HEADER
        header = ctk.CTkFrame(self, fg_color="#0E2742", border_width=1, border_color="#1D3D5C")
        header.pack(fill="x", padx=20, pady=(20, 10))

        ctk.CTkLabel(header, text="SDA SYSTEM", font=ctk.CTkFont(size=28, weight="bold"), text_color="#4DEBD1").pack(side="left", padx=20, pady=16)

        info_text = f"{self.session.username}  •  {self.session.display_role}  •  LEVEL {self.session.level}  •  {self.session.mode}"
        ctk.CTkLabel(header, text=info_text, font=ctk.CTkFont(size=14, weight="bold"), text_color="#B9C9DA").pack(side="left", padx=15)

        ctk.CTkLabel(header, text=f"📊 {get_system_count()} SYSTEMS", font=ctk.CTkFont(size=14, weight="bold"), text_color="#4DEBD1").pack(side="left", padx=15)

        ctk.CTkButton(header, text="Đăng xuất", width=110, command=self.logout, fg_color="#17364F", hover_color="#244D6D").pack(side="right", padx=16)

        # MAIN CONTENT - TABS
        self.tab_view = ctk.CTkTabview(self, fg_color="#0A1F35", segmented_button_fg_color="#102742", segmented_button_selected_color="#1D4568", text_color="#DCE7F3", segmented_button_selected_hover_color="#1D4568")
        self.tab_view.pack(fill="both", expand=True, padx=20, pady=(5, 15))

        # Tạo tab cho từng danh mục
        categories = {
            "Core": "🏗️ Core",
            "Interface": "🖥️ Interface", 
            "Security": "🛡️ Security",
            "Data": "📊 Data",
            "Document": "📂 Document",
            "Workflow": "🔄 Workflow",
            "Monitoring": "📡 Monitoring",
            "Integration": "🔌 Integration",
            "Admin": "🛠️ Admin",
            "Support": "🧪 Support"
        }

        self.tabs = {}
        for cat_key, cat_name in categories.items():
            tab = self.tab_view.add(cat_name)
            self.tabs[cat_key] = tab
            self._build_category_tab(tab, cat_key)

        # Tab tổng hợp
        all_tab = self.tab_view.add("📊 Tất cả")
        self._build_all_tab(all_tab)

        # FOOTER
        ctk.CTkLabel(self, text="SDA System v3.0 | 43 Systems | Role-Based Access Control", text_color="#506B84", font=ctk.CTkFont(size=11)).pack(pady=(0, 12))

    def _build_category_tab(self, parent, category):
        """Xây dựng tab cho một danh mục"""
        systems = get_systems_by_category(category)
        
        # Header
        cat_name = CATEGORY_NAMES.get(category, category)
        ctk.CTkLabel(parent, text=f"{cat_name} ({len(systems)} systems)", font=ctk.CTkFont(size=18, weight="bold"), text_color="#4DEBD1").pack(anchor="w", padx=15, pady=(12, 8))

        # Grid systems
        body = ctk.CTkFrame(parent, fg_color="transparent")
        body.pack(fill="both", expand=True, padx=10, pady=5)

        row = 0
        col = 0
        for code, info in systems.items():
            # Kiểm tra quyền
            if not self.session.has_permission(code.lower()) and code not in ["DASHBOARD"]:
                if self.session.level < 5:
                    continue

            card = ctk.CTkButton(
                body,
                text=f"{info['icon']}\n{info['name']}",
                font=ctk.CTkFont(size=14, weight="bold"),
                height=120,
                corner_radius=12,
                fg_color="#102B46",
                hover_color="#173C5D",
                border_width=1,
                border_color="#1C4567",
                command=lambda c=code: self.open_system(c)
            )
            card.grid(row=row, column=col, sticky="nsew", padx=8, pady=8)

            # Tooltip
            ctk.CTkLabel(body, text=info["description"], font=ctk.CTkFont(size=9), text_color="#7E9AB6").grid(row=row+1, column=col, padx=8, pady=(0, 5))

            col += 1
            if col == 4:
                col = 0
                row += 2

        for c in range(4):
            body.grid_columnconfigure(c, weight=1)

    def _build_all_tab(self, parent):
        """Xây dựng tab tổng hợp tất cả hệ thống"""
        ctk.CTkLabel(parent, text=f"📊 TỔNG HỢP 43 HỆ THỐNG SDA", font=ctk.CTkFont(size=20, weight="bold"), text_color="#4DEBD1").pack(pady=(15, 10))

        # Bảng thống kê
        stats_frame = ctk.CTkFrame(parent, fg_color="#0E2239", border_width=1, border_color="#1D3D5C", corner_radius=10)
        stats_frame.pack(fill="x", padx=15, pady=10)

        row = 0
        col = 0
        for cat, name in CATEGORY_NAMES.items():
            count = len(get_systems_by_category(cat))
            card = ctk.CTkFrame(stats_frame, fg_color="#102742", corner_radius=8)
            card.grid(row=row, column=col, padx=8, pady=8, sticky="nsew")

            ctk.CTkLabel(card, text=name, font=ctk.CTkFont(size=13, weight="bold"), text_color="#B9C9DA").pack(pady=(8, 2))
            ctk.CTkLabel(card, text=str(count), font=ctk.CTkFont(size=24, weight="bold"), text_color="#4DEBD1").pack(pady=(2, 8))

            col += 1
            if col == 5:
                col = 0
                row += 1

        for c in range(5):
            stats_frame.grid_columnconfigure(c, weight=1)

        # Danh sách tất cả
        ctk.CTkLabel(parent, text="📋 DANH SÁCH HỆ THỐNG", font=ctk.CTkFont(size=16, weight="bold"), text_color="#B9C9DA").pack(anchor="w", padx=15, pady=(15, 5))

        list_frame = ctk.CTkScrollableFrame(parent, fg_color="#0E2239", border_width=1, border_color="#1D3D5C", corner_radius=10, height=250)
        list_frame.pack(fill="both", expand=True, padx=15, pady=5)

        for code, info in SYSTEMS_43.items():
            btn = ctk.CTkButton(
                list_frame,
                text=f"{info['icon']} {code} - {info['name']}",
                font=ctk.CTkFont(size=13),
                height=32,
                corner_radius=6,
                fg_color="transparent",
                hover_color="#173C5D",
                anchor="w",
                command=lambda c=code: self.open_system(c)
            )
            btn.pack(fill="x", padx=5, pady=2)

    def open_system(self, code):
        """Mở một hệ thống"""
        info = SYSTEMS_43.get(code, {})
        if not info:
            return

        dialog = ctk.CTkToplevel(self)
        dialog.title(f"SDA - {info['name']}")
        dialog.geometry("520x280")
        dialog.configure(fg_color="#0B2037")
        dialog.transient(self)

        # Icon
        ctk.CTkLabel(dialog, text=info["icon"], font=ctk.CTkFont(size=48)).pack(pady=(30, 5))

        # Tên
        ctk.CTkLabel(dialog, text=info["name"], font=ctk.CTkFont(size=22, weight="bold"), text_color="#4DEBD1").pack()

        # Mã
        ctk.CTkLabel(dialog, text=f"Mã: {code}", font=ctk.CTkFont(size=14), text_color="#7E9AB6").pack()

        # Danh mục
        ctk.CTkLabel(dialog, text=f"Danh mục: {CATEGORY_NAMES.get(info['category'], info['category'])}", font=ctk.CTkFont(size=13), text_color="#B9C9DA").pack()

        # Mô tả
        ctk.CTkLabel(dialog, text=info["description"], font=ctk.CTkFont(size=13), text_color="#B9C9DA", wraplength=450).pack(pady=(10, 5))

        # Thông tin quyền
        has_perm = self.session.has_permission(code.lower())
        perm_text = "✅ Có quyền truy cập" if has_perm else "⚠️ Không có quyền truy cập"
        perm_color = "#4DEBD1" if has_perm else "#FF6B7A"
        ctk.CTkLabel(dialog, text=perm_text, font=ctk.CTkFont(size=12, weight="bold"), text_color=perm_color).pack(pady=5)

        # Nút mở
        ctk.CTkButton(
            dialog,
            text="🚀 Mở hệ thống",
            width=160,
            command=lambda: self.launch_system(code),
            fg_color="#19C9B0",
            hover_color="#0FAF9B",
            text_color="#062026",
            font=ctk.CTkFont(size=13, weight="bold")
        ).pack(pady=12)

        ctk.CTkButton(dialog, text="Đóng", width=100, command=dialog.destroy, fg_color="#17364F", hover_color="#244D6D").pack(pady=5)

    def launch_system(self, code):
        """Khởi chạy hệ thống"""
        info = SYSTEMS_43.get(code, {})
        # Hiển thị thông báo đang mở
        dialog = ctk.CTkToplevel(self)
        dialog.title("SDA System Launcher")
        dialog.geometry("400x150")
        dialog.configure(fg_color="#0B2037")
        dialog.transient(self)

        ctk.CTkLabel(dialog, text=f"🚀 Đang mở {info.get('name', code)}...", font=ctk.CTkFont(size=18, weight="bold"), text_color="#4DEBD1").pack(pady=(40, 10))
        ctk.CTkLabel(dialog, text=f"Mã: {code} | Path: {info.get('path', 'N/A')}", text_color="#7E9AB6").pack()

        # Tự động đóng sau 2 giây
        dialog.after(2000, dialog.destroy)

    def logout(self):
        self.destroy()
        if self.on_logout:
            self.on_logout()