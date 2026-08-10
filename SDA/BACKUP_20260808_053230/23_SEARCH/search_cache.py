\"\"\"
SEARCH CACHE - Cache tim kiem
\"\"\"

from typing import Dict, Any, Optional
import logging
import time


class SearchCache:
    \"\"\"Cache kết quả tìm kiếm\"\"\"
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self._cache = {}
        self._ttl = 300  # 5 minutes
        self._initialized = False
    
    def initialize(self) -> bool:
        \"\"\"Khởi tạo\"\"\"
        self._initialized = True
        self.logger.info("SearchCache initialized")
        return True
    
    def get(self, key: str) -> Optional[Dict]:
        \"\"\"Lấy kết quả từ cache\"\"\"
        if key not in self._cache:
            return None
        
        data, timestamp = self._cache[key]
        if time.time() - timestamp > self._ttl:
            del self._cache[key]
            return None
        
        return data
    
    def set(self, key: str, value: Dict) -> bool:
        \"\"\"Lưu kết quả vào cache\"\"\"
        self._cache[key] = (value, time.time())
        self.logger.info(f"Cached: {key}")
        return True
    
    def clear(self) -> bool:
        \"\"\"Xóa cache\"\"\"
        self._cache = {}
        self.logger.info("Cache cleared")
        return True
    
    def get_stats(self) -> Dict:
        \"\"\"Lấy thống kê\"\"\"
        return {
            'cache_size': len(self._cache),
            'ttl_seconds': self._ttl
        }
