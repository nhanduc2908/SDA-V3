import threading
import time
from datetime import datetime
from .database_connector import DatabaseConnector
from .api_connector import APIConnector
from .service_connector import ServiceConnector
from .network_connector import NetworkConnector

class ConnectionManager:
    """Quản lý tất cả kết nối trong hệ thống"""
    
    def __init__(self, config):
        self.config = config
        self.connections = {}
        self.status_cache = {}
        self.monitoring_thread = None
        self.is_monitoring = False
        
        # Khởi tạo các connector
        self.database = DatabaseConnector(config.get('database', {}))
        self.api = APIConnector(config.get('api', {}))
        self.services = ServiceConnector(config.get('services', []))
        self.network = NetworkConnector(config.get('network', {}))
        
        self.connections = {
            'database': self.database,
            'api': self.api,
            'service': self.services,
            'network': self.network,
        }
        
        self.start_monitoring()
    
    def start_monitoring(self):
        """Bắt đầu giám sát các kết nối"""
        self.is_monitoring = True
        self.monitoring_thread = threading.Thread(target=self._monitor_loop, daemon=True)
        self.monitoring_thread.start()
    
    def _monitor_loop(self):
        """Vòng lặp giám sát"""
        while self.is_monitoring:
            for conn_id, connector in self.connections.items():
                try:
                    status = connector.check_connection()
                    self.status_cache[conn_id] = {
                        'status': status,
                        'timestamp': datetime.now(),
                        'message': connector.get_status_message()
                    }
                except Exception as e:
                    self.status_cache[conn_id] = {
                        'status': 'error',
                        'timestamp': datetime.now(),
                        'message': str(e)
                    }
            time.sleep(5)
    
    def get_all_status(self):
        """Lấy trạng thái tất cả kết nối"""
        return self.status_cache
    
    def get_status(self, conn_id):
        """Lấy trạng thái một kết nối"""
        return self.status_cache.get(conn_id, {'status': 'unknown', 'message': 'Chưa kết nối'})
    
    def get_details(self):
        """Lấy chi tiết tất cả kết nối"""
        details = {}
        for conn_id, connector in self.connections.items():
            details[conn_id] = {
                'name': connector.get_name(),
                'status': self.status_cache.get(conn_id, {}).get('status', 'unknown'),
                'details': connector.get_details()
            }
        return details
    
    def reconnect(self, conn_id):
        """Thử kết nối lại"""
        if conn_id in self.connections:
            return self.connections[conn_id].reconnect()
        return False
    
    def stop_monitoring(self):
        """Dừng giám sát"""
        self.is_monitoring = False
        if self.monitoring_thread:
            self.monitoring_thread.join(timeout=1)
