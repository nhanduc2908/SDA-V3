import tkinter as tk
from tkinter import ttk
from datetime import datetime
import threading
import time

class StatusBar(ttk.Frame):
    """Thanh trạng thái hiển thị kết nối và thông tin hệ thống"""
    
    def __init__(self, parent, connection_manager=None):
        super().__init__(parent)
        self.connection_manager = connection_manager
        self.status_items = {}
        self.setup_ui()
        self.start_monitoring()
    
    def setup_ui(self):
        """Thiết lập giao diện status bar"""
        self.configure(style='StatusBar.TFrame')
        
        # Chia thành 3 phần
        self.left_frame = ttk.Frame(self)
        self.left_frame.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        self.center_frame = ttk.Frame(self)
        self.center_frame.pack(side=tk.LEFT, fill=tk.X)
        
        self.right_frame = ttk.Frame(self)
        self.right_frame.pack(side=tk.RIGHT, fill=tk.X)
        
        # Phần bên trái - Thông tin kết nối
        self.connection_label = ttk.Label(
            self.left_frame,
            text="🔌 Kết nối: ",
            font=('Arial', 9)
        )
        self.connection_label.pack(side=tk.LEFT, padx=5)
        
        # Các indicator kết nối
        self.indicators_frame = ttk.Frame(self.left_frame)
        self.indicators_frame.pack(side=tk.LEFT, padx=5)
        
        # Phần giữa - Trạng thái hệ thống
        self.status_label = ttk.Label(
            self.center_frame,
            text="✅ Hệ thống hoạt động",
            font=('Arial', 9)
        )
        self.status_label.pack(padx=10)
        
        # Phần bên phải - Thông tin thời gian
        self.time_label = ttk.Label(
            self.right_frame,
            text="",
            font=('Arial', 9)
        )
        self.time_label.pack(side=tk.RIGHT, padx=10)
        
        # Tạo các indicator cho từng kết nối
        self.create_connection_indicators()
        
        # Cập nhật thời gian
        self.update_time()
    
    def create_connection_indicators(self):
        """Tạo các indicator hiển thị trạng thái kết nối"""
        connections = [
            ('database', '📊 DB', '#95a5a6'),
            ('api', '🌐 API', '#95a5a6'),
            ('service', '⚙️ SVC', '#95a5a6'),
            ('network', '📡 NET', '#95a5a6')
        ]
        
        for conn_id, name, color in connections:
            frame = ttk.Frame(self.indicators_frame)
            frame.pack(side=tk.LEFT, padx=3)
            
            # Indicator circle
            canvas = tk.Canvas(frame, width=12, height=12, highlightthickness=0)
            canvas.pack(side=tk.LEFT)
            circle = canvas.create_oval(2, 2, 10, 10, fill=color, outline=color)
            
            # Label
            label = ttk.Label(frame, text=name, font=('Arial', 8))
            label.pack(side=tk.LEFT, padx=2)
            
            self.status_items[conn_id] = {
                'canvas': canvas,
                'circle': circle,
                'frame': frame,
                'label': label,
                'status': 'unknown',
                'color': color
            }
    
    def update_connection_status(self, conn_id, status, message=None):
        """Cập nhật trạng thái kết nối"""
        if conn_id in self.status_items:
            item = self.status_items[conn_id]
            
            colors = {
                'connected': '#27ae60',
                'connecting': '#f39c12',
                'disconnected': '#e74c3c',
                'error': '#c0392b',
                'unknown': '#95a5a6'
            }
            
            color = colors.get(status, '#95a5a6')
            item['canvas'].itemconfig(item['circle'], fill=color, outline=color)
            item['status'] = status
    
    def update_status_message(self, message):
        """Cập nhật thông báo trạng thái"""
        self.status_label.configure(text=message)
    
    def update_time(self):
        """Cập nhật thời gian hiện tại"""
        now = datetime.now()
        time_str = now.strftime("%H:%M:%S - %d/%m/%Y")
        self.time_label.configure(text=f"🕐 {time_str}")
        self.after(1000, self.update_time)
    
    def start_monitoring(self):
        """Bắt đầu giám sát kết nối"""
        if self.connection_manager:
            self.monitor_connections()
    
    def monitor_connections(self):
        """Giám sát tất cả kết nối định kỳ"""
        if self.connection_manager:
            statuses = self.connection_manager.get_all_status()
            for conn_id, status in statuses.items():
                self.update_connection_status(conn_id, status.get('status', 'unknown'))
            
            # Cập nhật thông báo tổng thể
            connected = sum(1 for s in statuses.values() if s.get('status') == 'connected')
            total = len(statuses)
            if connected == total and total > 0:
                self.update_status_message(f"✅ Tất cả {total} kết nối hoạt động")
            elif connected > 0:
                self.update_status_message(f"⚠️ {connected}/{total} kết nối hoạt động")
            else:
                self.update_status_message("❌ Mất kết nối!")
        
        self.after(5000, self.monitor_connections)
    
    def show_connection_details(self, event=None):
        """Hiển thị chi tiết kết nối"""
        if not self.connection_manager:
            return
            
        details_window = tk.Toplevel(self)
        details_window.title("📊 Chi tiết kết nối")
        details_window.geometry("550x400")
        details_window.transient(self.winfo_toplevel())
        details_window.grab_set()
        
        # Treeview
        tree_frame = ttk.Frame(details_window)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        tree = ttk.Treeview(
            tree_frame,
            columns=('Status', 'Details'),
            show='tree headings',
            height=15
        )
        tree.heading('#0', text='Kết nối')
        tree.heading('Status', text='Trạng thái')
        tree.heading('Details', text='Chi tiết')
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=tree.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        tree.configure(yscrollcommand=scrollbar.set)
        
        # Lấy dữ liệu
        details = self.connection_manager.get_details()
        statuses = self.connection_manager.get_all_status()
        
        status_icons = {
            'connected': '✅',
            'connecting': '🔄',
            'disconnected': '❌',
            'error': '⚠️',
            'unknown': '❓'
        }
        
        for conn_id, info in details.items():
            status = statuses.get(conn_id, {}).get('status', 'unknown')
            icon = status_icons.get(status, '❓')
            tree.insert('', 'end', text=info.get('name', conn_id), 
                       values=(f"{icon} {status.upper()}", info.get('details', '')))
        
        # Button close
        close_btn = ttk.Button(
            details_window,
            text="Đóng",
            command=details_window.destroy
        )
        close_btn.pack(pady=10)
