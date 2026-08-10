\"\"\"
HUB ROUTER - Router hub
\"\"\"

from typing import Dict, Any, List, Optional
import logging
from datetime import datetime


class HubRouter:
    \"\"\"Router hub\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._routes = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._routes = {}
        self._initialized = True
        self.logger.info("HubRouter initialized")
        return True
    
    def add_route(self, route: Dict) -> bool:
        \"\"\"Thêm route\"\"\"
        route_id = route.get('id')
        if not route_id:
            return False
        
        self._routes[route_id] = route
        self.logger.info(f"Route added: {route_id}")
        return True
    
    def remove_route(self, route_id: str) -> bool:
        \"\"\"Xóa route\"\"\"
        if route_id in self._routes:
            del self._routes[route_id]
            self.logger.info(f"Route removed: {route_id}")
            return True
        return False
    
    def get_route(self, source: str, target: str, action: str) -> Optional[Dict]:
        \"\"\"Tìm route\"\"\"
        for route in self._routes.values():
            if (route.get('source') == source and 
                route.get('target') == target and 
                route.get('action') == action):
                return route
        return None
    
    def find_routes(self, source: str = None, target: str = None) -> List[Dict]:
        \"\"\"Tìm routes\"\"\"
        routes = list(self._routes.values())
        
        if source:
            routes = [r for r in routes if r.get('source') == source]
        
        if target:
            routes = [r for r in routes if r.get('target') == target]
        
        return routes
    
    def get_all_routes(self) -> List[Dict]:
        \"\"\"Lấy tất cả routes\"\"\"
        return list(self._routes.values())
    
    def update_route(self, route_id: str, data: Dict) -> bool:
        \"\"\"Cập nhật route\"\"\"
        if route_id in self._routes:
            self._routes[route_id].update(data)
            return True
        return False
    
    def get_routes_count(self) -> int:
        \"\"\"Lấy số lượng routes\"\"\"
        return len(self._routes)
    
    def health_check(self) -> Dict:
        \"\"\"Kiểm tra sức khỏe\"\"\"
        return {
            'status': 'healthy',
            'initialized': self._initialized,
            'routes_count': len(self._routes),
            'timestamp': datetime.now().isoformat()
        }
