import requests

class APIConnector:
    """Quản lý kết nối API"""
    
    def __init__(self, config):
        self.config = config
        self.status_message = "Đang khởi tạo..."
        self.session = requests.Session()
    
    def get_name(self):
        return "API Server"
    
    def check_connection(self):
        """Kiểm tra kết nối API"""
        try:
            base_url = self.config.get('base_url', 'http://localhost:5000')
            timeout = self.config.get('timeout', 5)
            
            response = self.session.get(
                f"{base_url}/health",
                timeout=timeout
            )
            
            if response.status_code == 200:
                self.status_message = "API hoạt động"
                return 'connected'
            else:
                self.status_message = f"Status: {response.status_code}"
                return 'error'
                
        except requests.exceptions.Timeout:
            self.status_message = "Timeout - Kiểm tra kết nối"
            return 'error'
        except requests.exceptions.ConnectionError:
            self.status_message = "Không thể kết nối - Server offline"
            return 'disconnected'
        except Exception as e:
            self.status_message = f"Lỗi: {str(e)}"
            return 'error'
    
    def get_status_message(self):
        return self.status_message
    
    def get_details(self):
        return {
            'base_url': self.config.get('base_url', ''),
            'timeout': self.config.get('timeout', 5),
            'message': self.status_message
        }
    
    def reconnect(self):
        return self.check_connection() == 'connected'
