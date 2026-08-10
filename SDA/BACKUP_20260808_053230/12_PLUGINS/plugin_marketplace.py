\"\"\"
PLUGIN MARKETPLACE - Marketplace plugin
\"\"\"

from typing import Dict, Any, Optional, List
import logging
from datetime import datetime
import json


class PluginMarketplace:
    \"\"\"Marketplace plugin\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._plugins = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_marketplace_plugins()
        self._initialized = True
        self.logger.info(\"PluginMarketplace initialized\")
        return True
    
    def _load_marketplace_plugins(self):
        \"\"\"Load marketplace plugins\"\"\"
        # Giả lập plugins từ marketplace
        default_plugins = [
            {
                'name': 'Export Data Plugin',
                'code': 'export_plugin',
                'version': '1.0.0',
                'description': 'Plugin xuất dữ liệu sang nhiều định dạng',
                'publisher': 'SDA Team',
                'price': 0.0,
                'is_free': True,
                'download_url': 'https://marketplace.sda.com/plugins/export_plugin.zip',
                'rating': 4.5,
                'rating_count': 100,
                'compatible_versions': ['1.0.0', '1.1.0', '2.0.0']
            },
            {
                'name': 'Import Data Plugin',
                'code': 'import_plugin',
                'version': '1.0.0',
                'description': 'Plugin nhập dữ liệu từ nhiều nguồn',
                'publisher': 'SDA Team',
                'price': 0.0,
                'is_free': True,
                'download_url': 'https://marketplace.sda.com/plugins/import_plugin.zip',
                'rating': 4.2,
                'rating_count': 85,
                'compatible_versions': ['1.0.0', '1.1.0']
            },
            {
                'name': 'Report Generator Pro',
                'code': 'report_pro_plugin',
                'version': '2.0.0',
                'description': 'Plugin tạo báo cáo chuyên nghiệp',
                'publisher': 'SDA Team',
                'price': 99.99,
                'is_free': False,
                'download_url': 'https://marketplace.sda.com/plugins/report_pro_plugin.zip',
                'rating': 4.8,
                'rating_count': 200,
                'compatible_versions': ['1.0.0', '2.0.0']
            },
            {
                'name': 'Notification Plugin',
                'code': 'notification_plugin',
                'version': '1.0.0',
                'description': 'Plugin gửi thông báo qua email, SMS, Slack',
                'publisher': 'SDA Team',
                'price': 0.0,
                'is_free': True,
                'download_url': 'https://marketplace.sda.com/plugins/notification_plugin.zip',
                'rating': 4.6,
                'rating_count': 150,
                'compatible_versions': ['1.0.0']
            }
        ]
        
        for plugin in default_plugins:
            self._plugins[plugin['code']] = plugin
    
    def browse_plugins(self, category: str = None, is_free: bool = None) -> List[Dict]:
        \"\"\"Duyệt plugins\"\"\"
        plugins = list(self._plugins.values())
        
        if category:
            plugins = [p for p in plugins if p.get('category') == category]
        
        if is_free is not None:
            plugins = [p for p in plugins if p.get('is_free') == is_free]
        
        return plugins
    
    def get_plugin_details(self, code: str) -> Optional[Dict]:
        \"\"\"Lấy chi tiết plugin\"\"\"
        return self._plugins.get(code)
    
    def search_plugins(self, query: str) -> List[Dict]:
        \"\"\"Tìm kiếm plugin\"\"\"
        results = []
        query = query.lower()
        
        for plugin in self._plugins.values():
            if (query in plugin.get('name', '').lower() or 
                query in plugin.get('description', '').lower() or
                query in plugin.get('code', '').lower()):
                results.append(plugin)
        
        return results
    
    def download_plugin(self, code: str) -> Dict:
        \"\"\"Tải plugin\"\"\"
        plugin = self._plugins.get(code)
        if not plugin:
            return {'error': 'Plugin not found'}
        
        # Giả lập download
        return {
            'success': True,
            'code': code,
            'download_url': plugin.get('download_url'),
            'version': plugin.get('version'),
            'message': 'Download started'
        }
    
    def rate_plugin(self, code: str, rating: float, comment: str = None) -> Dict:
        \"\"\"Đánh giá plugin\"\"\"
        plugin = self._plugins.get(code)
        if not plugin:
            return {'error': 'Plugin not found'}
        
        # Update rating
        old_rating = plugin.get('rating', 0)
        old_count = plugin.get('rating_count', 0)
        
        new_count = old_count + 1
        new_rating = ((old_rating * old_count) + rating) / new_count
        
        plugin['rating'] = new_rating
        plugin['rating_count'] = new_count
        
        if comment:
            if 'reviews' not in plugin:
                plugin['reviews'] = []
            plugin['reviews'].append({
                'rating': rating,
                'comment': comment,
                'created_at': datetime.now().isoformat()
            })
        
        self.logger.info(f\"Plugin rated: {code} - {rating} stars\")
        return {'success': True}
    
    def get_statistics(self) -> Dict:
        \"\"\"Lấy thống kê\"\"\"
        plugins = self._plugins.values()
        
        return {
            'total_plugins': len(plugins),
            'free_plugins': len([p for p in plugins if p.get('is_free')]),
            'paid_plugins': len([p for p in plugins if not p.get('is_free')]),
            'avg_rating': sum(p.get('rating', 0) for p in plugins) / len(plugins) if plugins else 0,
            'total_downloads': sum(p.get('download_count', 0) for p in plugins)
        }
    
    def health_check(self) -> Dict:
        \"\"\"Kiểm tra sức khỏe\"\"\"
        return {
            'status': 'healthy',
            'initialized': self._initialized,
            'plugins_count': len(self._plugins),
            'timestamp': datetime.now().isoformat()
        }
