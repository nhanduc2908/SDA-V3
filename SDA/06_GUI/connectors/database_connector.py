import sqlite3
import time

class DatabaseConnector:
    """Quản lý kết nối database"""
    
    def __init__(self, config):
        self.config = config
        self.status_message = "Đang khởi tạo..."
    
    def get_name(self):
        return "Database"
    
    def check_connection(self):
        """Kiểm tra kết nối database"""
        try:
            db_type = self.config.get('type', 'sqlite')
            
            if db_type == 'sqlite':
                conn = sqlite3.connect(self.config.get('path', 'data/app.db'))
                cursor = conn.cursor()
                cursor.execute("SELECT 1")
                cursor.fetchone()
                conn.close()
                self.status_message = "Kết nối SQLite thành công"
                return 'connected'
            else:
                self.status_message = "Chỉ hỗ trợ SQLite hiện tại"
                return 'unknown'
                
        except Exception as e:
            self.status_message = f"Lỗi: {str(e)}"
            return 'error'
    
    def get_status_message(self):
        return self.status_message
    
    def get_details(self):
        return {
            'type': self.config.get('type', 'unknown'),
            'path': self.config.get('path', ''),
            'message': self.status_message
        }
    
    def reconnect(self):
        return self.check_connection() == 'connected'
