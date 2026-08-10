\"\"\"
FILTER BUILDER - Xay dung bo loc
\"\"\"

from typing import Dict, Any, List, Optional
import logging


class FilterBuilder:
    \"\"\"Xây dựng bộ lọc\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("FilterBuilder initialized")
        return True
    
    def build(self, filters: Dict) -> Dict:
        \"\"\"Xây dựng bộ lọc\"\"\"
        filter_conditions = []
        
        for field, value in filters.items():
            if isinstance(value, list):
                filter_conditions.append({
                    'field': field,
                    'operator': 'in',
                    'value': value
                })
            elif isinstance(value, dict):
                filter_conditions.append({
                    'field': field,
                    'operator': value.get('operator', 'eq'),
                    'value': value.get('value')
                })
            else:
                filter_conditions.append({
                    'field': field,
                    'operator': 'eq',
                    'value': value
                })
        
        return {
            'filters': filter_conditions,
            'count': len(filter_conditions)
        }
    
    def build_range_filter(self, field: str, gte: Any, lte: Any) -> Dict:
        \"\"\"Xây dựng range filter\"\"\"
        return {
            'field': field,
            'operator': 'range',
            'value': {'gte': gte, 'lte': lte}
        }
    
    def build_term_filter(self, field: str, value: Any) -> Dict:
        \"\"\"Xây dựng term filter\"\"\"
        return {
            'field': field,
            'operator': 'eq',
            'value': value
        }
    
    def build_terms_filter(self, field: str, values: List[Any]) -> Dict:
        \"\"\"Xây dựng terms filter\"\"\"
        return {
            'field': field,
            'operator': 'in',
            'value': values
        }
