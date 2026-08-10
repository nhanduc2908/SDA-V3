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
        self.connection_manager = ConnectionManager(config)
        self.setup_ui()
        self.setup_bindings()
    
    def setup_ui(self):
        self.main_container = ttk.Frame(self.root)
        self.main_container.pack(fill=tk.BOTH, expand=True)
        self.create_header()
        
        self.body_container = ttk.Frame(self.main_container)
        self.body_container.pack(fill=tk.BOTH, expand=True)
        
        self.sidebar_frame = ttk.Frame(self.body_container, width=220)
        self.sidebar_frame.pack(side=tk.LEFT, fill=tk.Y)
        self.create_sidebar()
        
        self.workspace_frame = ttk.Frame(self.body_container)
        self.workspace_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        self.create_workspace()
        
        self.toolbar_frame = ttk.Frame(self.workspace_frame, height=45)
        self.toolbar_frame.pack(fill=tk.X)
        self.create_toolbar()
        
        self.content_frame = ttk.Frame(self.workspace_frame)
        self.content_frame.pack(fill=tk.BOTH, expand=True)
        self.create_content()
        
        self.status_bar = StatusBar(self.main_container, self.connection_manager)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        self.root.status_bar = self.status_bar
    
    def create_header(self):
        header = ttk.Frame(self.main_container, height=60)
        header.pack(fill=tk.X)
        
        title = ttk.Label(header, text=f"Dashboard - {self.role.replace('_', ' ').title()}", 
                         font=('Arial', 14, 'bold'))
        title.pack(side=tk.LEFT, padx=20, pady=10)
        
        user_frame = ttk.Frame(header)
        user_frame.pack(side=tk.RIGHT, padx=20, pady=10)
        
        user_info = ttk.Label(user_frame, text=f"User: {self.user['username']} | Level {self.user.get('level', 0)}",
                             font=('Arial', 10))
        user_info.pack(side=tk.LEFT)
        
        logout_btn = ttk.Button(user_frame, text="Logout", command=self.logout, width=10)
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
        if hasattr(self, 'status_bar'):
            self.status_bar.show_connection_details()
    
    def logout(self):
        if hasattr(self, 'connection_manager'):
            self.connection_manager.stop_monitoring()
        self.root.destroy()
