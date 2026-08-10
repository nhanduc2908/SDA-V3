import tkinter as tk
from tkinter import ttk
from common.base_dashboard import BaseDashboard

class DashboardDashboardDashboardDashboardDashboardDashboardDashboardDashboardDashboard(BaseDashboard):
    def create_sidebar(self):
        """Sidebar cho DashboardDashboardDashboardDashboardDashboardDashboardDashboardDashboardDashboard"""
        sidebar_title = ttk.Label(
            self.sidebar_frame,
            text="📋 DashboardDashboardDashboardDashboardDashboardDashboardDashboardDashboardDashboard",
            font=('Arial', 12, 'bold')
        )
        sidebar_title.pack(pady=20)
        
        menu_items = [
            ("📊 Dashboard", self.show_dashboard),
            ("📝 Tasks", self.show_tasks),
            ("⚙️ Settings", self.show_settings)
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
        """Toolbar cho DashboardDashboardDashboardDashboardDashboardDashboardDashboardDashboardDashboard"""
        actions = [
            ("🔄 Refresh", self.refresh),
            ("📤 Export", self.export)
        ]
        
        for text, command in actions:
            btn = ttk.Button(
                self.toolbar_frame,
                text=text,
                command=command
            )
            btn.pack(side=tk.LEFT, padx=5, pady=5)
    
    def create_workspace(self):
        """Workspace cho DashboardDashboardDashboardDashboardDashboardDashboardDashboardDashboardDashboard"""
        title = ttk.Label(
            self.content_frame,
            text="🏠 DashboardDashboardDashboardDashboardDashboardDashboardDashboardDashboardDashboard Dashboard",
            font=('Arial', 16, 'bold')
        )
        title.pack(pady=20)
        
        label = ttk.Label(
            self.content_frame,
            text="Đây là dashboard cho DashboardDashboardDashboardDashboardDashboardDashboardDashboardDashboardDashboard",
            font=('Arial', 12)
        )
        label.pack(pady=10)
    
    def show_dashboard(self):
        self.status_bar.update_status_message("📊 Đang mở Dashboard...")
    
    def show_tasks(self):
        self.status_bar.update_status_message("📝 Đang mở Tasks...")
    
    def show_settings(self):
        self.status_bar.update_status_message("⚙️ Đang mở Settings...")
    
    def refresh(self):
        self.status_bar.update_status_message("🔄 Đang làm mới...")
    
    def export(self):
        self.status_bar.update_status_message("📤 Đang export dữ liệu...")
