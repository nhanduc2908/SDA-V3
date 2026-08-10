\"\"\"
PLUGIN REGISTRY - Registry plugin
\"\"\"

from typing import Dict, Any, Optional, List
import logging
from datetime import datetime


class PluginRegistry:
    \"\"\"Registry plugin\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._registry = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._registry = {}
        self._initialized = True
        self.logger.info(\"PluginRegistry initialized\")
        return True
    
    def register(self, plugin_id: str, plugin_info: Dict) -> bool:
        \"\"\"Đăng ký plugin\"\"\"
        try:
            self._registry[plugin_id] = {
                'plugin_id': plugin_id,
                **plugin_info,
                'registered_at': datetime.now().isoformat()
            }
            self.logger.info(f\"Plugin registered: {plugin_id}\")
            return True
        except Exception as e:
            self.logger.error(f\"Failed to register plugin: {e}\")
            return False
    
    def unregister(self, plugin_id: str) -> bool:
        \"\"\"Hủy đăng ký plugin\"\"\"
        if plugin_id in self._registry:
            del self._registry[plugin_id]
            self.logger.info(f\"Plugin unregistered: {plugin_id}\")
            return True
        return False
    
    def get_plugin(self, plugin_id: str) -> Optional[Dict]:
        \"\"\"Lấy plugin\"\"\"
        return self._registry.get(plugin_id)
    
    def get_all_plugins(self) -> List[Dict]:
        \"\"\"Lấy tất cả plugins\"\"\"
        return list(self._registry.values())
    
    def get_plugins_by_type(self, plugin_type: str) -> List[Dict]:
        \"\"\"Lấy plugins theo loại\"\"\"
        return [p for p in self._registry.values() if p.get('type') == plugin_type]
    
    def search_plugins(self, query: str) -> List[Dict]:
        \"\"\"Tìm kiếm plugins\"\"\"
        results = []
        query = query.lower()
        
        for plugin in self._registry.values():
            if (query in plugin.get('name', '').lower() or 
                query in plugin.get('description', '').lower() or
                query in plugin.get('code', '').lower()):
                results.append(plugin)
        
        return results
    
    def health_check(self) -> Dict:
        \"\"\"Kiểm tra sức khỏe\"\"\"
        return {
            'status': 'healthy',
            'initialized': self._initialized,
            'registered_count': len(self._registry),
            'timestamp': datetime.now().isoformat()
        }
