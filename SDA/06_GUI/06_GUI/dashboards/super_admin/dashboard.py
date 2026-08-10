import tkinter as tk
from tkinter import ttk
from common.base_dashboard import BaseDashboard

class SuperAdminDashboard(BaseDashboard):
    def create_sidebar(self):
        title = ttk.Label(self.sidebar_frame, text="ADMIN", font=('Arial', 12, 'bold'))
        title.pack(pady=20)
        
        items = [
            ("Users", self.show_users),
            ("Roles", self.show_roles),
            ("System", self.show_system),
            ("Logs", self.show_logs),
            ("Backup", self.show_backup),
            ("Settings", self.show_settings)
        ]
        
        for text, command in items:
            btn = ttk.Button(self.sidebar_frame, text=text, command=command, width=20)
            btn.pack(pady=3, padx=10)
    
    def create_toolbar(self):
        actions = [("Add User", self.add_user), ("Refresh", self.refresh), ("Backup", self.backup)]
        for text, command in actions:
            btn = ttk.Button(self.toolbar_frame, text=text, command=command)
            btn.pack(side=tk.LEFT, padx=5, pady=5)
    
    def create_workspace(self):
        title = ttk.Label(self.content_frame, text="System Overview", font=('Arial', 16, 'bold'))
        title.pack(pady=20)
        
        info_frame = ttk.Frame(self.content_frame)
        info_frame.pack(pady=10)
        
        stats = [("Users", "10"), ("Roles", "10"), ("System", "Online"), ("Logs", "1,234")]
        
        for i, (label, value) in enumerate(stats):
            frame = ttk.Frame(info_frame, relief=tk.RAISED, borderwidth=2)
            frame.grid(row=i//2, column=i%2, padx=20, pady=10, sticky='nsew')
            ttk.Label(frame, text=label, font=('Arial', 11)).pack(pady=5)
            ttk.Label(frame, text=value, font=('Arial', 18, 'bold')).pack(pady=5)
    
    def show_users(self):
        self.status_bar.update_status_message("Opening User Management...")
    def show_roles(self):
        self.status_bar.update_status_message("Opening Role Management...")
    def show_system(self):
        self.status_bar.update_status_message("Opening System Info...")
    def show_logs(self):
        self.status_bar.update_status_message("Opening Logs...")
    def show_backup(self):
        self.status_bar.update_status_message("Opening Backup...")
    def show_settings(self):
        self.status_bar.update_status_message("Opening Settings...")
    def add_user(self):
        self.status_bar.update_status_message("Adding User...")
    def refresh(self):
        self.status_bar.update_status_message("Refreshing...")
    def backup(self):
        self.status_bar.update_status_message("Backing up...")
