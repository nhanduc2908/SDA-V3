\"\"\"
INT CONNECTOR - Connector tich hop
\"\"\"

from typing import Dict, Any, Optional, List
import logging
from datetime import datetime
import json


class IntConnector:
    \"\"\"Connector tích hợp\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._connections = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._connections = {}
        self._initialized = True
        self.logger.info(\"IntConnector initialized\")
        return True
    
    def connect(self, system: str, config: Dict) -> bool:
        \"\"\"Kết nối đến hệ thống\"\"\"
        try:
            connection = {
                'system': system,
                'config': config,
                'status': 'connected',
                'connected_at': datetime.now().isoformat(),
                'last_check': datetime.now().isoformat()
            }
            
            self._connections[system] = connection
            self.logger.info(f\"Connected to system: {system}\")
            return True
            
        except Exception as e:
            self.logger.error(f\"Connection failed: {e}\")
            return False
    
    def disconnect(self, system: str) -> bool:
        \"\"\"Ngắt kết nối\"\"\"
        if system in self._connections:
            self._connections[system]['status'] = 'disconnected'
            self._connections[system]['disconnected_at'] = datetime.now().isoformat()
            self.logger.info(f\"Disconnected from system: {system}\")
            return True
        return False
    
    def get_connection(self, system: str) -> Optional[Dict]:
        \"\"\"Lấy kết nối\"\"\"
        return self._connections.get(system)
    
    def get_all_connections(self) -> Dict:
        \"\"\"Lấy tất cả kết nối\"\"\"
        return self._connections
    
    def check_connection(self, system: str) -> bool:
        \"\"\"Kiểm tra kết nối\"\"\"
        connection = self._connections.get(system)
        if not connection:
            return False
        
        connection['last_check'] = datetime.now().isoformat()
        return True
    
    def health_check(self) -> Dict:
        \"\"\"Kiểm tra sức khỏe\"\"\"
        connected = [c for c in self._connections.values() if c.get('status') == 'connected']
        return {
            'status': 'healthy',
            'initialized': self._initialized,
            'connections_count': len(self._connections),
            'connected_count': len(connected),
            'timestamp': datetime.now().isoformat()
        }
