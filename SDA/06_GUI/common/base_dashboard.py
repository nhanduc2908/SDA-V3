from abc import ABC, abstractmethod
import tkinter as tk
from tkinter import ttk
from .widgets.status_bar import StatusBar
from connectors.connection_manager import ConnectionManager

class BaseDashboard(ABC):
    def __init__(self, root, user_data, config):
        self.root = root
        self.user = user_data
        self.role = user_data['role']
        self.config = config
        
        # Khởi tạo connection manager
        self.connection_manager = ConnectionManager(config)
        
        self.setup_ui()
        self.setup_bindings()
    
    def setup_ui(self):
        """Thiết lập giao diện cơ bản"""
        # Container chính
        self.main_container = ttk.Frame(self.root)
        self.main_container.pack(fill=tk.BOTH, expand=True)
        
        # Header
        self.create_header()
        
        # Body (sidebar + workspace)
        self.body_container = ttk.Frame(self.main_container)
        self.body_container.pack(fill=tk.BOTH, expand=True)
        
        # Sidebar
        self.sidebar_frame = ttk.Frame(self.body_container, width=220)
        self.sidebar_frame.pack(side=tk.LEFT, fill=tk.Y)
        self.create_sidebar()
        
        # Workspace
        self.workspace_frame = ttk.Frame(self.body_container)
        self.workspace_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        self.create_workspace()
        
        # Toolbar
        self.toolbar_frame = ttk.Frame(self.workspace_frame, height=45)
        self.toolbar_frame.pack(fill=tk.X)
        self.create_toolbar()
        
        # Content area
        self.content_frame = ttk.Frame(self.workspace_frame)
        self.content_frame.pack(fill=tk.BOTH, expand=True)
        self.create_content()
        
        # Status Bar
        self.status_bar = StatusBar(self.main_container, self.connection_manager)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Lưu status bar để có thể cập nhật từ các module khác
        self.root.status_bar = self.status_bar
    
    def create_header(self):
        """Tạo header chung"""
        header = ttk.Frame(self.main_container, height=60)
        header.pack(fill=tk.X)
        
        # Logo và tiêu đề
        title = ttk.Label(
            header,
            text=f"📊 {self.config.get('app_name', 'System')} - {self.role.replace('_', ' ').title()}",
            font=('Arial', 14, 'bold')
        )
        title.pack(side=tk.LEFT, padx=20, pady=10)
        
        # Thông tin user
        user_frame = ttk.Frame(header)
        user_frame.pack(side=tk.RIGHT, padx=20, pady=10)
        
        user_info = ttk.Label(
            user_frame,
            text=f"👤 {self.user['username']} | Level {self.user.get('level', 0)}",
            font=('Arial', 10)
        )
        user_info.pack(side=tk.LEFT)
        
        logout_btn = ttk.Button(
            user_frame,
            text="🚪 Logout",
            command=self.logout,
            width=10
        )
        logout_btn.pack(side=tk.LEFT, padx=10)
    
    @abstractmethod
    def create_sidebar(self):
        pass
    
    @abstractmethod
    def create_toolbar(self):
        pass
    
    @abstractmethod
    def create_workspace(self):
        pass
    
    def create_content(self):
        pass
    
    def setup_bindings(self):
        self.root.bind('<Control-q>', lambda e: self.logout())
        self.root.bind('<Control-s>', lambda e: self.show_connection_details())
    
    def show_connection_details(self):
        """Hiển thị chi tiết kết nối"""
        if hasattr(self, 'status_bar'):
            self.status_bar.show_connection_details()
    
    def logout(self):
        """Đăng xuất và dừng monitoring"""
        if hasattr(self, 'connection_manager'):
            self.connection_manager.stop_monitoring()
        self.root.destroy()
