import tkinter as tk
from tkinter import ttk
from common.base_dashboard import BaseDashboard

class SuperAdminDashboard(BaseDashboard):
    def create_sidebar(self):
        """Sidebar cho Super Admin"""
        sidebar_title = ttk.Label(
            self.sidebar_frame,
            text="🔧 QUẢN TRỊ",
            font=('Arial', 12, 'bold')
        )
        sidebar_title.pack(pady=20)
        
        menu_items = [
            ("👤 Quản lý User", self.show_users),
            ("🔐 Phân quyền", self.show_roles),
            ("📊 Hệ thống", self.show_system),
            ("📝 Logs", self.show_logs),
            ("💾 Backup", self.show_backup),
            ("⚙️ Cài đặt", self.show_settings)
        ]
        
        for text, command in menu_items:
            btn = ttk.Button(
                self.sidebar_frame,
                text=text,
                command=command,
                width=20
            )
            btn.pack(pady=3, padx=10)
    
    def create_toolbar(self):
        """Toolbar cho Super Admin"""
        actions = [
            ("➕ Thêm User", self.add_user),
            ("🔄 Refresh", self.refresh),
            ("💾 Backup", self.backup)
        ]
        
        for text, command in actions:
            btn = ttk.Button(
                self.toolbar_frame,
                text=text,
                command=command
            )
            btn.pack(side=tk.LEFT, padx=5, pady=5)
    
    def create_workspace(self):
        """Workspace cho Super Admin"""
        # Tiêu đề
        title = ttk.Label(
            self.content_frame,
            text="🏠 Tổng quan hệ thống",
            font=('Arial', 16, 'bold')
        )
        title.pack(pady=20)
        
        # Thông tin hệ thống
        info_frame = ttk.Frame(self.content_frame)
        info_frame.pack(pady=10)
        
        stats = [
            ("👥 Người dùng", "10"),
            ("📊 Vai trò", "10"),
            ("🖥️ Hệ thống", "Online"),
            ("📈 Logs", "1,234")
        ]
        
        for i, (label, value) in enumerate(stats):
            frame = ttk.Frame(info_frame, relief=tk.RAISED, borderwidth=2)
            frame.grid(row=i//2, column=i%2, padx=20, pady=10, sticky='nsew')
            
            ttk.Label(frame, text=label, font=('Arial', 11)).pack(pady=5)
            ttk.Label(frame, text=value, font=('Arial', 18, 'bold')).pack(pady=5)
    
    def show_users(self):
        self.status_bar.update_status_message("👤 Đang mở quản lý User...")
    
    def show_roles(self):
        self.status_bar.update_status_message("🔐 Đang mở quản lý phân quyền...")
    
    def show_system(self):
        self.status_bar.update_status_message("📊 Đang mở thông tin hệ thống...")
    
    def show_logs(self):
        self.status_bar.update_status_message("📝 Đang mở Logs...")
    
    def show_backup(self):
        self.status_bar.update_status_message("💾 Đang mở Backup...")
    
    def show_settings(self):
        self.status_bar.update_status_message("⚙️ Đang mở Cài đặt...")
    
    def add_user(self):
        self.status_bar.update_status_message("➕ Mở form thêm User...")
    
    def refresh(self):
        self.status_bar.update_status_message("🔄 Đang làm mới...")
    
    def backup(self):
        self.status_bar.update_status_message("💾 Đang backup dữ liệu...")
