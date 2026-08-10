\"\"\"
LOG SEARCH - Tim kiem log nang cao
\"\"\"

from typing import Dict, Any, List, Optional
import logging
import re
from datetime import datetime, timedelta


class LogSearch:
    \"\"\"Tìm kiếm log\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._index = {}
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("LogSearch initialized")
        return True
    
    def search(self, query: str, filters: Dict = None) -> List[Dict]:
        \"\"\"Tìm kiếm log\"\"\"
        # Giả lập - thực tế sử dụng Elasticsearch
        from .log_storage import LogStorage
        storage = LogStorage()
        logs = storage.read()
        
        results = []
        for log in logs:
            # Tìm kiếm theo từ khóa
            if query and query.lower() not in str(log).lower():
                continue
            
            # Lọc theo filters
            if filters:
                if filters.get('level') and log.get('level') != filters['level']:
                    continue
                if filters.get('source') and log.get('source') != filters['source']:
                    continue
                if filters.get('from_date'):
                    from_date = datetime.fromisoformat(filters['from_date'])
                    if datetime.fromisoformat(log['timestamp']) < from_date:
                        continue
                if filters.get('to_date'):
                    to_date = datetime.fromisoformat(filters['to_date'])
                    if datetime.fromisoformat(log['timestamp']) > to_date:
                        continue
            
            results.append(log)
        
        return results
    
    def search_by_regex(self, pattern: str, filters: Dict = None) -> List[Dict]:
        \"\"\"Tìm kiếm bằng regex\"\"\"
        results = self.search('', filters)
        return [r for r in results if re.search(pattern, str(r), re.IGNORECASE)]
    
    def search_by_field(self, field: str, value: str, filters: Dict = None) -> List[Dict]:
        \"\"\"Tìm kiếm theo field\"\"\"
        results = self.search('', filters)
        return [r for r in results if r.get(field) == value]
    
    def get_advanced_search(self, params: Dict) -> List[Dict]:
        \"\"\"Tìm kiếm nâng cao\"\"\"
        # Tìm kiếm với nhiều điều kiện
        return self.search(params.get('query', ''), params.get('filters', {}))
