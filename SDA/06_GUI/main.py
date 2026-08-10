import tkinter as tk
from login.login_window import LoginWindow
from config import APP_CONFIG
import importlib
import sys

class Application:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title(APP_CONFIG['app_name'])
        self.root.geometry(APP_CONFIG['window_size'])
        self.root.configure(bg='#f0f0f0')
        
        # Lưu config để dùng trong các module
        self.root.config_data = APP_CONFIG
        
        # Hiển thị cửa sổ đăng nhập
        self.login_window = LoginWindow(self.root, self.on_login_success)
    
    def on_login_success(self, user_data):
        """Callback khi đăng nhập thành công"""
        self.login_window.destroy()
        self.load_dashboard(user_data)
    
    def load_dashboard(self, user_data):
        """Tải dashboard dựa trên role"""
        try:
            role = user_data['role']
            module_path = f"dashboards.{role}.dashboard"
            dashboard_module = importlib.import_module(module_path)
            
            # Tìm class dashboard
            class_name = ''.join(word.capitalize() for word in role.split('_')) + 'Dashboard'
            dashboard_class = getattr(dashboard_module, class_name)
            
            # Khởi tạo dashboard với config
            self.dashboard = dashboard_class(
                self.root, 
                user_data, 
                self.root.config_data
            )
        except Exception as e:
            print(f"Lỗi tải dashboard: {e}")
            import traceback
            traceback.print_exc()
            sys.exit(1)
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = Application()
    app.run()
