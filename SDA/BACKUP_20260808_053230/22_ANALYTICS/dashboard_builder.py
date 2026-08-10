\"\"\"
DASHBOARD BUILDER - Xay dung dashboard
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import json


class DashboardBuilder:
    \"\"\"Xây dựng dashboard\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._templates = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._load_templates()
        self._initialized = True
        self.logger.info("DashboardBuilder initialized")
        return True
    
    def _load_templates(self):
        \"\"\"Tải templates\"\"\"
        self._templates = {
            'executive': {
                'title': 'Executive Dashboard',
                'layout': 'grid',
                'widgets': [
                    {'type': 'kpi', 'name': 'Revenue', 'position': [0, 0], 'size': [2, 1]},
                    {'type': 'kpi', 'name': 'Users', 'position': [2, 0], 'size': [2, 1]},
                    {'type': 'kpi', 'name': 'Engagement', 'position': [4, 0], 'size': [2, 1]},
                    {'type': 'chart', 'name': 'RevenueTrend', 'position': [0, 1], 'size': [4, 2]},
                    {'type': 'table', 'name': 'TopUsers', 'position': [4, 1], 'size': [2, 2]}
                ]
            },
            'sales': {
                'title': 'Sales Dashboard',
                'layout': 'grid',
                'widgets': [
                    {'type': 'kpi', 'name': 'Revenue', 'position': [0, 0], 'size': [2, 1]},
                    {'type': 'kpi', 'name': 'Deals', 'position': [2, 0], 'size': [2, 1]},
                    {'type': 'chart', 'name': 'SalesFunnel', 'position': [0, 1], 'size': [3, 2]},
                    {'type': 'chart', 'name': 'SalesByRegion', 'position': [3, 1], 'size': [3, 2]}
                ]
            }
        }
    
    def build_dashboard(self, template_name: str, data: Dict) -> Dict:
        \"\"\"Xây dựng dashboard\"\"\"
        if template_name not in self._templates:
            return {'error': 'Template not found'}
        
        template = self._templates[template_name]
        dashboard = template.copy()
        dashboard['data'] = data
        dashboard['widgets'] = self._populate_widgets(template['widgets'], data)
        
        return dashboard
    
    def _populate_widgets(self, widgets: List[Dict], data: Dict) -> List[Dict]:
        \"\"\"Populate widgets với dữ liệu\"\"\"
        populated = []
        for widget in widgets:
            widget_data = data.get(widget['name'], {})
            populated.append({
                **widget,
                'data': widget_data
            })
        return populated
    
    def add_template(self, name: str, template: Dict) -> bool:
        \"\"\"Thêm template\"\"\"
        if name in self._templates:
            return False
        
        self._templates[name] = template
        self.logger.info(f"Template added: {name}")
        return True
    
    def get_templates(self) -> List[str]:
        \"\"\"Lấy danh sách templates\"\"\"
        return list(self._templates.keys())
    
    def get_template(self, name: str) -> Optional[Dict]:
        \"\"\"Lấy template\"\"\"
        return self._templates.get(name)
